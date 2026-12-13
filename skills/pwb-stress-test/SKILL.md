---
name: pwb-stress-test
description: Use when asked to audit, review, stress-test or challenge a backtest or trading strategy, to check whether results are too good to be true, or before trusting, publishing or trading one. Finds look-ahead, universe, cost, borrow, calendar, funding and undeclared-tuning defects, backs each serious one with a number, then runs robustness tests.
---

# Attack a strategy before believing it

Read the code and the data flow, not the Sharpe.

## 1. Evidence rule

Call a defect **high** or critical only with a measured number: a
direct count (rows, days, rate charged against rate due) or, failing that,
one rerun with and without the fix on a short window or subset. Without it,
report **to verify** (low severity). Style remarks, a weak Sharpe or a
failed test from section 3 are not code defects. "No material defect
found" is a valid verdict; do not promote minor points.

## 2. Defects to look for (cite file:line)

- **Look-ahead.** `d.close[1]`, `shift(-n)`, a close-based signal filled at
  that close, fundamentals joined on period end instead of filing date,
  full-sample or centred fits. `decision_time` does not cut daily data the
  strategy loads itself (`load_dataset`, `get_pricing`).
  `python -m pwb.backtesting.lookahead strategy.py` misses loop variables.
- **Universe.** Today's members replayed over years, delisted names dropped,
  lookbacks before a name joined `"sp500"`/`"liquid1000"`, an instrument other than the rule's (spot for futures, price index
  for total return).
- **Costs.** A flat `broker_kwargs` commission replacing measured spreads,
  one spread per round trip.
- **Borrow.** Shorts at `short_borrow_bps` 0 or at one general rate while the
  selection shorts hard-to-borrow names (high short interest, small,
  distressed, recently listed). Compare the rate applied with what those
  names cost and measure the edge left.
- **Calendar.** Bars on days without a session, or around holidays, whose
  price is copied from the previous day; date rules (month end, holiday
  eves, turn of month) built from calendar days. Count rows where every
  price equals the previous close and trades that hit them.
- **Undeclared settings.** Exclusion lists (tickers, periods), constants more
  precise than the rule states, a loop or grid that keeps the best variant,
  comments such as "best". Rerun with the rule's or neighbouring values;
  count every variant in N.
- **Books and funding.** Gross and net from two runs,
  `funding_audit["margin"] > 0`, `run_report["underfunded"]`, NAV through 0.
- **Prices.** Forward-filled closes after a delisting, back-adjusted
  `d.close` used as a price level, ticker reuse, splits.
- **Harness checks.** Quote `strategy.checks["items"]`: any `fail`, every `warn`.

## 3. Tests (on the corrected run)

| Test | How | Fails when |
| --- | --- | --- |
| Uncertainty | annual Sharpe ± 1/√years | interval includes 0 |
| Subperiods | 3 contiguous thirds | one third carries the result |
| Costs ×2, ×3 | `cost_stress(marks, k)` on the same book | net edge gone at ×2 |
| One-day delay | read `[-1]` instead of `[0]` | most of the edge disappears |
| Placebo | block-shuffled signal, `placebo_pvalue` | p ≥ 0.05 |
| Selection | N = every variant tried; `deflated` (DSR), `pbo` with ≥ 2 candidates | DSR < 0.95 or PBO > 0.5 |

Use `pwb.research_statistics` (`deflated_sharpe_ratio`),
`pwb.research_overfitting` (`probability_of_backtest_overfitting`):
[`examples/stress_tests.py`](https://github.com/paperswithbacktest/quant-skills/blob/main/examples/stress_tests.py).

PWB MCP: `get_strategy(slug=..., include=["replication"])`.

## 4. Output

1. Defects, critical first: location, evidence (the number, or "to
   verify"), impact, fix.
2. Test table: value, pass / fail / uninformative.
3. Verdict: **rejected**, **inconclusive** or **provisionally supported**,
   and what would change it. An open measured defect forbids "supported";
   once it rejects, skip the remaining tests.

To try fixes or variants, use `pwb-improve`; each one adds to N.
