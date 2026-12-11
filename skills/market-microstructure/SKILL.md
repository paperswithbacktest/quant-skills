---
name: market-microstructure
description: Compute tick-rule direction, Roll spread and Amihud illiquidity from causally available market data.
---

# Market microstructure

Reference: AFML chapter 19, Roll (1984), Amihud (2002).
Identify which timestamps are actual ordered trades, quotes, or sampled
prices. Do not infer exchange aggressor flags from OHLCV bars. Confirm
PWB data coverage and account rights; unavailable data are a limitation.

```python
from pwb.research_microstructure import tick_rule, roll_spread, amihud_illiquidity
side = tick_rule(trade_prices)
spread = roll_spread(trailing_prices)
illiq = amihud_illiquidity(trailing_simple_returns, trailing_notional)
```

Check installed APIs. The tick-rule initial sign is unknown (zero); subsequent
unchanged prices inherit the previous sign. Roll uses adjacent price-change
covariance and returns NaN for positive covariance, not a fabricated zero
spread. Its output is in price units. Amihud is absolute simple return per
quote-currency notional; compare currencies, units and frequency first.
Use trailing windows with actual availability, and test future-perturbation
invariance. These estimates are features or cost proxies, not observed fills.
Validate against quotes/fills when available and model actual execution,
impact, commissions and financing independently in Tradewind.
