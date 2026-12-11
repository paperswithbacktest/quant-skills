# Upstream Quant Skills and research libraries

Reviewed 11 December 2026. A collection's documentation and root license
establish scope and provenance. Runtime dependencies, data rights, and scripts
still need review before using a collection in a benchmark. Quant Skills
ships original instructions and uses the PWB research APIs.

## Agent Skill collections

| Source and reviewed revision | License | Coverage and decision |
| --- | --- | --- |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills/tree/1a5bd05a8192789bf0a79712152beed209476963) | MIT | Use as an independent benchmark condition. The [backtest-expert workflow](https://github.com/tradermonty/claude-trading-skills/blob/1a5bd05a8192789bf0a79712152beed209476963/plugins/backtesting/skills/backtest-expert/SKILL.md) covers hypothesis, stress tests, parameter stability and OOS review. Keep the PWB execution and data-availability conventions in our skills. |
| [ML4T Skills](https://github.com/ml4t/skills/tree/d15f42f23df7a372f241aafe3ad54fda61ada0de) | Apache-2.0 | Benchmark the financial ML workflow. Its [CPCV teaching example](https://github.com/ml4t/skills/blob/d15f42f23df7a372f241aafe3ad54fda61ada0de/validation/cpcv/SKILL.md) uses fixed row offsets. PWB's interval-based splitter supports variable label horizons, repeated start dates and defined embargo semantics. |
| [agiprolabs/claude-trading-skills](https://github.com/agiprolabs/claude-trading-skills/tree/981e1d736cdc02bdc1c55c74ec9224e956414706) | MIT | Consider for crypto-specific evaluation. Its [walk-forward skill](https://github.com/agiprolabs/claude-trading-skills/blob/981e1d736cdc02bdc1c55c74ec9224e956414706/skills/walk-forward-validation/SKILL.md) appears to conflate split count with CPCV path count. Its DSR example uses annualized Sharpe and inconsistent excess/Pearson kurtosis terminology. Keep the tested PWB definitions. |
| [Kryhr/26-quant-trading-skills](https://github.com/Kryhr/26-quant-trading-skills/tree/80c2f860f322207526ce7f31901234313253f263) | MIT | Compare the explicit audit evidence checklist if expanding the backtest audit rubric. No new methodology dependency. |
| [JayLunia/trading-agent-skills](https://github.com/JayLunia/trading-agent-skills/tree/d06b6044c880e27e3a86381155076df3a81df8be) | MIT | The sampled `backtest-expert/SKILL.md` is byte-identical to tradermonty's. A second condition using that skill would duplicate the comparison. |
| Quants.md [honest-backtest](https://quants.md/skills/honest-backtest/) and [strategy-from-paper](https://quants.md/skills/strategy-from-paper/) | Unverified | Public descriptions cover analogous execution and replication checks. Link only until a revision and a redistribution license are established. |

## Numerical libraries

- [mlfinpy (MIT)](https://github.com/baobach/mlfinpy/tree/e21e4066164fafd6e59e1d067e75e6096bfc8d07)
  includes tests for activity and adaptive bars and a CPCV module. Use as a
  possible external numerical oracle after reconciling indexing, interval and
  bar-completion conventions.
- [skfolio (BSD-3-Clause)](https://github.com/skfolio/skfolio/tree/52f0340db3f6f25f23d46824c9ddb715caa88213)
  has a combinatorial splitter and portfolio methods. Evaluate API and
  dependency cost for future allocation work. PWB's current HRP scope is
  long-only.
- [ML4T Diagnostic (MIT)](https://github.com/ml4t/diagnostic/tree/27032da72cec2d86db957db5d94eca2d374b961d)
  is the external implementation behind ML4T's production splitter example.
  Consider cross-library comparisons on fixed horizons; document intentional
  differences on variable-length labels.
- [PWB mlfinlab](https://github.com/paperswithbacktest/mlfinlab) remains a
  method inventory with a restrictive license. See [coverage](afml-coverage.md)
  for independent implementations and remaining methods.

These observations follow from source review. No external collection was run
or imported into the plugin and there are no comparative performance results.

## AFML workflow adaptation and additional source observations

- [afml-book-skill](https://github.com/nutdnuy/afml-book-skill/tree/0c8a19fade178a12ef89238719085994f99473d6): inspected main skill, decision sheet, patterns and chapter 9. Use the integrated research contract, phase-specific method selection, information intervals, proper probability scoring and nested calibration as methodological inspiration. No license file located; no upstream text/code bundled. Our independently authored `afml-research-workflow` maps the methods to actual PWB APIs.
- Internal private PWB papers: sampled GUIDELINES, strategy rules, README field rules and internal workflow; use generic factor-fidelity, availability, fill timing and reproducible execution checks, without copying private strategies or documentation.
- Observed GitHub metadata (11 Dec 2026): tradermonty 10,575 stars; agiprolabs 624; ML4T skills 68; Kryhr 2; JayLunia 0; mlfinpy 95; skfolio 2,750; ML4T Diagnostic 60. These are not quality scores. Our attempted pinned Kryhr file lookup failed; no adoption from that source.
- Skfolio's public documentation helped distinguish clustered covariance optimization from exact HERC/NCO variants. The new PWB allocators specify their objectives and limits instead of asserting full cross-library parity.

Source: [López de Prado's published innovations](https://www.quantresearch.org/Innovations.htm). No external scripts were run; comparative benchmarks remain necessary.
