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
