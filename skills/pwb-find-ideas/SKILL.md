---
name: pwb-find-ideas
description: Use when the user wants a trading or investment strategy idea, asks whether an idea is new or already works, or wants to brainstorm a systematic strategy. Search the Papers With Backtest catalog of backtested papers first (what held up after costs and publication, what failed, which variants were tried), then write one falsifiable hypothesis.
---

# Find an idea worth testing

The catalog already holds thousands of papers backtested on one harness, with
in-sample and out-of-sample figures and replication verdicts. Read it before
inventing anything: most ideas have been tried, and the useful question is
what is still untested or what failed for a reason you can fix.

## Needs

The PWB MCP server (`https://paperswithbacktest.com/api/mcp`, installed with this
plugin). Free: `search_strategies`, `search_papers`, `search_datasets`,
`get_dataset`, `get_research_method`. Subscription: reproduced figures,
`research_evidence`, `similar_strategies`, `compare_strategies`.
`get_strategy` and `get_paper` spend a paper credit: open few, and only after
searching. Without the MCP, say so and mark the prior-art check incomplete.

## Procedure

1. **Restate** the request as market, horizon, signal and the mechanism you
   suspect. Ask one question only if the market is unknown.
2. **Prior art.** `search_strategies(query=..., markets=[...], sort="oos")`, then
   the same query with `status="awaiting_data"` (papers no dataset can run yet,
   with `blockedBy`) and `status="awaiting_measurement"` (figures withdrawn after
   a fix). Try two or three phrasings, including the academic name of the effect.
3. **Read figures correctly.** Compare `metrics.isSharpeRatio` with
   `metrics.oosSharpeRatio`, never the unprefixed full-sample Sharpe with `oos*`.
   Read `oosWindow.years` and `flags` beside every out-of-sample Sharpe; under
   three years, or with `short_oos_window`/`low_oos_volatility`, it says little.
   Sort hits with `examples/prior_art.py`: survived, decayed, failed after
   publication, too little out-of-sample, no figures.
4. **Verdicts.** `research_evidence(query=...)` lists replicates / partial /
   contradicts / untested, contradictions first. `untested` means the
   backtest did not test the claim, not that it failed.
5. **Redundancy.** For the closest survivor, `similar_strategies(slug=...)`: a
   new idea whose returns would move with an existing one adds little.
6. **Data.** `search_datasets(query=...)`, then `get_dataset(slug=...)` and read
   every caveat: start date, point-in-time availability, survivorship.
7. **Open at most three** with
   `get_strategy(slug=..., include=["abstract", "pseudocode", "replication"])`.

## Output: one hypothesis card

- **Mechanism**: who is on the other side, and why the gap persists (risk,
  constraint, slow information). A pattern without a mechanism is a fit.
- **Prediction**: sign, horizon, universe, the inputs known before the decision
  and their real publication lag.
- **Prior art**: the slugs read, their labels, and exactly what differs
  (formation, universe, execution, data). A new name is not a difference.
- **Benchmark** and a **negative control** that should erase the effect while
  keeping its exposures (shifted dates, matched placebo names).
- **Falsifier**: the result that rejects it, written before any backtest.
- **Trial budget**: how many variants will be tried; each counts later.

Stop rules: if the same rule `failed after publication` or `contradicts`, do
not re-propose it without a new mechanism. If the data is `awaiting_data`,
say which dataset blocks it. Never present a catalog figure as your own
result, and never copy premium code or figures into a public answer.

Next: `pwb-backtest` to test the card, `pwb-stress-test` to attack it.

Example: [`examples/prior_art.py`](https://github.com/paperswithbacktest/quant-skills/blob/main/examples/prior_art.py).
