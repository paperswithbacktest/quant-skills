---
name: common-pitfalls
description: Find common data, execution and research errors before trusting a PWB strategy or replication.
---

# Common pitfalls

Use backtest-audit for the full review. These are generic checks; confirm actual dataset schema and current engine behavior rather than assuming any PWB-specific defect.

- Fundamentals: filing date rather than fiscal period end; verify revisions and point-in-time availability.
- Units: distinguish enterprise values from per-share values; align currency and scaling before sorting.
- Prices: confirm splits, dividends and total-return conventions; test orders and corporate actions on synthetic fixtures.
- Universe: validate symbol mappings, historical eligibility and delistings; test missing symbols rather than silently shrinking the universe.
- Timing: trace signal, order and fill timestamps; test after-close signals and rebalance lag.
- Research: distinguish the source paper's rules from adaptations; reproduce published figures on like-for-like windows; report actual results, not plausible estimates.
- Selection: retain all variants and failed trials; chronological holdout must not become tuning data.

When evidence reveals a defect, fix the measurement before optimizing the strategy. Keep reproducible failure cases and verify regressions.
