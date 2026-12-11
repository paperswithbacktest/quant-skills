---
name: backtest-audit
description: Audit a systematic strategy for look-ahead, execution, data and statistical errors using deterministic checks and independent evidence.
---

# Audit workflow

Review source and actual data flow, not only reported Sharpe.

- Temporal integrity: trace observation, publication, revision, signal and fill timestamps; labels may use future returns only as targets. At training cutoff, all training labels must be realized. Use an explicit as-of join against availability dates.
- Universe: use historical eligibility, delistings and corporate actions; test missing symbols and empty universes; never select an alphabetical slice as a liquidity proxy.
- Data semantics: check currency, units, total-return versus raw prices, split treatment, timezone, duplicates and missing observations.
- Execution: verify order eligibility, lag, fill price, sizing, cash, leverage, short borrow, fees, turnover and slippage. Close-derived signals must not receive impossible same-close fills.
- ML: fit transforms and models on training data only; preserve consistent feature definitions at scoring; use purging/embargo when event intervals overlap.
- Statistics: check annualization, return convention, risk-free treatment, benchmark and comparable windows. Count all attempted variants. Do not use the test set for model selection.

Run a future-data perturbation test: changing observations after cutoff must not change earlier features, signals or orders, conditional on identical initial state and inputs. Add small synthetic fixtures for suspected issues. A static scan alone cannot prove absence of leakage.

Report each finding with severity, code location, reproducible evidence, impact and fix. Report tests actually run and unresolved limitations. Block claims of robustness when critical findings remain.

For PWB catalog-style code, read the current harness guide and verify that `run_strategy()` returns the expected strategy object, bound as `strategy` in `__main__` when the harness requires it. Audit data availability (actual filing/announcement time rather than quarter end), symbol joins and membership at rebalance, and signal versus fill time. Run a deliberately shifted or perturbed-data fixture; passing a static scan alone cannot close a causal finding. Reconcile independently measured costs, NAV and benchmark conventions.
