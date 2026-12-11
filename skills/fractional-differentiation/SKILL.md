---
name: fractional-differentiation
description: Build causal fixed-width fractional-difference features and select their order inside training folds.
---

# Fractional differentiation

Reference: López de Prado, AFML chapter 5. Preserve memory while investigating stationarity.

```python
from pwb.research_features import fractional_difference, fractional_weights
weights = fractional_weights(d, tolerance=1e-4)
feature = fractional_difference(prices, d, tolerance=1e-4)
```

Check the installed Toolbox version/import first. The supported order is between zero and one; coefficients are lag ordered, truncated at the first magnitude below tolerance. This is not a bound on total discarded mass. Initial warmup is missing; do not backfill it.
Select order and tolerance using training data only, compare stationarity and memory retention, freeze before test scoring, and permit historical warmup from earlier available observations. Reject nonfinite or unordered inputs. Test that changing later observations leaves earlier features unchanged. Record weights, versions and split dates. Do not infer alpha from stationarity alone.
