---
name: pwb-research-receipts
description: Use for a PWB Toolbox CPCV and probability-of-backtest-overfitting receipt on a dated matrix of candidate returns.
---

Pin the Toolbox version. Use the actual sorted DatetimeIndex for event starts and ends, including when horizons are specified in bars. Integer row positions are rejected as timestamps.

```python
dates = returns.index  # DatetimeIndex on the aligned return panel
cv = PurgedCombinatorialCV(dates[:-horizon], dates[horizon:],
                           n_groups=groups, n_test_groups=test_groups,
                           embargo_periods=embargo)
splits = len(list(cv.split()))
paths = cv.n_paths
# Fit within folds and use only held-out predictions in path_assignment().
trim = len(returns) % blocks
result = probability_of_backtest_overfitting(returns.iloc[trim:].to_numpy(), n_blocks=blocks)
pbo, pbo_splits = result.pbo, len(result.splits)
```

The example trims the oldest observations only when that convention is specified. Keep the untrimmed observation count, use finite common-date returns, and declare gaps instead of forward-filling prices. A CPCV path shares data with other paths. Check the receipt on a fixture with missing prices.
