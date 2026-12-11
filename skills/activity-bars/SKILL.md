---
name: activity-bars
description: Construct causal tick, volume and notional bars and select activity-driven sampling thresholds.
---

# Activity bars

Reference: López de Prado, Advances in Financial Machine Learning, chapter 2.
Use actual ordered executions of one instrument, not minute OHLCV rows disguised
as trades. Verify dataset rights, timestamps, size units and quote currency.
Do not assume PWB has tick data for every market. Record the data revision.

```python
from pwb.research_events import activity_bars
bars = activity_bars(trades, threshold, kind="dollar")
```

Check the installed Toolbox API first. The input is a chronological
DatetimeIndex with positive price and size. Equal timestamps preserve execution
order. Select tick, volume or quote-notional threshold using training data only.
The first trade reaching the threshold closes the bar; overshoot stays in it.
An incomplete trailing bar is omitted by default. These are standard bars,
not adaptive imbalance/run bars. Test trade/volume/notional conservation,
prefix causality, and timestamp semantics. Make features available only at
bar completion, and execute orders on subsequently available prices in Tradewind.

## Adaptive bars

If the installed Toolbox supports it, use `pwb.research_adaptive_bars.adaptive_bars` with expected tick count and unconditional expected buy/sell activity calibrated from preceding observations. Select imbalance or runs mode and tick/volume/dollar units. Freeze the threshold at each bar start; update expectations causally. Inspect capped closes and partial bars rather than treating every close as an information threshold. Do not confuse runs with longest consecutive same-side trades. Reproduce prefix tests before using the clock in downstream labels.
