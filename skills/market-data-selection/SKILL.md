---
name: market-data-selection
description: Select licensed, point-in-time market datasets and verify PWB dataset semantics before backtesting.
---

# Establish a point-in-time data contract

Start from the decision clock. Record instrument ID and venue, exchange timezone,
observation interval, publication or vendor availability, revision availability and the
latest acceptable staleness for each field. Define availability at the exact decision
timestamp according to the feed and order cutoff. Use strict inequality when a
same-timestamp ordering cannot be established.

- For revised values, keep all vintages. As of each decision, select the latest eligible
  observation and the most recent version of that observation available then. The effective
  key includes the entity and field. Joining on period end or using the final revised table
  with a fixed delay can still leak later revisions. For example, an April decision can use
  the first March release available in April, while the July restatement belongs only to
  decisions after its release.
- Build the eligible universe from the historical membership and instrument mapping,
  including delistings. Bound carry-forward by the contract and flag missing coverage.
  Distinguish stale from zero and exchange closure from data outage. Verify that split and
  dividend adjustments match the use of each field in signals, fills and NAV.
- Ask the PWB catalog for data under the current account and inspect the documented
  signatures of `pwb.datasets.load_dataset` or `get_pricing`. Pull a bounded sample. Check
  units, coverage by date and asset, repeated timestamps, listing changes and the actual
  vintage and availability fields. Treat absent vintages as missing evidence about
  historical availability. An explicit conservative publication lag can help with timing
  when revisions are independently controlled.
- Create a three-row fixture with an initial release, a later revision and an unrelated
  entity. Verify before-release, first-release and after-revision decisions. Shift the
  cutoff by one tick, check the exact boundary rule, and perturb all future releases.
  Earlier features, membership and orders must stay identical.

Return a field-level data contract, a coverage and missingness table and a small as-of trace
showing observation date, vintage, available timestamp and chosen value. Document the
dataset revision, rights, accepted proxies and any test blocked by unavailable fields.
