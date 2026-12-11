# PWB Quant Skills

Four agent skills for systematic trading research, by
[Papers With Backtest](https://paperswithbacktest.com). Each one leans on
what PWB has: a catalog of academic papers backtested on one harness, with
in-sample, out-of-sample and replication verdicts; point-in-time data;
[Tradewind](https://github.com/paperswithbacktest/tradewind); and
[pwb-toolbox](https://github.com/paperswithbacktest/pwb-toolbox) (`pip install paperswithbacktest`, import `pwb`).

| Skill | Use it to |
| --- | --- |
| [`pwb-find-ideas`](skills/pwb-find-ideas/SKILL.md) | Search the catalog for what held up after costs and publication, what failed and what was already tried, then write one falsifiable hypothesis. |
| [`pwb-backtest`](skills/pwb-backtest/SKILL.md) | Backtest an idea or a paper on PWB data: point-in-time universe and data, measured per-name costs, next-open fills, gross and net from one book, no margin refusal. |
| [`pwb-stress-test`](skills/pwb-stress-test/SKILL.md) | Find look-ahead, survivorship, cost, margin and selection defects, then test subperiods, costs ×2-3, delay, placebo, deflated Sharpe and PBO. |
| [`pwb-improve`](skills/pwb-improve/SKILL.md) | Improve a strategy against its current version: every variant counted, paired comparison, sealed holdout, keep the reference when the gain is not distinguishable. |

Each skill has a short, tested example in [`examples/`](examples/). Research
aids, not investment advice.

## Install

**Claude Code**

```text
/plugin marketplace add paperswithbacktest/quant-skills
/plugin install pwb-quant-skills@papers-with-backtest
```

From a checkout: `claude --plugin-dir /absolute/path/to/quant-skills`.

**Codex CLI**

```sh
codex plugin marketplace add paperswithbacktest/quant-skills --ref v0.3.0
codex plugin add pwb-quant-skills@papers-with-backtest
```

**Over MCP.** The plugin connects the PWB MCP server,
`https://paperswithbacktest.com/api/mcp` (sign in with a PWB account; catalog
search is free). The MCP is to serve the same skills through `list_skills`
and `get_skill`, from the same release tag.

**Python.** The examples run with:

```sh
python -m venv .venv
.venv/bin/pip install "paperswithbacktest==0.2.9" "tradewind==0.0.9"
```

Loading PWB data needs `PWB_API_KEY` (the MCP tool `issue_data_key` issues
one). The tests run offline on synthetic data.

## Develop

```sh
QS_REQUIRE_PWB=1 python -m unittest discover -s tests -v
python scripts/build_bundle.py --output dist/skills.json
python scripts/build_plugin.py --output dist/pwb-quant-skills.zip
```

`skills/` is the only source: the bundle, the plugin ZIP and the MCP all
serve it. Tests check every API a skill cites against the pinned packages
and the MCP tool list. Do not add proprietary strategies, restricted data,
credentials or unpublished research. Apache-2.0.
