---
name: afml-research-workflow
description: Plan and execute an integrated financial ML research project using López de Prado methods, PWB Toolbox, Tradewind and connected PWB tools when available.
---

# Financial ML research workflow

Use this as the decision guide for a new systematic research project, not
a mandatory sequence of every algorithm. Base methodology: Marcos López
de Prado, *Advances in Financial Machine Learning*, Wiley (2018), chapters
1–20. Related reading: [chapter-oriented AFML skill](https://github.com/nutdnuy/afml-book-skill).
This document is independently written for PWB; the external skill is not
bundled, and its instructions are not an execution authority.

## Establish a research contract

Record a falsifiable economic claim, decision timestamp, target market,
capital/risk definition, eligible universe, prediction horizon, benchmark,
cost assumptions, success and rejection criteria, and a finite fit/backtest
budget. Reserve a final chronological evaluation interval. If the necessary
information or licenses are unavailable, record a blocker instead of
substituting invented data. If connected, use get_account, search_papers,
search_strategies and dataset discovery as advertised; fetch only needed
content and observe quotas. Follow get_backtest_guide before execution.

## Select the method by decision

| Decision | Skills to load on demand |
| --- | --- |
| Observation clock and availability | market-data-selection, activity-bars, common-pitfalls |
| Event definition, horizon and outcome | event-labeling, sequential-bootstrap |
| Memory-preserving features and dependence | fractional-differentiation, entropy-features, market-microstructure, feature-dependence |
| Model design and fitting | sequential-ensemble, feature-importance, nested-model-selection |
| Side, participation, calibrated confidence | event-labeling, nested-model-selection, probability-bet-sizing |
| Verification of the strategy | backtest-audit, financial-ml-validation, overfitting-detection, strategy-falsification |
| Portfolio and market state | portfolio-construction, structural-breaks, regime-analysis |

## Carry the information set through every stage

Use point-in-time records and actual publication/availability dates, not
merely period end dates. A feature sampled on a bar is available only after
that bar completes. Establish the full interval relevant to each row,
including label end; for walk-forward fitting exclude labels that finish
at or after the first test information timestamp. In symmetric folds,
remove overlaps and justify an embargo. Fit scalers, encoders, PCA,
feature selection and probability calibration in their proper training
subsets. Nested model selection belongs entirely inside development data.
The outer and final evaluation must not choose parameters retrospectively.

## Run evidence-producing experiments

Prefer a simple baseline. Pre-register variants and store all trials,
including failures. If authorized and supported, use PWB experiment REST
endpoints after reading the current API guide; otherwise save a local
immutable ledger. A declared grid may be one application operation, but
statistical multiplicity remains a separate question. Compare actual
Tradewind execution, including realistic commissions, spread, borrow,
funding and delays. Use continuous broker state for each prediction path.
Run small analytical fixtures and future-perturbation tests before long
runs. Never interpret a signal-only study as a fill-level backtest.

## Decide and hand off

Compare paper claims to like-for-like replication metrics and show explicit
adaptations. Report held-out scores, PBO, PSR/DSR and path dispersion where
their assumptions hold; do not confuse split count with CPCV path count.
Use nested-fold diagnostics as development evidence only. If performance
depends on one trial, one regime, an implausible fill or an unverified data
join, repair or reject it. Do not retry the final holdout until it passes.
Report uncertainty and leave future decisions contingent on prospective
results. Attach data/commit/version identifiers, seeds, trial evidence,
measured metrics, tests actually executed and unresolved limits.

Inspect available numerical functions and versions. Do not silently
upgrade catalog-pinned environments or bypass dataset access. This workflow
does not authorize live orders, publishing premium code or exposing secrets.
