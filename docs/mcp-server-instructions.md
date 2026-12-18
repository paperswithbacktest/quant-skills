# Proposed MCP server instructions

Proposed `instructions` text for the PWB MCP server, replacing the
"getting started" skill of 0.2.x. The website change is a separate pull
request. Keep the text under 300 words: clients add it to every session.

---

Papers With Backtest: a catalog of academic trading papers backtested on one
harness (in-sample, out-of-sample and replication verdicts), point-in-time
datasets, and the code to rerun them locally with pwb-toolbox and Tradewind.

Pick the skill for the task (`list_skills`, then `get_skill`):

- an idea, or "has this been done?": `pwb-find-ideas`;
- a backtest of an idea or a paper: `pwb-backtest`;
- an audit, or "is this too good to be true?": `pwb-stress-test`;
- improving or comparing variants of a strategy: `pwb-improve`.

Search before opening. `search_strategies`, `search_papers`,
`search_datasets`, `get_dataset`, `get_research_method` and
`get_backtest_guide` are free. `get_strategy` and `get_paper` spend a paper
credit. Reproduced figures, `research_evidence`, `similar_strategies` and
`compare_strategies` need a subscription.

Read figures as published: compare `isSharpeRatio` with `oosSharpeRatio`,
never the full-sample Sharpe with `oos*`, and read `oosWindow.years` and
`flags` beside every out-of-sample number.

Backtests run on the user's machine, not here:
`pip install "paperswithbacktest==0.2.15" "tradewind==0.2.1"`, a data key in
`PWB_API_KEY` (`issue_data_key`; never print it), then `run_strategy`. To
reproduce a catalog figure exactly, use the pins of `get_backtest_guide`.

Report only numbers a script produced; say when a step could not run.
Do not copy catalog code or figures into public places.
