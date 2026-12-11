---
name: financial-ml-validation
description: Choose leakage-aware validation and multiple-testing diagnostics for financial ML with PWB Toolbox and Tradewind.
---

# Financial ML validation

References: López de Prado, Advances in Financial Machine Learning (Wiley, 2018), chapters 7, 11, 12 and 14; Bailey et al., The Probability of Backtest Overfitting (2017); Bailey and López de Prado, The Deflated Sharpe Ratio (2014).

1. Define feature availability and label intervals. Reserve an untouched chronological holdout before research. Fit preprocessing separately in each fold.
2. Check the installed version and imports below. These APIs were added to the Toolbox source; do not assume the website's pinned version or the installed PyPI release contains them. Do not silently upgrade a reproducibility-pinned environment. If missing, report that diagnostic unavailable; with consent use an isolated environment pinned to a reviewed commit or release. Consult get_backtest_guide when MCP is connected.
3. For purged CV or CPCV use the actual closed information intervals (start, end). Refit once per split. Assemble predictions per path, then backtest continuous positions with Tradewind; never concatenate restarted NAVs. CPCV is not forward-only.

```python
from pwb.research_validation import PurgedCombinatorialCV
cv = PurgedCombinatorialCV(starts, ends, n_groups=6, n_test_groups=2,
                           embargo_periods=2)
splits = list(cv.split())
paths = cv.path_assignment()
# Fit independently for each split, predict only test rows.
# Reconstruct with cv.group_indices(group).
```

4. Build a complete aligned matrix of candidate net excess returns. Report missing/failed runs separately, never silently omit them. CSCV cannot compute Sharpe on constant or missing series; report that limitation. Choose even n_blocks with equal sized blocks.

```python
from pwb.research_overfitting import probability_of_backtest_overfitting
result = probability_of_backtest_overfitting(candidate_returns, n_blocks=8)
# Report pbo, strict_below_median, counts and split evidence.
```

5. PSR and DSR use per-observation Sharpe ratios and Pearson kurtosis. Supply a defensible number of independent trials and dispersion on that scale. Keep all attempts; a grid predeclared as one workflow operation is not automatically one independent statistical trial. No automatic effective trial count or serial-dependence correction.

```python
from pwb.research_statistics import (
    estimate_sharpe, probabilistic_sharpe_ratio, deflated_sharpe_ratio)
estimate = estimate_sharpe(net_excess_returns)
psr = probabilistic_sharpe_ratio(estimate)
dsr = deflated_sharpe_ratio(estimate, trial_sharpe_std, independent_trials)
```

6. Report versions, timings, split and ranking conventions, trial log, assumptions, sensitivity and uncertainty. Use prospective validation for deployment claims. PBO/DSR do not establish profitability.

For forward-only tuning and binary calibration, load `nested-model-selection`. CPCV is useful for development path dispersion but cannot replace deployment chronology. For an integrated research decision plan, load `afml-research-workflow`.
