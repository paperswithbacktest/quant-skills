"""Every API a skill cites must exist in the pinned packages or the PWB MCP.

Python names are resolved against the installed paperswithbacktest 0.2.15 and
Tradewind 0.2.1; MCP tool names against the list read from the live server
(https://paperswithbacktest.com/api/mcp) on 2026-12-11.
"""
import importlib
import importlib.util
import inspect
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
HAVE_PWB = all(importlib.util.find_spec(m) for m in ("pwb", "tradewind"))
if os.environ.get("QS_REQUIRE_PWB") == "1" and not HAVE_PWB:
    raise RuntimeError("paperswithbacktest and tradewind must be installed")

MCP_TOOLS = {
    "search_strategies", "search_papers", "search_datasets", "get_dataset",
    "get_research_method", "get_backtest_guide", "research_evidence",
    "similar_strategies", "compare_strategies", "get_strategy", "get_paper",
    "compare_variants", "get_strategy_lineage", "issue_data_key",
}
# Keyword arguments of calls that are not run_strategy (MCP tools, examples).
OTHER_KWARGS = {"query", "markets", "sort", "status", "slug", "include", "trials",
                "trial_sharpe_std", "target"}

# Helpers of examples/*.py that the skills call; each must exist there.
EXAMPLE_HELPERS = {"cost_stress": "stress_tests", "placebo_pvalue": "stress_tests",
                   "deflated": "stress_tests", "pbo": "stress_tests",
                   "decide": "paired_improvement"}
# Python or engine calls quoted in prose (not MCP tools).
PYTHON_CALLS = {"super", "next", "set_coc", "shift"}


def _texts():
    return {p.parent.name: p.read_text(encoding="utf-8") for p in SKILLS}


class McpToolNamesTest(unittest.TestCase):
    def test_called_tools_exist(self):
        for name, text in _texts().items():
            for tool in re.findall(r"`([a-z_]+)\(", text):
                if tool == "run_strategy" or tool in EXAMPLE_HELPERS or tool in PYTHON_CALLS:
                    continue
                with self.subTest(skill=name, tool=tool):
                    self.assertIn(tool, MCP_TOOLS)
            for word in re.findall(r"MCP `([a-z_]+)`", text):
                with self.subTest(skill=name, tool=word):
                    self.assertIn(word, MCP_TOOLS)


@unittest.skipUnless(HAVE_PWB, "paperswithbacktest/tradewind not installed")
class PythonApiTest(unittest.TestCase):
    def _resolve(self, dotted):
        parts = dotted.split(".")
        for cut in range(len(parts), 0, -1):
            try:
                obj = importlib.import_module(".".join(parts[:cut]))
            except ImportError:
                continue
            for attr in parts[cut:]:
                obj = getattr(obj, attr)
            return obj
        raise ImportError(dotted)

    def test_dotted_pwb_names_resolve(self):
        import pwb.backtesting  # noqa: F401  (binds the engine first)
        for name, text in _texts().items():
            for dotted in set(re.findall(r"\bpwb(?:\.[A-Za-z_]\w*)+", text)):
                with self.subTest(skill=name, name=dotted):
                    self._resolve(dotted.rstrip("."))
            for attr in set(re.findall(r"\bpwb_bt\.(\w+)", text)):
                with self.subTest(skill=name, name=f"pwb.backtesting.{attr}"):
                    self.assertTrue(hasattr(pwb.backtesting, attr))

    def test_keyword_arguments_exist(self):
        import pwb.backtesting as pwb_bt
        accepted = set(inspect.signature(pwb_bt.run_strategy).parameters)
        for name, text in _texts().items():
            for kwarg in set(re.findall(r"\b([a-z_]+)=(?!=)", text)):
                with self.subTest(skill=name, kwarg=kwarg):
                    self.assertIn(kwarg, accepted | OTHER_KWARGS)

    def test_example_helpers_exist(self):
        import sys
        sys.path.insert(0, str(ROOT / "examples"))
        for helper, module in EXAMPLE_HELPERS.items():
            with self.subTest(helper=helper):
                self.assertTrue(callable(getattr(importlib.import_module(module), helper)))

    def test_strategy_helpers_exist(self):
        import pwb.backtesting as pwb_bt
        for method in ("is_member", "is_tradable", "is_listed"):
            self.assertTrue(hasattr(pwb_bt.BaseStrategy, method))
        import pwb.research_diagnostics as diag
        self.assertTrue(callable(diag.effective_trial_count))

    def test_lookahead_scanner_scope_matches_the_skill(self):
        from pwb.backtesting.lookahead import analyse
        for code in ("x = self.data.close[1]\n", "x = self.datas[0].close[1]\n"):
            caught = analyse(code)
            self.assertGreater(caught["errors_count"] + caught["warnings_count"], 0, code)
        missed = analyse("for d in self.datas:\n    x = d.close[1]\n")
        self.assertEqual(missed["errors_count"] + missed["warnings_count"], 0)


if __name__ == "__main__":
    unittest.main()
