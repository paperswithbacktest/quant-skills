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
  sequential-bootstrap, portfolio-construction, activity-bars, probability-bet-sizing,
  feature-importance, market-microstructure, entropy-features, structural-breaks.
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

## Native plugin package

The root portable Agent Plugins manifest and compatibility manifests package
the same skills and the existing remote PWB MCP endpoint. No credentials
are included; authenticate with your PWB account and respect its rights.

```sh
python scripts/build_plugin.py --output dist/pwb-quant-skills.zip
```

For local Claude Code testing, clone this repository and run
`claude --plugin-dir /absolute/path/to/quant-skills`. Validate with
`claude plugin validate /absolute/path/to/quant-skills`.
For OpenAI-compatible clients, use the portable package or the Codex
compatibility manifest following the client's installation instructions.
See [Claude plugin docs](https://code.claude.com/docs/en/plugins) and
[OpenAI packaging docs](https://developers.openai.com/plugins/build/plugins).
The manifests and archive are tested structurally; client installation,
OAuth end-to-end testing and public marketplace approval remain separate.
The OpenAI public directory requires a plugin submission and review.

Use the official PWB MCP to discover current datasets, strategy catalog and
account capabilities. Keep experiments local by default. Never bypass data rights.

## Contributing

Respect Apache-2.0 and third-party licenses. Do not include proprietary strategies,
restricted data, credentials or unpublished research. Add scientific references,
testable examples and explicit assumptions. See [architecture](docs/architecture.md).

## Method coverage

See [the AFML / mlfinlab functional coverage map](docs/afml-coverage.md). Algorithms are independently implemented from scientific definitions; no source code from the restrictive fork is redistributed.

## Evaluation

See [the benchmark protocol](benchmarks/README.md). No comparative agent benchmark has been run yet.
