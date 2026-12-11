---
name: structural-breaks
description: Assess fixed regression breaks and causal backward-supremum ADF statistics without treating ordinary p-values as scan thresholds.
---

# Structural breaks

References: López de Prado, AFML chapter 17; Chow (1960); Phillips, Shi and Yu (2015).
Define whether the task is a known fixed-date coefficient break, retrospective
explosiveness, or a real-time monitoring feature. Do not conflate CUSUM event
sampling with statistical structural-break inference.

```python
from pwb.research_breaks import chow_test, adf_t_statistic, bsadf_series
known_break = chow_test(X, y, split)
stat = bsadf_series(log_price_levels, min_window=60, lags=1,
                    max_window=250, max_regressions=20_000)
```

Check installed API. Chow requires a fixed breakpoint and classical
independent homoskedastic error assumptions for its F p-value. Do not scan
breaks and report the minimum nominal p-value as valid. The ADF statistic
is a level coefficient t-statistic, and BSADF maximizes it over start dates
for each endpoint. Fixed lag, deterministic terms and window limits matter.
The supplied function does not calibrate critical values. For detection,
predeclare the protocol and calibrate right-tail thresholds using independent
null simulations; ordinary ADF p-values are invalid for a supremum.
Do not declare a bubble or tradable signal from an uncalibrated statistic.
Validate prefix causality, computation budget and independent usefulness.
