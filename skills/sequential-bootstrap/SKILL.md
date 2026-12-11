---
name: sequential-bootstrap
description: Measure overlapping-label uniqueness and resample training events with a sequential bootstrap.
---

# Sequential bootstrap

Reference: López de Prado, AFML chapter 4. Build a binary bar-by-event indicator matrix from training-fold events only, using the actual event information intervals and observed bar calendar. Every event must cover at least one bar.

For one asset, the new `event_indicator(bars, starts, ends)` helper constructs the dense return-endpoint matrix for (start, end]. Pass explicit aligned DatetimeIndex inputs, only training-fold events, and keep the allocation under max_cells. `return_attribution_weights(indicator, log_returns)` allocates each realized log return across concurrent events and normalizes absolute event attribution to mean one. A zero total is undefined, not silently imputed. Check whether these APIs are available in the installed version.

```python
from pwb.research_sampling import average_uniqueness, sequential_bootstrap
uniqueness = average_uniqueness(indicator)
draws = sequential_bootstrap(indicator, sample_length=len(uniqueness), seed=42)
```

Verify installed functions. Each draw is with replacement; marginal uniqueness accounts for events already drawn. Use positional indices within the training fold. Record seed, matrix shape and concurrency. The dense implementation may be expensive for long histories; bound memory and compute before allocating it. Compare against conventional sampling in independent validation. No access to test labels, no claim of independent samples.

Optional: `time_decay_factors(uniqueness, decay=.5)` computes piecewise-linear factors along cumulative training-event uniqueness, oldest first. Nonnegative decay sets the extrapolated factor at cumulative zero; negative decay suppresses an initial uniqueness fraction. Multiply by training weights and renormalize only as required. Check installed API. Never calculate these factors from future test events.
