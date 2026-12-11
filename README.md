# PWB Quant Skills

Apache-2.0 agent skills for rigorous quantitative research and systematic
trading, maintained by [Papers With Backtest](https://paperswithbacktest.com).
Early development: these skills are research aids, not investment advice or
live-trading instructions. They have not yet been benchmarked against other
agent skill collections.

## Skills

Start with `afml-research-workflow` for a decision-driven financial ML research plan; load individual methods on demand.

- Getting started: pwb-getting-started, market-data-selection.
- Academic research: alpha-discovery, paper-to-strategy, strategy-replication.
- Validation: backtest-audit, common-pitfalls, financial-ml-validation,
  overfitting-detection, strategy-falsification, regime-analysis.
- Financial ML and allocation: event-labeling, fractional-differentiation,
  sequential-bootstrap, portfolio-construction, activity-bars, probability-bet-sizing,
  feature-importance, market-microstructure, entropy-features, structural-breaks,
  nested-model-selection, sequential-ensemble, feature-dependence.
- Iteration: strategy-improvement, transaction-cost-modeling, quant-autoresearch.

## Install

### Claude Code

In Claude Code 2.1.275 or later:

```text
/plugin install pwb-quant-skills --marketplace paperswithbacktest/quant-skills
```

For a local checkout, start Claude Code with
`claude --plugin-dir /absolute/path/to/quant-skills`.

### Codex CLI

```sh
codex plugin marketplace add paperswithbacktest/quant-skills --ref v0.2.1
codex plugin add pwb-quant-skills@papers-with-backtest
```

For Codex in the ChatGPT desktop app, open a checkout of this repository and
select the **Papers With Backtest** source in the Plugins Directory. The
repository marketplace is defined in `.agents/plugins/marketplace.json`.
This installation path uses the GitHub marketplace; the universal public
directory has a separate submission and review process.

### Codex minimal profile

For a short local profile focused on execution and research API receipts, see
the [experimental Codex profile](profiles/codex-minimal/README.md).

### Guided strategy development

For a step-by-step workflow that stores checkpoints in a local MCP server,
see [strategy development](workflows/strategy-development/README.md).
Use the workflow for orchestration and load technical skills at the relevant step.

### Use the skills over MCP

The bundled MCP server connects to `https://paperswithbacktest.com/api/mcp`.
The clients discover OAuth through the server's published MCP metadata.
Sign in with your PWB account to call connected tools. `list_skills`
discovers the available public documents and `get_skill` reads one by name.
For offline research, use the installed skill instructions with local data
and Python. An account is only needed for connected PWB tools and data that
require one.

## Python compatibility

The instructions run in the agent client. Python examples need a separate
environment with [PWB Toolbox](https://github.com/paperswithbacktest/pwb-toolbox)
(import `pwb`) and [Tradewind](https://github.com/paperswithbacktest/tradewind).
The published `paperswithbacktest==0.2.9` wheel includes the
`pwb.research_*` APIs used in the numerical examples. Use a fresh environment:

```sh
python -m venv .venv
.venv/bin/python -m pip install \
  "paperswithbacktest==0.2.9" \
  "tradewind==0.0.9" "pandas==2.3.3" "numpy==2.2.6"
```

Keep catalog replication environments on their original pins. See the
[offline Tradewind smoke test](https://github.com/paperswithbacktest/pwb-toolbox/blob/b3a193c91afa66c6f105ba2e7e51c2b87e272719/docs/research-workflow.md)
and [method coverage](https://github.com/paperswithbacktest/quant-skills/blob/main/docs/afml-coverage.md).

## Build and distribute

The canonical content lives in `skills/`. Releases from this repository
distribute the same instructions as a JSON bundle and a portable plugin ZIP.

```sh
python -m unittest discover -s tests -v
python scripts/build_bundle.py --output dist/skills.json
python scripts/build_plugin.py --output dist/pwb-quant-skills.zip
```

## Contributing

Respect Apache-2.0 and third-party licenses. Do not include proprietary strategies,
restricted data, credentials or unpublished research. Add scientific references,
testable examples and explicit assumptions. See [architecture](https://github.com/paperswithbacktest/quant-skills/blob/main/docs/architecture.md).

## Method coverage

See [source selection and adaptation audit](docs/source-audit.md) for workflow provenance.

See [the AFML / mlfinlab functional coverage map](https://github.com/paperswithbacktest/quant-skills/blob/main/docs/afml-coverage.md). Algorithms are independently implemented from scientific definitions; no source code from the restrictive fork is redistributed.

## Evaluation

The private evaluation protocol uses a frozen, stratified 39-paper cohort and a reproducible campaign runner, with 12 public synthetic audit/control cases. The campaign runner requires an isolated, credentialed agent adapter and independent grading; its mock-adapter tests are not comparative agent results.


See the [benchmark protocol](benchmarks/README.md) and the [experimental paired pilot](docs/codex-minimal-pilot.md).
