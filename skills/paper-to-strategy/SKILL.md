---
name: paper-to-strategy
description: Translate an academic trading paper into a faithful, executable strategy and document replication evidence with PWB Toolbox and Tradewind.
---

# Replicate a paper

1. Obtain the source lawfully. Identify the exact version, publication date, pages, equations and tables. If the source is missing, mark the replication blocked rather than inventing rules.
2. Extract a specification: universe at each date, signal formulas and inputs, information availability, lookbacks, ranking, weighting, rebalancing, execution, financing, costs and benchmark. Distinguish the paper's specification from adaptations.
3. Search the PWB catalog if connected; check entitlements. Select datasets by schema and availability, not merely by name. Identify missing inputs and justify any proxy.
4. Create an evidence matrix: source location | rule | code location | match/adaptation/unresolved. Implement with documented PWB Toolbox and Tradewind APIs; prefer a simple reproducible implementation.
5. Apply `backtest-audit` before accepting metrics. Test small synthetic cases and run the actual backtest. Record code/data versions and execution settings.
6. Compare like-for-like on the paper's windows, universe, fee convention and metric definition; separately report post-publication performance. Never confuse full-sample with in-sample or post-publication results.
7. Report measured results, adaptations, limitations and a replication verdict. If evidence is insufficient, report inconclusive. Do not silently optimize the replication to match the paper.

Output: specification, evidence matrix, code, tests, reproducible run command, comparison table and verdict. Never redistribute restricted papers, code or data.

For PWB-compatible replication, separate the paper's rules from implementation adaptations; test each factor's formula, lookback, units, availability and exact universe against the source methodology. Match the paper's reported evaluation windows before discussing post-publication results. A runnable strategy with a changed economic rule is not a faithful replication. Use the actual installed harness contract rather than copying legacy imports or assuming an arbitrary start date.
