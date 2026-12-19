# Examples

One short example per skill. `tests/test_examples.py` runs each of them
offline, on synthetic data, with paperswithbacktest 0.2.15 and Tradewind 0.2.1.

| File | Skill | What it does |
| --- | --- | --- |
| `prior_art.py` | `pwb-find-ideas` | Labels `search_strategies` hits: survived, decayed, failed after publication, too little out-of-sample. |
| `backtest_same_book.py` | `pwb-backtest` | Point-in-time 12-1 momentum on `"sp500"` through `run_strategy`, gross and net from one book, a `publishable` flag. Needs `PWB_API_KEY` to run on real data. |
| `stress_tests.py` | `pwb-stress-test` | Sharpe and its error, subperiods, cost multiples, block placebo, deflated Sharpe, PBO. |
| `paired_improvement.py` | `pwb-improve` | Paired difference, block-bootstrap interval and deflated Sharpe; keeps the reference unless the gain is distinguishable. |

These test mechanisms, not an investment edge.
