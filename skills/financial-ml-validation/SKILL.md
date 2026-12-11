---
name: financial-ml-validation
description: Choose leakage-aware validation and multiple-testing diagnostics for financial ML, including López de Prado methods.
---

# Financial ML validation

Reference: Marcos López de Prado, Advances in Financial Machine Learning (Wiley, 2018), particularly chapters 7, 11, 12 and 14; Bailey et al., The Probability of Backtest Overfitting (2017); Bailey and López de Prado, The Deflated Sharpe Ratio (2014).

1. Define feature availability and each label's start/end interval. Keep the final chronological holdout separate from all research.
2. Use purged validation when training label intervals overlap test information intervals; embargo observations following test blocks as appropriate to the dependence and feature construction. Fit preprocessing separately in each fold.
3. For CPCV, use chronological groups, enumerate the chosen combinations of test groups, purge/embargo and assemble valid OOS paths. Do not interpret combinations as independent observations. CPCV is not a substitute for a forward-only deployment simulation.
4. For PBO, use the complete comparable matrix of candidate returns and CSCV where its assumptions fit; rank the in-sample winner out of sample and estimate the frequency of below-median ranks. Report sample size and selection protocol.
5. For DSR, record the candidate trial count and dependencies, return sample size/frequency, skewness and kurtosis convention. Use a reviewed implementation and document the expected maximum Sharpe model. Do not invent an effective number of trials.
6. Inspect actual installed PWB Toolbox/Tradewind functions or a license-compatible reviewed library. These instructions do not ship implementations of CPCV, PBO or DSR; if unavailable, mark the computation pending rather than fabricate it.
7. Report splits, purge/embargo settings, versions, metrics and uncertainty; test interval boundaries with synthetic fixtures.

Use only metrics applicable to the research question; no single statistic establishes profitability.
