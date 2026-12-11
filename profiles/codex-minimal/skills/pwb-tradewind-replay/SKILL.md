---
name: pwb-tradewind-replay
description: Use for a Papers With Backtest strategy smoke test, a Tradewind funding or next-open execution audit, or a gross and net NAV comparison on the same book.
---

For Toolbox 0.2.9 and Tradewind 0.0.9, bind the engine before importing `pwb.backtesting`. The real runner takes `engine="tradewind"` and `margin="cash"` for a cash book. Keep `deleverage=False` when testing declared sizing; a hidden rescaling invalidates that comparison.

In every `Strategy.next()`, call `super().next()` before any scheduling or early return. The base method records the daily NAV and borrow, including on days with no orders. The cost capture wraps it. A subclass that skips it can submit and fill orders but cannot produce paired marks.

```python
with offline_inputs(), capture_costs(pwb_bt, Strategy):
    result = pwb_bt.run_strategy(
        None, {}, Strategy, {}, symbols, start_date, cash,
        engine="tradewind", margin="cash", deleverage=False,
        short_borrow_bps=borrow_bps,
    )
fees = sum(row["comm"] for row in result.order_journal["by_symbol"].values())
marks = paired_marks(result, fees)  # day, net, cumulative fees, cumulative borrow
```

The example uses the repo's offline input adapter and `tools/same_book_costs.py`; inspect their local names. Keep the strategy's intended fees and use 0 borrow only for a book without shorts. Gross NAV adds back recorded cumulative costs to the same net NAV. Keep the actual valuation calendar and the execution report.

Read `run_report["checks"]`, `run_report["funding"]["margin"]` and `run_report["same_bar_orders"]["orders"]`. Enable `PWB_HARNESS_CHECKS=1`; require execution and cost checks to pass. Submit one target per ticker and decision bar, reductions before increases. Verify a next-open fill and a nonzero cost on each leg of a round trip; a compile-only smoke result is insufficient. Report the engine, sample, and data revision.
