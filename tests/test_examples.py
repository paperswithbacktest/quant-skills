"""Run the four skill examples offline, on synthetic data.

The PWB loader is replaced by a synthetic panel; everything else is the
installed paperswithbacktest 0.2.15 / Tradewind 0.2.1 code path. CI sets
QS_REQUIRE_PWB=1 so that a missing package fails instead of skipping.
"""
import importlib.util
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

HAVE_PWB = all(importlib.util.find_spec(m) for m in ("pwb", "tradewind"))
if os.environ.get("QS_REQUIRE_PWB") == "1" and not HAVE_PWB:
    raise RuntimeError("paperswithbacktest and tradewind must be installed")
needs_pwb = unittest.skipUnless(HAVE_PWB, "paperswithbacktest/tradewind not installed")


def _row(slug, is_sharpe, oos_sharpe, years, flags=(), status="backtested"):
    return {"slug": slug, "metrics": {"isSharpeRatio": is_sharpe, "oosSharpeRatio": oos_sharpe},
            "oosWindow": {"years": years}, "flags": list(flags),
            "provenance": {"status": status}}


class PriorArtTest(unittest.TestCase):
    def test_labels(self):
        from prior_art import triage
        rows = [_row("a", 1.0, 0.9, 6), _row("b", 1.0, 0.2, 6), _row("c", 1.0, -0.1, 6),
                _row("d", 1.0, 1.5, 1.2, ["short_oos_window"]),
                _row("e", None, None, None, status="awaiting_data")]
        labels = {r["slug"]: r["label"] for r in triage(rows)}
        self.assertEqual(labels, {"a": "survived", "b": "decayed",
                                  "c": "failed after publication",
                                  "d": "too little out-of-sample", "e": "no measured figures"})


def _panel(symbols, start, n=700):
    import numpy as np
    import pandas as pd
    idx = pd.bdate_range(start, periods=n)
    frames = {}
    for i, s in enumerate(symbols):
        rng = np.random.default_rng(i)
        close = 100 * np.exp(np.cumsum(rng.normal(0.0004 * (i % 3), 0.012, n)))
        opn = close * (1 + rng.normal(0, 0.003, n))
        frames[s] = pd.DataFrame({"open": opn, "high": np.maximum(opn, close) * 1.002,
                                  "low": np.minimum(opn, close) * 0.998, "close": close,
                                  "volume": 1e6}, index=idx)
    return pd.concat(frames, axis=1)


@needs_pwb
class BacktestExampleTest(unittest.TestCase):
    def test_run_strategy_same_book(self):
        import pwb.datasets as pwb_ds
        import backtest_same_book as ex
        symbols = [f"S{i}" for i in range(8)]
        panel = _panel(symbols, "2018-01-01")
        original = pwb_ds.get_pricing
        pwb_ds.get_pricing = lambda symbol_list, **kw: panel[list(symbol_list)]
        try:
            # Offline only: a flat fee stands in for the measured spreads, and a
            # fixed cash_rate stands in for the short rate. Without it,
            # paperswithbacktest 0.2.15 loads All-Daily-Rates and needs a data key.
            strategy = ex.main(symbols, "2018-01-01", {"top": 3},
                               broker_kwargs={"commission": 0.001},
                               cash_rate=0.02)
        finally:
            pwb_ds.get_pricing = original
        out = ex.report(strategy)
        self.assertTrue(out["publishable"], out["blocking"])
        self.assertEqual(out["checks"]["execution"], "pass")
        self.assertGreater(out["fees"], 0)
        self.assertGreater(out["gross"]["cagr"], out["net"]["cagr"])
        rows = ex.same_book(strategy)
        self.assertEqual(len(rows), len(panel))
        self.assertTrue(all(r["gross"] >= r["net"] for r in rows))
        self.assertTrue(strategy.fills)
        for name, day, price, _ in strategy.fills:  # every fill at that day's open
            self.assertAlmostEqual(price, panel.loc[str(day), (name, "open")], places=6)


@needs_pwb
class StressExampleTest(unittest.TestCase):
    def setUp(self):
        import numpy as np
        import pandas as pd
        rng = np.random.default_rng(7)
        idx = pd.bdate_range("2010-01-01", periods=2520)
        self.noise = pd.DataFrame(rng.normal(0, 0.01, (len(idx), 20)), index=idx)
        self.edge = pd.Series(rng.normal(0.0008, 0.01, len(idx)), index=idx)

    def test_error_subperiods_dsr_pbo(self):
        import stress_tests as st
        res = st.sharpe_with_error(self.edge)
        self.assertAlmostEqual(res["se"], 1 / res["years"] ** 0.5)
        self.assertEqual(len(st.subperiods(self.edge, 3)), 3)
        best = self.noise.mean().idxmax()
        self.assertLess(st.deflated(self.noise[best], self.noise, trials=20), 0.95)
        self.assertGreater(st.deflated(self.edge, self.noise, trials=1), 0.95)
        self.assertGreater(st.pbo(self.noise), 0.2)

    def test_cost_stress_and_placebo(self):
        import numpy as np
        import pandas as pd
        import stress_tests as st
        marks = pd.DataFrame({"net": [100.0, 101.0], "fees": [0.0, 2.0]})
        self.assertEqual(list(st.cost_stress(marks, 3)), [100.0, 97.0])
        rng = np.random.default_rng(1)
        signal = pd.Series(np.sign(rng.normal(size=1000)))
        returns = pd.Series(rng.normal(0, 0.01, 1000))
        self.assertGreater(st.placebo_pvalue(returns, signal, draws=200), 0.05)
        self.assertLess(st.placebo_pvalue(returns + 0.005 * signal, signal, draws=200), 0.05)


@needs_pwb
class ImproveExampleTest(unittest.TestCase):
    def test_keeps_reference_on_noise_and_adopts_real_gain(self):
        import numpy as np
        import pandas as pd
        import paired_improvement as pi
        rng = np.random.default_rng(3)
        idx = pd.bdate_range("2012-01-01", periods=2520)
        ref = pd.Series(rng.normal(0.0003, 0.01, len(idx)), index=idx)
        noisy = ref + pd.Series(rng.normal(0, 0.002, len(idx)), index=idx)
        self.assertEqual(pi.decide(ref, noisy, trials=12, trial_sharpe_std=0.01)["decision"],
                         "keep reference")
        better = ref + 0.0006 + pd.Series(rng.normal(0, 0.001, len(idx)), index=idx)
        self.assertEqual(pi.decide(ref, better, trials=3, trial_sharpe_std=0.01)["decision"],
                         "adopt variant")
        with self.assertRaises(ValueError):
            pi.paired_difference(ref, better.iloc[:1000])


if __name__ == "__main__":
    unittest.main()
