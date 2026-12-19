"""pwb-backtest example: a point-in-time momentum book, gross and net on one book.

Every number printed comes from this script run alone (paperswithbacktest
0.2.15, Tradewind 0.2.1, a PWB data key in ``PWB_API_KEY``):

    python examples/backtest_same_book.py
"""
import json
import math

import pwb.backtesting as pwb_bt  # binds Tradewind before any backtrader import
from pwb.backtesting import bt


class SameBookStrategy(pwb_bt.BaseStrategy):
    """Records net NAV, cumulative fees and borrow on every bar of ONE book."""

    params = (("indicator_cls", None), ("indicator_kwargs", {}))

    def __init__(self):
        super().__init__()
        self.fees = 0.0
        self.fills = []
        self.marks = []

    def notify_order(self, order):
        if order.status == order.Completed:
            self.fees += order.executed.comm  # measured half-spread + any fee floor
            self.fills.append((order.data._name, bt.num2date(order.executed.dt).date(),
                               order.executed.price, order.executed.size))

    def next(self):
        super().next()  # first: the base class records the NAV of every bar
        self.marks.append((self.datas[0].datetime.date(0), self.broker.getvalue(),
                           self.fees, float(getattr(self, "borrow_cost", 0.0))))
        self.rebalance()

    def rebalance(self):
        raise NotImplementedError


class Momentum(SameBookStrategy):
    """Long the top names by 12-1 momentum among the members of the day, monthly."""

    params = (("top", 50), ("lookback", 252), ("skip", 21), ("gross", 0.95))

    def __init__(self):
        super().__init__()
        self.month = None
        self.tenure = {}  # consecutive bars as a member of the universe

    def rebalance(self):
        for d in self.datas:  # every bar: a feed is flat while its name is outside
            self.tenure[d._name] = self.tenure.get(d._name, 0) + 1 if self.is_member(d) else 0
        today = self.datas[0].datetime.date(0)
        if today.month == self.month:
            return
        self.month = today.month
        scores = {}
        for d in self.datas:
            # The whole lookback inside membership, so it never reads the flat line.
            if self.tenure[d._name] > self.p.lookback and self.is_tradable(d):
                scores[d._name] = d.close[-self.p.skip] / d.close[-self.p.lookback] - 1
        winners = set(sorted(scores, key=scores.get, reverse=True)[: self.p.top])
        weight = self.p.gross / max(len(winners), 1)
        for d in self.datas:  # reductions first, one target per name and bar
            if d._name not in winners and self.getposition(d).size:
                self.order_target_percent(d, target=0.0)
        for d in self.datas:
            if d._name in winners:
                self.order_target_percent(d, target=weight)


def same_book(strategy):
    """Net, fees, borrow and gross = net + fees + borrow, bar by bar."""
    rows = []
    for day, net, fees, borrow in strategy.marks:
        rows.append({"date": day.isoformat(), "net": net, "fees": fees,
                     "borrow": borrow, "gross": net + fees + borrow})
    return rows


def _annualised(navs, periods=252):
    rets = [b / a - 1 for a, b in zip(navs, navs[1:]) if a]
    if len(rets) < 2:
        return {"cagr": None, "sharpe": None}
    mean = sum(rets) / len(rets)
    sd = math.sqrt(sum((r - mean) ** 2 for r in rets) / (len(rets) - 1))
    years = len(rets) / periods
    return {"cagr": (navs[-1] / navs[0]) ** (1 / years) - 1,
            "sharpe": mean / sd * math.sqrt(periods) if sd else None}


def report(strategy):
    rows = same_book(strategy)
    checks = {i["id"]: i["status"] for i in strategy.checks["items"]}
    funding = strategy.funding_audit
    blocking = []
    if "fail" in checks.values():
        blocking.append("a harness check failed")
    if funding.get("margin"):
        blocking.append(f"{funding['margin']} orders refused for margin")
    if strategy.run_report.get("underfunded"):
        blocking.append("run underfunded")
    if strategy.exposure_cap < 1.0:
        blocking.append(f"targets scaled to {strategy.exposure_cap:.3f}")
    if any(r["net"] > r["gross"] + 1e-9 for r in rows):
        blocking.append("net above gross")
    return {
        "first_bar": rows[0]["date"], "last_bar": rows[-1]["date"],
        "gross": _annualised([r["gross"] for r in rows]),
        "net": _annualised([r["net"] for r in rows]),
        "fees": rows[-1]["fees"], "borrow": strategy.run_report["borrow"]["total"],
        "margin": strategy.run_report["margin"], "checks": checks,
        "publishable": not blocking, "blocking": blocking,
    }


def main(symbols=("sp500",), start="2005-01-01", strategy_kwargs=None, **run_kwargs):
    kwargs = dict(margin="cash", deleverage=False, short_borrow_bps=50)
    kwargs.update(run_kwargs)
    strategy = pwb_bt.run_strategy(None, {}, Momentum, strategy_kwargs or {}, list(symbols), start,
                                   1_000_000.0, **kwargs)
    print(json.dumps(report(strategy), indent=2, default=str))
    return strategy


if __name__ == "__main__":
    strategy = main()
