# Quant Skills quality review

This review examines the 28 skills from v0.2.0 and the follow-up changes.
It looks for choices the instructions can change in an agent's answer, code
or verdict. It scores the documents by inspection. Establishing added value
over an unassisted model requires the paired benchmark.

## What the library contributes

| Area and reviewed skills | What an agent can apply or verify |
| --- | --- |
| **Research decisions** — `afml-research-workflow`, `quant-autoresearch`, `alpha-discovery`, `strategy-falsification`, `strategy-improvement` | Select methods by the research question. Use an experiment budget, paired net performance, economic and exposure-matched controls, a frozen rule for the holdout, and a distinct outcome for uninformative evidence. |
| **Data and replication** — `market-data-selection`, `paper-to-strategy`, `strategy-replication`, `backtest-audit`, `common-pitfalls`, `pwb-getting-started` | Map each rule and data vintage to evidence, verify availability against the decision clock, test earlier outputs against future perturbations, and reconcile paper and code at the first discrepancy. Setup and common pitfalls mainly help with routing and consistency. |
| **Financial ML** — `event-labeling`, `financial-ml-validation`, `nested-model-selection`, `overfitting-detection`, `sequential-bootstrap`, `sequential-ensemble` | Use actual event intervals, fold-local fitting, and explicit split/path accounting. APIs cover labels, purging, sample uniqueness, nested validation and multiple testing. Record assumptions about trial dependence and keep broker state continuous across each path. |
| **Feature construction and diagnostics** — `activity-bars`, `fractional-differentiation`, `feature-importance`, `feature-dependence`, `entropy-features`, `market-microstructure`, `structural-breaks` | Map methods to tool calls, output units and finite-sample pitfalls. Examples include completed activity bars, fixed-width warmup, purged permutation importance, and the difference between a raw BSADF statistic and calibrated inference. |
| **Sizing, execution and attribution** — `probability-bet-sizing`, `portfolio-construction`, `transaction-cost-modeling`, `regime-analysis` | Carry model probabilities through constraints and execution. Audit filled cash flows and costs, then evaluate regime attribution and drawdown on the actual portfolio history. |

## Fixed gaps and known-answer checks

Seven guides now specify actions and evidence where v0.2.0 used general advice.
The public synthetic fixtures include four richer decisions with explicit
acceptance criteria:

| Case | Expected decision | Guide |
| --- | --- | --- |
| Round trip with actual fills and an extra spread deduction | Reconcile cash and explicit fees, decompose implementation shortfall, and remove the duplicate charge. The test verifies net P&L across fee and size variations. | `transaction-cost-modeling` |
| Old observation restated after a newer observation arrives | Select the newer eligible period, keep vintages for each period, enforce the issuer key and use a strict cutoff when event order is unknown. | `market-data-selection` |
| Smoothed regimes and discontinuous drawdown | Keep retrospective attribution separate from a one-sided executable rule. Compute realized drawdown with continuous NAV and examine contiguous episodes and the aligned benchmark. | `regime-analysis` |
| Matching gross return and incompatible net Sharpe | Confirm the gross match within reporting precision, mark net Sharpe noncomparable, and locate the first cost or universe divergence. | `strategy-replication` |

The other revised guides cover economic negative controls, dependence-aware
placebos that repeat selection, and a paired promotion decision for strategy
variants. Requiring a rule or trace and a measurable outcome makes these
instructions testable. It remains plausible that a strong model already
makes the same decisions on some or all cases.

## Measure incremental performance

Compare three conditions with the same model version, harness, data rights and
budget: no skills, the v0.2.0 skills and the revised skills. Include the
concise high-quality baseline guides described in the benchmark protocol for
the larger campaign. Audit skill activation separately from the result given
the relevant skill, since an agent can fail at discovery even with sound
instructions. Score verdicts and ledgers before reading commentary, with
critical errors for impossible fills, future data, wrong signs and fabricated
execution. Include valid controls to measure overflagging. Count missing
responses and compare runtime and tokens alongside the paired score.

[Benchmark protocol and runner](../benchmarks/README.md)
