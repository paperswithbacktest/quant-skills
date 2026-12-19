---
name: pwb-backtest
description: Use when asked to backtest a trading idea, strategy or academic paper, or to write or fix strategy code with paperswithbacktest (import pwb), PWB data or Tradewind. Point-in-time data and universe, measured per-name costs, next-open fills, gross and net from one book, no margin refusal.
---

# Backtest on PWB data, honestly

## Setup

```sh
python -m venv .venv && .venv/bin/pip install "paperswithbacktest==0.2.15" "tradewind==0.2.1"
.venv/bin/python -m pwb.docs backtesting   # the harness manual
```

Data needs `PWB_API_KEY` in the environment (MCP `issue_data_key` issues a
short-lived one; never print it). To rerun a catalog strategy on the pins of
its published figures, read MCP `get_backtest_guide` first.

## Rules

1. **Engine.** `import pwb.backtesting as pwb_bt` before any `backtrader`
   import; `pwb_bt.engine_name()` must say `tradewind`. Subclass
   `pwb_bt.BaseStrategy` and call `super().next()` first in `next()`, even
   without orders: it records each bar's NAV.
2. **Universe point in time.** For US stocks pass `symbols=["sp500"]` or
   `["liquid1000"]` (the 500 or 1,000 most liquid US stocks each day,
   not an index: say so if the paper used one), never today's members as a
   list; screen with `self.is_member(d) and self.is_tradable(d)`. Delisted
   names stay in; `pit_exit` (`"hold"` or `"liquidate"`) closes leavers. A
   feed is flat before its name joins: a lookback there reads a flat price.
3. **Information point in time.** Use a datum from its publication date, not
   its period end (fundamentals by filing/reported date). Read only `[0]`
   and negative indices. Filter on a price level with `nominal=True` and
   `d.nominal[0]`; `d.close` is back-adjusted.
4. **Execution.** A market order sent in `next()` fills at the next open.
   For a rule decided near the close, pass `decision_time="15:50"` (US
   stocks and ETFs, bars before 2010 dropped); never `set_coc(True)`. One
   `order_target_*` per name and bar, reductions first.
   - `decision_time` cuts only the engine's bars: daily data the strategy
     loads (`load_dataset`, `get_pricing`, e.g. VIX) keeps the day's close.
     Lag it a day or the run looks ahead; the `execution` check misses
     loaders outside the strategy's class.
5. **Costs.** Each fill pays the name's measured half-spread for that year.
   Do not pass `broker_kwargs={"commission": ...}` on a real run: it replaces
   the measured schemes. A strategy's own `setcommission` is only a floor.
   If the book can short, set `short_borrow_bps` explicitly (e.g. 50).
6. **Funding.** State `margin="cash"` or `"reg_t"`. Run the published result
   with `deleverage=False`, then require `strategy.funding_audit["margin"] == 0`,
   `not strategy.run_report["underfunded"]` and `strategy.exposure_cap == 1.0`.
   A margin refusal or negative NAV is a sizing bug, not a result.
7. **Gross and net on the same book.** Accumulate `order.executed.comm` in
   `notify_order`, read `borrow_cost` each bar: gross = net + fees + borrow.
   Never call a second zero-cost run "gross": it trades another book.
8. **Checks.** `{i["id"]: i["status"] for i in strategy.checks["items"]}`:
   `lookahead`, `universe`, `execution` and `costs` must not `fail`; quote
   every `warn` and its summary.
9. **Receipts.** Report only figures from the script run alone
   (`python strategy.py`), never an estimate. Record
   `pwb.__version__`, `tradewind.__version__`, start date, symbols and run
   date.

## Template

```python
import pwb.backtesting as pwb_bt

class Strategy(pwb_bt.BaseStrategy):
    params = (("indicator_cls", None), ("indicator_kwargs", {}))
    def __init__(self):
        super().__init__(); self.fees = 0.0; self.marks = []
    def notify_order(self, order):
        if order.status == order.Completed:
            self.fees += order.executed.comm
    def next(self):
        super().next()
        self.marks.append((self.datas[0].datetime.date(0), self.broker.getvalue(),
                           self.fees, getattr(self, "borrow_cost", 0.0)))
        ...  # signals, then targets

strategy = pwb_bt.run_strategy(None, {}, Strategy, {}, ["sp500"], "2005-01-01",
                               1_000_000.0, margin="cash", deleverage=False,
                               short_borrow_bps=50)
print(strategy.run_report["checks"], strategy.run_report["borrow"])
```

Tested version (12-1 momentum): [`examples/backtest_same_book.py`](https://github.com/paperswithbacktest/quant-skills/blob/main/examples/backtest_same_book.py).

## Report

Window, universe, costs, borrow, margin account; gross and net CAGR and
Sharpe from the same marks; the four checks; funding audit. If a rule
cannot hold, say which claim it blocks; never substitute silently. For a
paper, list each rule as match/adaptation/unresolved. Then run
`pwb-stress-test`.
