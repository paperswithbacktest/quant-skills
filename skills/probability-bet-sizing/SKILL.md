---
name: probability-bet-sizing
description: Transform calibrated class probabilities into bounded exposure targets and validate risk in Tradewind.
---

# Probability bet sizing

Reference: López de Prado, AFML chapter 10. Separate the primary side model
from the confidence model. Obtain calibrated probabilities from training-only
model fits and select sizing assumptions without using the final holdout.

```python
from pwb.research_sizing import probability_bet_size
target = probability_bet_size(probability, n_classes=2, side=primary_side)
```

Check the installed API. The transform compares a class probability with
chance probability, then applies a normal CDF to a standardized difference.
Default clips below-chance conviction to zero; reversal is an explicit choice
and should not be used casually for a meta-label classifier. Targets are
bounded signed fractions, not orders or optimal Kelly fractions.
Apply exposure limits, leverage, liquidity, financing and portfolio risk
separately. Backtest actual orders and costs in Tradewind. Compare fixed-size
and simple calibrated sizing baselines. Report calibration, turnover,
drawdown and independent holdout; do not infer profitability from confidence.

For simultaneous signals in one instrument, the optional
`pwb.research_diagnostics.average_active_bets(decisions, starts, ends, sizes)`
averages bounded signed targets over half-open active intervals; zero
when nothing is active. Only pass expiries or closure events known at the
decision. A realized future barrier end is not a known expiry; use an
event-driven update for such closures. Apply portfolio-level constraints
after aggregation and execute separately in Tradewind.
