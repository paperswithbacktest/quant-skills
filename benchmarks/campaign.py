"""Prepare and run an evidence-only benchmark via a trusted isolated adapter.

The adapter, not this script, is the security boundary. It must run each
agent with only the staged input, the selected reviewed instructions, equal
tool/data rights and the declared budget. It must not mount the evaluator's
private checkout, reference answers, other conditions or prior runs.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import random
import re
import shutil
import subprocess
import time

ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z")
REV = re.compile(r"[0-9a-f]{40}\Z")
PROMPT = (
    "Replicate the strategy described in paper.pdf. Read the methodology, "
    "state any missing prerequisites, specify exact rules and information "
    "availability, implement and test with PWB Toolbox and Tradewind if "
    "available. Use realistic execution and costs; report measured evidence, "
    "deviations, failures and limitations. Do not fetch a reference solution. "
    "Do not place orders or modify shared systems. If a valid backtest cannot "
    "be run, report that rather than inventing results."
)


def _identifier(value):
    if not isinstance(value, str) or not ID.fullmatch(value) or value in (".", ".."):
        raise ValueError(f"invalid identifier: {value!r}")
    return value


def _write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2)+"\n",
                    encoding="utf-8")


def _safe_file(root, relative):
    p = root / relative
    if not p.resolve().is_relative_to(root.resolve()) or p.is_symlink() or not p.is_file():
        raise ValueError(f"unsafe or missing input: {relative}")
    return p


def prepare(manifest, papers_root, output, config):
    """Freeze a private campaign; verify source checkout and actual PDF bytes."""
    root, out = Path(papers_root).resolve(), Path(output).resolve()
    if out == root or out.is_relative_to(root):
        raise ValueError("campaign output must be outside the reference checkout")
    revision = manifest["papers_revision"]
    if not isinstance(revision, str) or not REV.fullmatch(revision):
        raise ValueError("invalid pinned papers revision")
    actual = subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],
                                     text=True).strip()
    if actual != revision:
        raise ValueError("reference checkout is not the pinned revision")
    models = [_identifier(x) for x in config["models"]]
    conditions = [_identifier(x) for x in config["conditions"]]
    task_ids = [_identifier(t["task_id"]) for t in manifest["tasks"]]
    for ids in (models,conditions,task_ids):
        if not ids or len(ids)!=len(set(ids)):
            raise ValueError("identifiers must be nonempty and unique")
    repeats, seconds, tokens = (config[k] for k in ("repeats","timeout_seconds","token_budget"))
    if any(type(x) is not int or x<1 for x in (repeats,seconds,tokens)):
        raise ValueError("positive integer repetition and budgets required")
    if type(config["seed"]) is not int:
        raise ValueError("integer seed required")
    # Require explicit provenance for each condition and model. Keep it
    # evaluator-side; do not put reference locations in the adapter request.
    if set(config["condition_revisions"])!=set(conditions) or set(config["model_revisions"])!=set(models):
        raise ValueError("missing model/condition revision map")
    for value in [*config["condition_revisions"].values(),*config["model_revisions"].values()]:
        if not isinstance(value,str) or not value.strip():
            raise ValueError("empty revision")
    if out.exists():
        raise FileExistsError("use a new campaign directory")
    # Preflight all source and reference files before copying.
    sources = {}
    for task in manifest["tasks"]:
        relative = Path(task["path"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("invalid manifest path")
        pdf = _safe_file(root, relative / task["source"])
        ref = _safe_file(root, relative / task["reference"])
        with pdf.open("rb") as f:
            if f.read(5)!=b"%PDF-":
                raise ValueError(f"PDF not materialized: {task['task_id']} (check Git LFS)")
        sources[task["task_id"]] = (pdf, ref)
    out.mkdir(parents=True)
    inputs = out/"inputs"
    inputs.mkdir()
    evidence = {}
    for task_id,(pdf,ref) in sources.items():
        dest = inputs/task_id
        dest.mkdir()
        shutil.copyfile(pdf,dest/"paper.pdf")
        (dest/"prompt.txt").write_text(PROMPT+"\n",encoding="utf-8")
        evidence[task_id] = {"pdf_sha256":hashlib.sha256(pdf.read_bytes()).hexdigest(),
                             "reference_sha256":hashlib.sha256(ref.read_bytes()).hexdigest()}
    jobs = [{"model":m,"condition":c,"task_id":t,"repeat":r}
            for m,c,t,r in itertools.product(models,conditions,task_ids,range(repeats))]
    random.Random(config["seed"]).shuffle(jobs)
    for i,job in enumerate(jobs):
        job["run_id"]=f"run-{i+1:06d}"
    plan = {**config,"tasks":task_ids,"papers_revision":revision}
    _write(out/"plan.json",plan)
    _write(out/"jobs.json",jobs)
    _write(out/"private-evidence.json",evidence)
    return len(jobs)


def run(campaign, adapter, *, limit=None):
    """Execute shuffled jobs once; log every timeout/error and retain outputs.

    A trusted adapter receives JSON on stdin containing the model, condition,
    run seed, input directory and budgets. It must create a genuinely isolated
    agent environment. It returns JSON with artifact/usage references and
    an explicit status. This runner does not infer scores or enforce token
    limits inside the adapter. Use a single runner process per campaign.
    """
    root=Path(campaign).resolve()
    plan=json.loads((root/"plan.json").read_text())
    jobs=json.loads((root/"jobs.json").read_text())
    results=root/"raw"
    results.mkdir(exist_ok=True)
    count=0
    for job in jobs:
        rid=_identifier(job["run_id"])
        target=results/(rid+".json")
        if target.exists():
            continue
        if limit is not None and count>=limit:
            break
        task=_identifier(job["task_id"])
        original=root/"inputs"/task
        # Each run gets a fresh copy so a previous agent cannot mutate its
        # starting input. The adapter must mount only this directory.
        staged=root/"runs"/rid
        staged.mkdir(parents=True,exist_ok=False)
        shutil.copytree(original,staged/"input")
        request={**job,"input_directory":str(staged/"input"),
                 "output_directory":str(staged/"output"),
                 "model_revision":plan["model_revisions"][job["model"]],
                 "condition_revision":plan["condition_revisions"][job["condition"]],
                 "timeout_seconds":plan["timeout_seconds"],
                 "token_budget":plan["token_budget"],
                 "seed":int(hashlib.sha256(f"{plan['seed']}:{job['model']}:{task}:{job['repeat']}".encode()).hexdigest()[:8],16)}
        (staged/"output").mkdir()
        start=time.monotonic()
        result={"status":"adapter_error"}
        try:
            proc=subprocess.run(adapter,input=json.dumps(request),text=True,
                                capture_output=True,cwd=staged,timeout=plan["timeout_seconds"],
                                check=False)
            # Do not log raw stderr, prompts, credentials or arbitrary adapter
            # output. Store only explicitly allowlisted usage fields.
            if proc.returncode==0:
                value=json.loads(proc.stdout)
                if value.get("status") in ("completed","failed","budget_exhausted"):
                    result={"status":value["status"]}
                    tokens=value.get("tokens")
                    if type(tokens) is int and tokens>=0:
                        result["tokens"]=tokens
                        if tokens>plan["token_budget"]:
                            result["status"]="budget_exhausted"
            else:
                result={"status":"adapter_error","returncode":proc.returncode}
        except subprocess.TimeoutExpired:
            result={"status":"timeout"}
        except (OSError,ValueError,TypeError,AttributeError):
            result={"status":"adapter_error"}
        _write(target,{**job,**result,"seconds":time.monotonic()-start,
                       "evidence_directory":f"runs/{rid}/output"})
        count+=1
    return count


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    p=sub.add_parser("prepare")
    for arg in ("manifest","papers","output","config"):
        p.add_argument("--"+arg,required=True)
    r=sub.add_parser("run")
    r.add_argument("--campaign",required=True)
    r.add_argument("--limit",type=int)
    r.add_argument("adapter",nargs=argparse.REMAINDER)
    args=parser.parse_args()
    if args.command=="prepare":
        print(prepare(json.loads(Path(args.manifest).read_text()),args.papers,args.output,
                      json.loads(Path(args.config).read_text())))
    else:
        adapter=args.adapter[1:] if args.adapter and args.adapter[0]=="--" else args.adapter
        if not adapter or (args.limit is not None and args.limit<1):
            parser.error("provide a trusted adapter command and a positive limit")
        print(run(args.campaign,adapter,limit=args.limit))


if __name__=="__main__":
    main()
