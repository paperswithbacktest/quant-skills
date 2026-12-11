---
name: pwb-backtest
description: Use when asked to backtest a trading idea, strategy or academic paper, or to write or fix strategy code with paperswithbacktest (import pwb), PWB data or Tradewind. Point-in-time data and universe, measured per-name costs, next-open fills, gross and net from one book, no margin refusal.
---

# Backtest on PWB data, honestly

## Setup

```sh
python -m venv .venv && .venv/bin/pip install "paperswithbacktest==0.2.9" "tradewind==0.0.9"
.venv/bin/python -m pwb.docs backtesting   # the harness manual
```

Data needs `PWB_API_KEY` in the environment (MCP `issue_data_key` issues a
short-lived one; never print it). To rerun a catalog strategy on the exact
pins of its published figures, read MCP `get_backtest_guide` first.

## Rules

1. **Engine.** `import pwb.backtesting as pwb_bt` before any `backtrader`
   import; `pwb_bt.engine_name()` must say `tradewind`. Subclass
   `pwb_bt.BaseStrategy` and call `super().next()` first in `next()`, even on
   days without orders: it records the NAV of every bar.
2. **Universe point in time.** For US stocks pass `symbols=["sp500"]` or
   `["liquid1000"]` (the 500 or 1,000 most liquid US stocks each day,
   not an index: say so if the paper used one), never today's members as a
   list; screen with `self.is_member(d) and self.is_tradable(d)`. Delisted
   names stay in; `pit_exit` (`"hold"` or `"liquidate"`) closes leavers. A
   feed is flat while its name is outside: a lookback reaching before it
   joined reads that flat price.
3. **Information point in time.** Use a datum from its publication date, not
   its period end (fundamentals by filing or reported date). Read only `[0]`
   and negative indices. Filter on a price level with `nominal=True` and
   `d.nominal[0]`; `d.close` is back-adjusted.
4. **Execution.** A market order sent in `next()` fills at the next open.
   For a rule decided near the close, pass `decision_time="15:50"` (US
   stocks and ETFs, bars before 2010 dropped); never `set_coc(True)`. One
   `order_target_*` per name and bar, reductions first.
5. **Costs.** Each fill pays the name's measured half-spread for that year.
   Do not pass `broker_kwargs={"commission": ...}` on a real run: it replaces
   the measured schemes. A strategy's own `setcommission` is only a floor.
   Whenever the book can short, set `short_borrow_bps` explicitly (e.g. 50).
6. **Funding.** State `margin="cash"` or `"reg_t"`. Run the published result
   with `deleverage=False`, then require `strategy.funding_audit["margin"] == 0`,
   `not strategy.run_report["underfunded"]` and `strategy.exposure_cap == 1.0`.
   A margin refusal or a negative NAV is a bug in sizing, not a result.
7. **Gross and net on the same book.** Accumulate `order.executed.comm` in
   `notify_order`, read `borrow_cost` each bar: gross = net + fees + borrow.
   Never call a second zero-cost run "gross": it trades another book.
8. **Checks.** `{i["id"]: i["status"] for i in strategy.checks["items"]}`:
   `lookahead`, `universe`, `execution` and `costs` must not `fail`; quote
   every `warn` and its summary.
9. **Receipts.** Every figure you report comes from the script run alone
   (`python strategy.py`), not a notebook or an estimate. Record
   `pwb.__version__`, `tradewind.__version__`, start date, symbols and the
   run date.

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
        ...  # signal from [0] and negative indices, then targets

strategy = pwb_bt.run_strategy(None, {}, Strategy, {}, ["sp500"], "2005-01-01",
                               1_000_000.0, margin="cash", deleverage=False,
                               short_borrow_bps=50)
print(strategy.run_report["checks"], strategy.run_report["borrow"])
```

Tested version (12-1 momentum, `publishable` flag): [`examples/backtest_same_book.py`](https://github.com/paperswithbacktest/quant-skills/blob/main/examples/backtest_same_book.py).

## Report

Window, universe, costs, borrow, margin account; gross and net CAGR and
Sharpe from the same marks; the four checks; funding audit; versions. If
any rule above cannot hold (missing data, no point-in-time source), say
which claim it blocks instead of substituting silently. For a paper, list
each rule as match / adaptation / unresolved. Then run `pwb-stress-test`.
