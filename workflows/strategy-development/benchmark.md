# Coverage and evidence

The expanded pilot compared one GPT-6.2 Sol response per condition on 22
executable tasks with explicit input contracts, using 67 hidden checks. Both
conditions passed all 22 tasks. The four state-routing tasks also tied. An
initial pass exposed ambiguous schemas. The measured round supplied the
field names to both conditions. A representation-only adjudication accepted
rejected orders as either symbols or the matching original order tuples.

| Area | Executable tasks |
| --- | --- |
| Data and signals | Four cases: as-of revisions, universe membership, nominal versus adjusted prices and terminal settlement |
| Portfolio and operations | Three cases: position sizing, outstanding-order netting and a latched halt |
| Execution | Three cases: cash fills, one-book fee attribution and a two-leg roll |
| Evaluation | Three cases: forward folds, trial selection and paper/replica comparison |
| Repository | Two cases: a staged-path allowlist and a run-receipt gate |
| Paper operations | Three cases: account identity, corrected executions and safe restart |
| Workflow routing | Four cases: start, invalidation, delivery and broker conflict |

The tasks use simulated inputs. PWB-specific integration separately justified
the three opt-in technical guides. An independent judge actually executed the
Tradewind replay and CPCV/PBO code in the earlier pilot. Two further tasks
validated simulator proposal arguments through the installed Tradewind
0.0.9 parser. The existing six simulation/fake-account tests passed. No real
broker was contacted.

The workflow was also assessed as novice-facing conversation. A separate
GPT-6.2 Sol session, blind to the condition, awarded 11/16 without guidance
and 12/16 with the initial workflow across four cases. For the revised
workflow, two new cases awarded 7/8 without and 6/8 with it. These small
samples do not establish an improvement in novice answer quality. The
workflow remains an opt-in orchestration layer. The tested MCP prototype
provides a persisted checkpoint, one next action, idempotent evidence
records and downstream invalidation.

Further coverage includes multi-session paper validation in an authorized
environment, intraday data and exchange-specific calendars, and complex
instruments or corporate actions outside the tested cases. Compare additional
models and repeat ambiguous tasks before promoting another technical guide.

## Open investment research missions

Two paired ETF allocation missions used the same technical skills, Codex
model and real local Toolbox and Tradewind adapters. The model proposed
allocations through a constrained rule schema and chose which tools to call.
Tools could inspect the development data, run an execution smoke, compare
three configurations at base and stressed costs, and produce a PBO receipt.
The runner froze the choices before testing a later historical period.

With two tool turns, the workflow arm completed both smoke tests and stopped
before a development comparison in both missions. The technical-only arm
completed both comparisons. In a symmetric extension without access to the
earlier holdout results, both arms completed both comparisons and PBO checks.
The workflow selected better net Sharpe and Calmar in these two cases, with
slightly deeper drawdowns than the technical-only finalists. Both arms cleared
one of two incumbent-relative gates. The workflow allocation that cleared its
gate still trailed an equal-weight comparator on Calmar and drawdown.

The extension reused the same test period and is exploratory. The small
sample does not establish a general performance gain. The experimental guide
now asks the agent to reserve a development comparison before freezing and
to flag research as incomplete if the available evidence ends at the smoke.

## Conditional smoke followed by comparison

Three calibration cases and six validation cases compared three profiles:
tools alone, technical guides, and technical guides plus the business
workflow. On validation, all four development comparisons completed in
each profile using the same conditional batch. Each profile froze three
finalists and declined to promote a duration signal on development evidence.
The portfolios passed the predeclared incumbent-relative gate in 3/3,
3/3 and 2/3 final tests respectively. The workflow's credit signal failed
the Calmar criterion. The two other validation tasks used synthetic audit
receipts: all profiles identified the future membership snapshot and the
missing short borrow debit.

Strict verdict scoring was 3/6, 3/6 and 4/6. The difference came from two
responses citing both valid holdout and development receipts on one case.
All profiles called the future membership problem look-ahead; the strict
key required the survivorship label. This sample supports retaining the
common conditional batch. The business workflow remains optional.
