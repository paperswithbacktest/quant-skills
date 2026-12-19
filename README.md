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
codex plugin marketplace add paperswithbacktest/quant-skills --ref v0.3.3
codex plugin add pwb-quant-skills@papers-with-backtest
```

**Over MCP.** The plugin connects the PWB MCP server,
`https://paperswithbacktest.com/api/mcp` (sign in with a PWB account; catalog
search is free). The MCP serves the same skills through `list_skills`
and `get_skill`, from a release snapshot: v0.3.2 since 15 December 2026;
v0.3.3 once the website deployment planned for 20 December 2026 is done. Some clients cache the tool list of a connector:
reconnect it if `list_skills` and `get_skill` are missing.

**Python.** The examples run with:

```sh
python -m venv .venv
.venv/bin/pip install "paperswithbacktest==0.2.15" "tradewind==0.2.1"
```

Loading PWB data needs `PWB_API_KEY` (the MCP tool `issue_data_key` issues
one). The tests run offline on synthetic data.

## Compatibility

| quant-skills | paperswithbacktest (`pwb`) | Tradewind | PWB website and MCP | Status |
| --- | --- | --- | --- | --- |
| v0.3.3 (current) | 0.2.15 (pinned) | 0.2.1 (pinned) | v0.3.2 served by `list_skills` / `get_skill` until the deployment planned for 20 December 2026; 38 MCP tools | tests and CI run on 0.2.15 + 0.2.1 (checked 18-19 December 2026); the examples test is offline thanks to a fixed `cash_rate` |
| v0.3.0 to v0.3.2 | 0.2.9 | 0.0.9 | same four skills | original pins; not rerun on 18-19 December |
| v0.2.1 | not recorded | not recorded | served until 15 December 2026 (28 skills, replaced in 0.3.0) | superseded |

The website and its Airflow still run Tradewind 0.1.1 until the deployment of
20 December 2026; the recommended Tradewind is 0.2.2, not yet
tested here.

The pins above are the versions the tests and CI run against. Newer patch
versions usually work; the tests are the check. Tradewind 0.1.x is not
tested here.

## Other ways to install and directories

- Own marketplace (this repository): works today with Claude Code and Codex
  CLI, see Install.
- Anthropic directory on claude.ai
  ([how to submit](https://code.claude.com/docs/en/plugins/publish)) and OpenAI
  plugin directory
  ([how to submit](https://developers.openai.com/plugins/deploy/submission)):
  not submitted yet, so the plugin is not listed there.
- Community skill and MCP directories: not listed yet.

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
