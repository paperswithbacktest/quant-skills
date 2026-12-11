---
name: financial-ml-validation
description: Choose leakage-aware validation and multiple-testing diagnostics for financial ML with PWB Toolbox and Tradewind.
---

# Financial ML validation

References: López de Prado, Advances in Financial Machine Learning (Wiley, 2018), chapters 7, 11, 12 and 14; Bailey et al., The Probability of Backtest Overfitting (2017); Bailey and López de Prado, The Deflated Sharpe Ratio (2014).

1. Define feature availability and label intervals. Reserve an untouched chronological holdout before research. Fit preprocessing separately in each fold.
2. Check the installed version and imports below. For research APIs missing from the installed package, use a separate environment pinned to a Toolbox release or reviewed source commit that contains them. Keep catalog replication on its original package pins. Consult `get_backtest_guide` when MCP is connected.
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

4. If tuning hyperparameters, search within each outer training set. Set aside the final holdout and remove research labels that extend into it before building the outer splitter. Freeze the scoring rule, search grid, split design and fit budget first. This example assumes NumPy arrays `X` and `y`, binary labels 0 and 1, and aligned datetime sequences `starts` and `ends`. Each inner training fold needs both classes and enough rows for the largest neighborhood.

```python
import numpy as np
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

pipeline = make_pipeline(StandardScaler(), KNeighborsClassifier())
outer_predictions = []
for fold in splits:
    train = fold.train
    inner = PurgedCombinatorialCV(np.asarray(starts)[train], np.asarray(ends)[train],
                                 n_groups=3, embargo_periods=2)
    search = GridSearchCV(
        pipeline, {"kneighborsclassifier__n_neighbors": [5, 15, 30]},
        cv=[(split.train, split.test) for split in inner.split()],
        scoring="neg_brier_score", error_score="raise",
    )
    search.fit(X[train], y[train])
    outer_predictions.append((fold.test, search.predict_proba(X[fold.test])[:, 1]))
```

   Inner indices are relative to the outer training arrays. GridSearchCV refits the chosen pipeline on that training set. Log the grid scores and selected parameters for each fold. Stitch only the predictions from the matching test groups onto each CPCV path. For a forward-only study, use time-ordered splits in both loops. Freeze a selection and training procedure before evaluating the chronological holdout once.

5. Build a complete aligned matrix of candidate net excess returns. Report missing/failed runs separately, never silently omit them. CSCV cannot compute Sharpe on constant or missing series; report that limitation. Choose even n_blocks with equal sized blocks.

```python
from pwb.research_overfitting import probability_of_backtest_overfitting
result = probability_of_backtest_overfitting(candidate_returns, n_blocks=8)
# Report pbo, strict_below_median, counts and split evidence.
```

6. PSR and DSR use per-observation Sharpe ratios and Pearson kurtosis. Supply a defensible number of independent trials and dispersion on that scale. Keep all attempts; a grid predeclared as one workflow operation is not automatically one independent statistical trial. An effective trial estimate is a sensitivity heuristic, not a serial-dependence correction.

```python
from pwb.research_statistics import (
    estimate_sharpe, probabilistic_sharpe_ratio, deflated_sharpe_ratio)
estimate = estimate_sharpe(net_excess_returns)
psr = probabilistic_sharpe_ratio(estimate)
dsr = deflated_sharpe_ratio(estimate, trial_sharpe_std, independent_trials)
```

For the optional PWB trial dependence and track-record diagnostics, check
the installed research API before use:

```python
from pwb.research_diagnostics import (
    effective_trial_count, dsr_sensitivity, minimum_track_record_length)
dependence = effective_trial_count(candidate_returns, unobserved_trials=missing_trial_count)
sensitivity = dsr_sensitivity(estimate, trial_sharpe_std, dependence)
min_observations = minimum_track_record_length(estimate, confidence=.95)
```

Report raw and effective counts and both DSR values. The effective count
clusters absolute correlations and discounts redundancy within clusters;
it is not a calibrated sampling distribution. Missing attempts count
without a redundancy discount. Supply the dispersion independently;
never infer missing Sharpes from the winner. Minimum track record length
is an inversion of the PSR moment approximation, not a forecast.

7. Report versions, timings, split and ranking conventions, trial log, assumptions, sensitivity and uncertainty. Use prospective validation for deployment claims. PBO/DSR do not establish profitability.

For forward-only tuning and binary calibration using Toolbox's integrated APIs, load `nested-model-selection`. CPCV is useful for development path dispersion but cannot replace deployment chronology. For the decision-driven financial ML plan, load `afml-research-workflow`.
