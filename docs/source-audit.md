# Source audit and adaptation decisions

Reviewed on 2026-12-11. Metadata and commit identifiers are snapshots,
not ratings of empirical usefulness. Read selected files, not a full
security audit of every executable script. Do not run external skills
or install their scripts without reviewing their exact contents.

| Source (pinned revision) | License / adoption | Decision |
|---|---|---|
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills/tree/1a5bd05a8192789bf0a79712152beed209476963) | MIT, 10,575 stars | Inspected backtest-expert and data-quality-checker. Use stress-test matrices, explicit rule definitions, data/unit checks; avoid universal minimum sample or Sharpe cutoffs. Baseline for agent evaluation. |
| [agiprolabs/claude-trading-skills](https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706) | MIT, 624 stars | Inspected walk-forward and AMM slippage skills. Prefer documented PWB execution semantics. Correct the distinction between CPCV split count and path count. Do not adopt unverified venue fees or formulas indiscriminately. |
| [ML4T skills](https://github.com/ml4t/skills/tree/d15f42f23df7a372f241aafe3ad54fda61ada0de) | Apache-2.0, 68 stars | Reviewed catalog and packaging. Valuable concept → failure → corrected method → test pattern; adapt to PWB's APIs. Strong comparison baseline. |
| [Kryhr/26-quant-trading-skills](https://github.com/Kryhr/26-quant-trading-skills) | MIT metadata, 2 stars | Pinned content lookup failed; no code or instructions adopted. |
| [JayLunia/trading-agent-skills](https://github.com/JayLunia/trading-agent-skills/tree/d06b6044c880e27e3a86381155076df3a81df8be) | MIT, 0 stars | Directory inventory largely overlaps tradermonty; defer duplicate baseline absent evidence of added value. |
| [afml-book-skill](https://github.com/nutdnuy/afml-book-skill/tree/0c8a19fade178a12ef89238719085994f99473d6) | License file not found | Inspected root skill, decision sheet, patterns and chapter 9. Use the decision-driven end-to-end research approach, explicit information intervals, proper probability scoring and nested calibration. Independently authored PWB workflow, no external text or code bundled. |
| [mlfinpy](https://github.com/baobach/mlfinpy/tree/e21e4066164fafd6e59e1d067e75e6096bfc8d07) | MIT, 95 stars | Candidate numerical comparator; not imported or installed; inspect individual algorithms and test conventions before use. |
| [skfolio](https://github.com/skfolio/skfolio/tree/52f0340db3f6f25f23d46824c9ddb715caa88213) | BSD-3-Clause, 2,750 stars | Public documentation reviewed for clustered allocation variants. Candidate independent comparator; no dependency added. |
| [ML4T diagnostic](https://github.com/ml4t/diagnostic/tree/27032da72cec2d86db957db5d94eca2d374b961d) | MIT, 60 stars | Candidate numerical cross-check; not imported; test APIs and provenance before comparing. |
| [Quants.md](https://quants.md/skills/) | Not pinned | External workflow reference only until content and license are verified. |
| PWB mlfinlab fork | Restrictive license | Functional family inventory; implement independently from mathematical definitions. No source imported. |
| Internal PWB papers | Private | Review methodology, harness contract, factor fidelity and temporal availability rules. Publish only generic original instructions; no private strategy or source copied. |

The most useful combination is AFML's information-aware research process,
the systematic failure checks from backtest-expert and ML4T, and PWB's
actual data, catalog, experiment and engine APIs. Source-of-truth
instructions and examples are in this repository; numerical code is in
Toolbox; execution is in Tradewind; MCP exposes instructions and permitted
data/catalog operations. Where a third-party source is used as a comparator,
pin it and establish usage rights. No claims of superiority follow from
star counts or from this review; measure on paired tasks.

Additional source: [López de Prado's published innovations](https://www.quantresearch.org/Innovations.htm).
