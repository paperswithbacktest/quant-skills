---
name: event-labeling
description: Create triple-barrier targets and meta-labels with PWB Toolbox for supervised financial ML.
---

# Event labeling

Use observed close-to-close prices to construct training targets, not executable fill simulations. Reference: López de Prado, AFML chapter 3.

1. Establish event start, vertical barrier, target scale and optionally primary side (+1/-1). Target and side must be knowable at start; use rolling features fitted on past data. Require unique ordered close timestamps; each event end must be observed.
For an activity-driven event schedule, `pwb.research_events.cusum_events(close, threshold)` returns timestamps of cumulative log-return threshold crossings. Set a fixed threshold or an aligned causal threshold determined before each return; do not estimate it from the whole sample.

2. Check installed Toolbox API; if absent, report the limitation or use a reviewed pinned version in a separate environment.

```python
from pwb.research_labeling import triple_barrier, meta_labels
labels = triple_barrier(close, events, profit_multiple=1., stop_multiple=1.)
y_meta = meta_labels(labels["signed_return"], round_trip_cost=estimated_cost)
```

3. Events contain end, target and optional side. Horizontal touches include the vertical timestamp; label 0 means expiry (not necessarily zero P&L). Meta-label 1 means positive realized signed return after supplied costs. Never use outputs as features.
4. Use realized exit timestamps as label end when constructing purged splits; account separately for feature lookback. Calibrate secondary model and decision thresholds without touching final holdout.
5. Test long, short, expiry and incomplete events. Evaluate actual fills, gap risk, costs, and latency in Tradewind. Report limitations of close-only labels.
