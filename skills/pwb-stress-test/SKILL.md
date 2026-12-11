---
name: pwb-stress-test
description: Use when asked to audit, review, stress-test or challenge a backtest or trading strategy, to check whether results are too good to be true, or before trusting, publishing or trading one. Finds look-ahead, survivorship, cost, margin and selection defects, then runs subperiod, cost, delay, placebo and deflated-Sharpe tests.
---

# Attack a strategy before believing it

Read the code and the data flow, not the Sharpe. Fix a measurement defect
before judging the idea: a broken run is not evidence either way.

## 1. Defects to look for (cite file:line for each)

- **Look-ahead.** Positive indices (`d.close[1]`), `shift(-n)`, signals on the
  close filled at that close, fundamentals joined on period end instead of
  filing date, a full-sample normalisation or fit, `decision_time` with
  self-loaded daily data (`load_dataset`/`get_pricing` keep the day's close;
  the `execution` check sees only the strategy's class). Run
  `python -m pwb.backtesting.lookahead strategy.py`, but read the code too: its
  pattern catches `data.close[1]` and `self.datas[0].close[1]`, not a loop
  variable such as `d.close[1]`.
- **Universe.** A fixed list of today's stocks (today's index members)
  replayed over years, delisted names dropped, a lookback reaching back
  before a name joined `"sp500"`/`"liquid1000"` (a flat feed), ticker reuse
  (one symbol, several companies) or splits creating jumps.
- **Costs.** Fees forgotten, a flat `broker_kwargs` commission replacing
  measured spreads, a spread charged once per round trip, shorts with
  `short_borrow_bps` at 0 (`costs` check: "short leg carries no borrow cost").
- **Books.** Net above gross on any day, or gross and net from two runs.
- **Funding.** `funding_audit["margin"] > 0`, `run_report["underfunded"]`,
  `exposure_cap < 1` read as the published sizing, a NAV through zero.
- **Prices.** Forward-filled closes after a delisting, flat stale bars
  traded as prices, `d.close` (back-adjusted) used as a price level.
- **Statistics.** Overlapping windows counted as independent observations;
  settings chosen after seeing results and absent from the trial count N.
- **Harness checks.** Quote `strategy.checks["items"]`: any `fail`, every `warn`.

## 2. Tests (on the corrected run)

| Test | How | Fails when |
| --- | --- | --- |
| Uncertainty | annual Sharpe ± 1/√years | interval includes 0 |
| Subperiods | 3 contiguous thirds | one third carries the result |
| Costs ×2, ×3 | `cost_stress(marks, k)` on the same book; rerun if sizing depends on cash | net edge gone at ×2 |
| One-day delay | parameter reading `[-1]` instead of `[0]` | most of the edge disappears |
| Placebo | block-shuffled signal, `placebo_pvalue` | p ≥ 0.05 |
| Selection | N = every variant tried; `deflated` (DSR) and, with ≥ 2 aligned candidates, `pbo` | DSR < 0.95 or PBO > 0.5 |

The numbers come from `pwb.research_statistics` (`estimate_sharpe`,
`deflated_sharpe_ratio`), `pwb.research_overfitting`
(`probability_of_backtest_overfitting`) and
`pwb.research_diagnostics.effective_trial_count` when candidates are
correlated: [`examples/stress_tests.py`](https://github.com/paperswithbacktest/quant-skills/blob/main/examples/stress_tests.py).
Feed them net returns on common dates, never forward-filled. For a fitted
model, validate with `pwb.research_validation.PurgedCombinatorialCV` built on
each label's real start and end dates (datetimes, not row numbers), and fit
only inside each training split.

With the PWB MCP: `research_evidence(query=...)` and
`get_strategy(slug=..., include=["replication"])` show how the catalog's own
replication of the same paper went; `get_strategy_lineage(slug=...)` gives
the deflated Sharpe of a workspace strategy's whole family.

## 3. Output

1. Defect list: location, evidence (a line, a fixture, a number), impact,
   fix. Critical first.
2. Test table: test, measured value, pass / fail / uninformative (too few
   years, no short data).
3. Verdict: **rejected**, **inconclusive** or **provisionally supported**, and
   what result would change it. A critical defect left open forbids
   "supported". Never promise future returns.

To try fixes or variants, use `pwb-improve`; each one adds to N.
