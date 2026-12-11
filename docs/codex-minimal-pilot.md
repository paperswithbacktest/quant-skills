# Codex minimal profile pilot

Use PWB instructions for concrete integration contracts. The experimental
profile started with two skills and 399 words. The follow-up validated a third
small skill for simulator proposals. Install the relevant skill alone for each task.
The release bundle still builds from the canonical `skills/` directory.

## Measured cases

GPT-6.2 Sol with Codex CLI 0.172.0, Toolbox 0.2.9, Tradewind 0.0.9 and one
fixed year of PWB ETF bars. The historical prices were pinned to dataset
revision `bd76588ba204a03b306a86258f1e12b9a99d5522`. Membership events and
challenge spreads are fixtures. The model returned code and a test. A
separate sandboxed runner executed them using the installed package and
scored five predeclared gates per task.

| Task | Baseline | Guidance | With guidance |
| --- | ---: | --- | ---: |
| Dated membership, revisions and nominal-price screen | 5/5 | Initial combined profile | 5/5 |
| Cash/ETF rotation, next-open execution and same-book NAV | 0/5 | Final `pwb-tradewind-replay` | 5/5 |
| CPCV/PBO on lagged contrarian candidate returns | 0/5 | Final `pwb-research-receipts` | 5/5 |

The sustained ETF rotation was also a diagnostic for the replay skill. The
existing instructions, bare API keywords and first focused skill each
returned an unusable receipt. The final skill added the
`BaseStrategy.next()` accounting hook and passed the earlier case and the
new cash/ETF case. Each passing cash/ETF variant matched 252 valuation
marks on both spread grids, with no margin refusal or duplicate target.

For CPCV/PBO, the existing targeted guides scored 5/5 against a 0/5
baseline on two tasks. The first short API note still allowed integer
timestamps. The final note covers actual datetimes and the collection
returned by `result.splits`; it passed the earlier task and the new
contrarian case.

## Follow-up on the simulator CLI

Two additional tasks construct a local `tradewind.live.daily` proposal: one
asserts simulator and account currencies, the other also blocks on stale prices
or a failed sleeve. The real Tradewind 0.0.9 argument parser rejected both
baseline programs. With [pwb-paper-proposal](../profiles/codex-minimal/skills/pwb-paper-proposal/SKILL.md),
both passed two configurations each. Arguments were validated offline. These
trials did not connect to a broker or execute an order.

## Scope

All guides in this pilot were supplied explicitly. The baseline received
the same task, public API context and output format. Code was generated
without a local shell and was then executed by the external judge. The
scores measure this handoff and count a broken entry point as zero.
There was one run per paired condition, on one model. Automatic skill
selection, connected data fetching and other academic methods remain
outside the measured scope. Evaluator references and price extracts remain
in the private workspace.
