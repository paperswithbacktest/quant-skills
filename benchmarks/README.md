# Agent benchmark protocol (not yet run)

Goal: measure the incremental impact of the instruction bundle, not investment
returns. Keep all restricted papers, reference implementations and reviewer
notes in the private evaluation environment.

## Design

- 30–50 stratified academic paper tasks (asset class, complexity, data access,
  replication fidelity, ML/label timing), plus synthetic known-leakage and
  execution-error tasks. Freeze task IDs, inputs, rubric and holdout first.
- Conditions: no skills; tradermonty Claude Trading Skills; ML4T; current PWB
  guides; PWB Quant Skills. Also evaluate a book-specific condition such as
  [afml-book-skill](https://github.com/nutdnuy/afml-book-skill) if rights permit.
  Use the [source audit](../docs/source-audit.md) to pin revisions and check licenses.
- Use the same model version, harness, data access, compute/token budget and
  starting files per paired comparison. Run repeated, independently seeded
  trials where supported. Randomize condition order; do not expose references
  to agents. An agent's public catalog access can contain a reference solution:
  restrict it equally or use unseen synthetic/held-out tasks.
- Have an independent reviewer check the source paper and measured output.
  Score fidelity, point-in-time integrity, execution/cost correctness,
  reproducibility, and truthful reporting (0 fail, 1 partial, 2 pass).
  Critical leakage, fabricated metrics or impossible fills fail the task
  regardless of aggregate score. Record every failure and missing run.

## Result format

Store JSONL, one object per condition/model/task/repetition:
```json
{"task_id":"synthetic-01","model":"pinned-model-id","condition":"baseline","repeat":0,"scores":{"fidelity":2,"temporal_integrity":2,"execution_costs":1,"reproducibility":2,"truthful_reporting":2},"critical_failure":false,"seconds":40.0,"tokens":1000}
```
This is a fictional schema example, not an observed result. Include the
private evidence path, source hashes and detailed token/cost accounting in
the external research log. Report success rate, score distributions,
critical-failure rate, paired differences and time/token budgets. Do not
infer statistical significance from repeated correlated runs or report
missing runs as successes.

Freeze a private plan before running any agents. For example:

```json
{"models":["pinned-model-id"],"tasks":["synthetic-01","synthetic-02"],"conditions":["baseline","pwb-quant-skills"],"repeats":2}
```

```sh
python benchmarks/score.py results.jsonl --plan plan.json \
  --conditions baseline pwb-quant-skills
```

The plan detects missing entire pairs, including a task absent in every
condition. The report includes full-pass rates (all rubric scores equal 2
and no critical failure), mean rubric scores before the critical-failure
override, and paired score differences. The script does not launch agents,
fetch papers or grade outputs.
No comparative benchmark has been run in this repository yet.


## Campaign preparation and execution

A private 39-paper candidate manifest exists in PWB's private evaluator
repository. Keep it and reference checkouts outside the agent workspace.
Materialize the pinned PDFs (Git LFS), validate reference quality and
rights, and use an isolated runner/adapter. The public repository contains
no reference solutions.

```sh
python benchmarks/campaign.py prepare --manifest /private/manifest.json \
  --papers /private/pinned-papers-checkout --output /private/run-01 \
  --config /private/config.json
python benchmarks/campaign.py run --campaign /private/run-01 --limit 2 -- /absolute/path/to/trusted-adapter
```

The config includes models, conditions, repeats, integer seed, positive
timeout_seconds and token_budget, model_revisions and condition_revisions
maps covering every identifier. Use filesystem-safe IDs and put full
model names and source commits in revision maps. Each job is shuffled
deterministically, gets a fresh PDF/prompt copy and a paired seed, and
records an attempt status without retrying failures. Do not expose the
campaign plan, private-evidence file, reference checkout or other run
directories to an agent. The adapter is responsible for a real isolated
environment, model/skill installation, equal rights, token enforcement,
artifact collection and child-process cleanup. A subprocess cwd is not
a security sandbox; do not run untrusted agent code on the evaluator host.

The adapter reads one JSON request from stdin and returns a JSON object
with status (completed/failed/budget_exhausted) and measured tokens.
The runner records timeouts, errors and attempts in raw/ and keeps
artifacts per run. It does not award scores: an independent reviewer
must produce the JSONL records described above. Keep the environment
and logs private; export aggregate authorized results only.

For deterministic public regression fixtures:

```sh
python benchmarks/synthetic_cases.py --seed 42 --output /tmp/quant-audit-cases
```

This creates separate prompts and evaluator-only expected findings, with
12 cases including faulty and valid controls, a numerical fill reconciliation,
and tasks on vintage data, regimes and replication fidelity. These are known-answer public fixtures,
not evidence of an unseen benchmark. CI tests exercise staging, seeded
schedule and resume with a mock adapter, not a real model.
