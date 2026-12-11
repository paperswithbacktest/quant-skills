"""Validate and summarize a complete paired human-reviewed JSONL benchmark."""
import argparse
from collections import defaultdict
import json
from math import isfinite
from statistics import mean

METRICS = ("fidelity", "temporal_integrity", "execution_costs",
           "reproducibility", "truthful_reporting")


def _check_plan(plan, groups, conditions):
    def identifiers(field):
        values = plan[field]
        if (not isinstance(values, list) or not values
                or not all(isinstance(value, str) and value for value in values)
                or len(set(values)) != len(values)):
            raise ValueError(f"plan {field} must list unique nonempty identifiers")
        return set(values)

    models, tasks = identifiers("models"), identifiers("tasks")
    if identifiers("conditions") != set(conditions):
        raise ValueError("conditions must match the benchmark plan")
    repeats = plan["repeats"]
    if type(repeats) is not int or repeats < 1:
        raise ValueError("plan repeats must be a positive integer")
    if any(model not in models or task not in tasks or repeat >= repeats
           for model, task, repeat in groups):
        raise ValueError("unexpected model, task or repetition for this plan")
    if len(groups) != len(models) * len(tasks) * repeats:
        raise ValueError("incomplete benchmark plan; missing whole pairs")


def summarize(records, conditions, baseline, *, plan=None):
    if len(set(conditions)) != len(conditions) or baseline not in conditions:
        raise ValueError("unique conditions including baseline required")
    groups = defaultdict(dict)
    for r in records:
        key = (r["model"], r["task_id"], r["repeat"])
        if (not all(isinstance(v, str) and v for v in key[:2])
                or type(key[2]) is not int or key[2] < 0):
            raise ValueError("invalid run identity")
        c = r["condition"]
        if c not in conditions or c in groups[key]:
            raise ValueError("unexpected or duplicate condition")
        scores = r["scores"]
        if (set(scores) != set(METRICS)
                or any(type(v) is not int or v not in (0, 1, 2) for v in scores.values())
                or type(r["critical_failure"]) is not bool
                or any(not isfinite(r[x]) or r[x] < 0 for x in ("seconds", "tokens"))):
            raise ValueError("invalid scores or run metadata")
        groups[key][c] = r
    if not groups or any(set(g) != set(conditions) for g in groups.values()):
        raise ValueError("incomplete paired benchmark; account for missing runs")
    if plan is not None:
        _check_plan(plan, groups, conditions)
    by_model = defaultdict(list)
    for key, group in groups.items():
        by_model[key[0]].append(group)
    result = {}
    def score(r):
        return 0 if r["critical_failure"] else sum(r["scores"].values()) / 10
    for model, runs in sorted(by_model.items()):
        result[model] = {}
        for c in conditions:
            rs = [g[c] for g in runs]
            result[model][c] = {
                "paired_runs": len(rs),
                "mean_score": mean(map(score, rs)),
                "full_pass_rate": mean(score(r) == 1 for r in rs),
                "mean_rubric_scores": {m: mean(r["scores"][m] for r in rs) for m in METRICS},
                "critical_failure_rate": mean(r["critical_failure"] for r in rs),
                "paired_delta_vs_baseline": mean(score(g[c])-score(g[baseline]) for g in runs),
                "mean_seconds": mean(r["seconds"] for r in rs),
                "mean_tokens": mean(r["tokens"] for r in rs),
            }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl")
    parser.add_argument("--conditions", nargs="+", required=True)
    parser.add_argument("--baseline", default="baseline")
    parser.add_argument("--plan", help="JSON file of expected models, tasks, conditions and repetitions")
    args = parser.parse_args()
    plan = None
    if args.plan:
        with open(args.plan, encoding="utf-8") as f:
            plan = json.load(f)
    with open(args.jsonl, encoding="utf-8") as f:
        print(json.dumps(summarize([json.loads(line) for line in f if line.strip()],
                                   args.conditions, args.baseline, plan=plan), indent=2))
