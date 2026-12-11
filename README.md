# PWB Quant Skills

Apache-2.0 agent skills for rigorous quantitative research and systematic
trading, maintained by [Papers With Backtest](https://paperswithbacktest.com).
Early development: these skills are research aids, not investment advice or
live-trading instructions. They have not yet been benchmarked against other
agent skill collections.

## Skills

- Getting started: pwb-getting-started, market-data-selection.
- Academic research: alpha-discovery, paper-to-strategy, strategy-replication.
- Validation: backtest-audit, common-pitfalls, financial-ml-validation,
  overfitting-detection, strategy-falsification, regime-analysis.
- Financial ML and allocation: event-labeling, fractional-differentiation,
  sequential-bootstrap, portfolio-construction.
- Iteration: strategy-improvement, transaction-cost-modeling, quant-autoresearch.

Each directory in skills/ is an Agent Skill. Consult your client's current
instructions for installing local skills; the repository uses the SKILL.md
format. Numerical APIs are in [PWB Toolbox](https://github.com/paperswithbacktest/pwb-toolbox),
execution in [Tradewind](https://github.com/paperswithbacktest/tradewind).
Check installed versions: new APIs may be present on main before a PyPI release.
Do not silently change a pinned backtest environment.

## Distribution

The canonical content lives in skills/. To generate a deterministic bundle
for an integration pinned to a reviewed commit:

```sh
python scripts/build_bundle.py --output dist/skills.json
python -m unittest discover -s tests -v
```

Planned MCP and native client packaging is separate from the instruction bundle.
Use the official PWB MCP to discover current datasets, strategy catalog and
account capabilities. Keep experiments local by default. Never bypass data rights.

## Contributing

Respect Apache-2.0 and third-party licenses. Do not include proprietary strategies,
restricted data, credentials or unpublished research. Add scientific references,
testable examples and explicit assumptions. See [architecture](docs/architecture.md).
