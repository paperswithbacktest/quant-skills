---
name: pwb-improve
description: Use when asked to improve, optimise, tune, extend or combine an existing trading strategy, or to compare a strategy with its variants. The current version stays the reference; every variant counts toward the trial total, is compared paired on the same dates and costs, and a sealed holdout decides once.
---

# Improve a strategy without fooling yourself

Most "improvements" are noise selected after the fact. The reference wins
unless a variant is distinguishably better on evidence it was not tuned on.

## Before any variant

1. **Freeze the reference.** Commit, symbols, start, `run_strategy` arguments
   (`margin`, `short_borrow_bps`, `decision_time`), versions. Rerun it with
   `pwb-backtest` and require its checks and funding to pass: improving a
   broken run measures the bug. Run `pwb-stress-test` if not done.
2. **Seal a holdout.** The last 20 to 30 % of the dates (or the period after
   the paper's publication). Nothing below looks at it until step 7.
3. **Declare** the mechanism each change targets, the change axes, the trial
   budget, the primary paired metric and the minimum useful gain.
4. **Check the catalog** with the PWB MCP: `similar_strategies(slug=...)` and
   `search_strategies(query=...)` show variants already measured; for a
   workspace strategy `compare_variants(slug=...)` lists its family on a
   common window and `get_strategy_lineage(slug=...)` its deflated Sharpe.

## Loop (development window only)

5. Smoke first: one decision and its fill, checks passing, before spending
   the budget. Include a simple comparator (equal weight, or the reference
   with fewer rules). One change per variant. Run it through the same `run_strategy` call as
   the reference: same dates, universe, costs, borrow, margin, execution.
   Log every run, failures included; N is the count of runs that informed a
   choice, informal ones too.
6. Compare **paired**: daily net return of the variant minus the reference
   on the dates both cover, a block-bootstrap interval of the mean
   difference, and the variant's deflated Sharpe at the current N
   (`pwb.research_statistics.deflated_sharpe_ratio`). Report what moved
   besides return: exposure, turnover, fees, borrow, drawdown. A gain that
   comes from more exposure is compared with the reference scaled to the
   same exposure. A winner at the edge of a grid is a warning, not a find.

```python
from paired_improvement import decide  # examples/paired_improvement.py
decide(reference_net, variant_net, trials=N, trial_sharpe_std=s)
# s: std of the variants' DAILY Sharpe ratios (not annualised; annual / 15.9)
# -> {"gain_ci": (low, high), "dsr": ..., "decision": "keep reference" | "adopt variant"}
```

## Decide once

7. Freeze one candidate and the rule ("adopt if the paired interval is
   above 0 and DSR ≥ 0.95"). Run reference and candidate once on the
   holdout, same settings.
8. If the candidate beats the reference but trails the simple comparator,
   say which part of its complexity pays. If the gain is not
   distinguishable, **keep the reference** and say so;
   that is a result. A failed holdout is not a new tuning set: a new idea
   needs new out-of-sample data.

## Output

Run table (variant, change, dev net Sharpe, paired gain and interval, DSR,
turnover, fees), N, the holdout result for reference and candidate, and the
decision with its reason. Tested helper:
[`examples/paired_improvement.py`](https://github.com/paperswithbacktest/quant-skills/blob/main/examples/paired_improvement.py).
Do not publish a variant as an improvement on development evidence alone.
