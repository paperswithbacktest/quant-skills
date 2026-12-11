---
name: pwb-getting-started
description: Set up a reproducible systematic research environment with PWB Toolbox and Tradewind; choose local or connected data access.
---

# PWB research setup

1. Ask which market, horizon, universe, and data rights apply. Never assume a paid subscription.
2. Use an isolated Python environment. Install compatible, pinned versions of `paperswithbacktest` (import `pwb`) and `tradewind`; inspect the installed versions and current upstream documentation before writing code.
3. For PWB datasets, use `pwb.datasets.load_dataset` or `get_pricing`. Confirm schema, date availability, units, adjustments, and universe. Limit intraday reads by dates and columns. Keep credentials in environment variables; never print them.
4. Use Tradewind via the documented PWB backtesting interface. On local or synthetic data, do not require PWB credentials.
5. If the PWB MCP is connected, inspect its advertised tools and account capabilities before retrieving catalog entries. Do not invent tool names or bypass quotas. Execute research locally unless an explicitly supported execution tool is available.
6. Record package versions, dataset revisions, code revision, seed, date range and costs. Run a small smoke test first.

References: [PWB Toolbox](https://github.com/paperswithbacktest/pwb-toolbox), [Tradewind](https://github.com/paperswithbacktest/tradewind), [MCP guide](https://paperswithbacktest.com/docs/mcp/).
