# Changelog

## 0.3.3 - 2026-12-19

Maintenance release: the instructions of the four skills are unchanged apart
from the install line of `pwb-backtest`.

### Changed

- Pins and CI move to `paperswithbacktest` 0.2.15 and Tradewind 0.2.1 (the
  22 tests pass, none skipped; the examples test is offline thanks to a fixed
  `cash_rate`, other checks that load data need a data key); `pwb-backtest` install line updated.
- README: compatibility matrix and the state of directory listings.

## 0.3.2

### Changed

- `pwb-stress-test`: a defect is rated high only with a measured number (a
  direct count, or one rerun with and without the fix on a short window);
  otherwise it is reported "to verify". "No material defect found" is an
  explicit verdict, and failed robustness tests are no longer reported as
  code defects. New targeted checks: borrow rate against the difficulty of
  borrowing the short leg, calendar (bars without a session, prices copied
  around holidays, date rules on calendar days) and undeclared settings
  (exclusion lists, over-precise constants, grids that keep the best).
  Same length (600 words).

## 0.3.1

### Changed

- `pwb-backtest` and `pwb-stress-test`: `decision_time` cuts only the
  engine's bars. Daily data a strategy loads itself (`load_dataset`,
  `get_pricing`) keeps the day's close and looks ahead unless lagged a day;
  the harness's `execution` check sees such a loader only inside the
  strategy's class. `pwb-backtest` trimmed to stay within 600 words.

## 0.3.0

Four skills, one per use case, each built on the PWB catalog, point-in-time
data, Tradewind and pwb-toolbox.

### Added

- `pwb-find-ideas`: catalog-first idea search over the PWB MCP and a
  falsifiable hypothesis card.
- `pwb-backtest`: the `paperswithbacktest` 0.2.9 / Tradewind 0.0.9 harness
  contract (point-in-time universe, measured costs, next-open fills,
  explicit borrow and margin account, gross and net from one book).
- `pwb-stress-test`: defect list and tests (subperiods, cost multiples,
  delay, placebo, deflated Sharpe, PBO) ending in a verdict.
- `pwb-improve`: reference-first, paired comparison of variants with a
  trial count and a sealed holdout.
- `examples/` with one tested example per skill; tests that resolve every
  API a skill cites against the pinned packages and the MCP tool list.
- `docs/mcp-server-instructions.md`: proposed getting-started text for the
  MCP server.

### Removed

The 28 skills of 0.2.x. Their numerical methods remain functions of
pwb-toolbox (`pwb.research_*` modules); the four skills point to them where
they are needed. Removed: activity-bars, afml-research-workflow,
alpha-discovery, backtest-audit, common-pitfalls, entropy-features,
event-labeling, feature-dependence, feature-importance,
financial-ml-validation, fractional-differentiation, market-data-selection,
market-microstructure, nested-model-selection, overfitting-detection,
paper-to-strategy, portfolio-construction, probability-bet-sizing,
pwb-getting-started, quant-autoresearch, regime-analysis,
sequential-bootstrap, sequential-ensemble, strategy-falsification,
strategy-improvement, strategy-replication, structural-breaks,
transaction-cost-modeling. Also removed: the AFML coverage map, source audit,
quality review and launch notes that described them.

## 0.2.1 and earlier

See the GitHub releases.
