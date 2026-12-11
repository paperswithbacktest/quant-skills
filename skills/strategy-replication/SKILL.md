---
name: strategy-replication
description: Compare measured PWB backtests against an academic paper and explain discrepancies with source evidence.
---

# Adjudicate a replication

Use `paper-to-strategy` to implement the paper and `backtest-audit` to check the run. Freeze
the paper version, tables, equations and footnotes used as the specification. Build a
comparison table with the paper's sample, investment universe, weighting, return frequency,
excess-return definition, transaction costs, annualization and data vintage. Identify each
unknown that affects comparability.

Reconcile from the earliest observable artifact outward: eligible counts by date, one
formation-date signal/rank/weight cross-section, rebalance and fills, aligned gross returns,
cost bridge and then aggregate statistics. Find the first divergence before investigating
later metrics. Compare gross-to-gross and net-to-net on the exact same calendar and
definition. Record absolute differences in declared units and a tolerance chosen from
published precision or explicitly justified sampling uncertainty. If a paper reports a
rounded table, the printed value represents a rounding interval.

Express a missing assumption as a labeled scenario using only defensible settings. Keep the
primary specification fixed. For example, when the paper omits borrow costs, a gross return
can be comparable even when net results require assumptions about locate and financing. A
net Sharpe computed on a nearby proxy universe or currency is a separate adaptation. Never
pick the proxy that minimizes the error to the reported statistic.

Return the evidence table, the earliest divergence, results per metric with reasons for
noncomparability, and one verdict with supporting evidence: replicated within stated
tolerance, partial replication, failed replication, or inconclusive. Keep post-publication
tests and robustness evidence distinct from fidelity to the paper.
