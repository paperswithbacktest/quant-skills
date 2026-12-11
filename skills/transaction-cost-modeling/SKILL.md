---
name: transaction-cost-modeling
description: Model realistic commissions, spread, slippage, financing and borrowing in Tradewind research.
---

# Model and reconcile trading costs

1. Write down when a signal, order and fill become known. Choose an execution benchmark such
   as the arrival midpoint, the next open or the submission-time quote. Record currency,
   contract multiplier and whether each fee is per fill, per order, per side, tiered or
   annualized.
2. With observed fills, use their actual prices for the cash and position ledger. Attribute
   signed execution shortfall against the benchmark using `side × quantity × multiplier ×
   (fill - benchmark)` for side +1 on a buy and −1 on a sell. The difference already
   includes the realized spread and impact relative to that benchmark. Add explicit fees
   once. For simulated fills from a midpoint, apply half the full spread on each crossing as
   well as any independently calibrated impact or delay. Check which of these the engine
   already models.
3. Reconcile every fill in local currency before conversion. Cash change is `-side ×
   quantity × multiplier × fill - explicit_fee`; fees on ad valorem schedules use absolute
   executed notional. Aggregate partial fills by order when testing a per-order minimum.
   Attribute borrow and financing to held balances and dates, including weekends when the
   contract accrues calendar days. Include cash, open positions, and accrued charges in the
   NAV bridge.
4. Calculate turnover with one declared convention. Gross traded notional counts buys and
   sells. Half-turnover divides that quantity by two; fee rates applied directly to
   half-turnover need conversion. Determine portfolio-level impact from executable
   participation and liquidity, with a sensitivity range when the schedule is uncalibrated.
5. In Tradewind, replay one round trip with unchanged midpoint and no price drift. A
   crossing at each end should lose the two half-spreads plus both explicit commissions.
   Then test a partial fill, delayed fill and short position to expose order minimums, unit
   errors and borrow signs. Reconcile cash and NAV to the smallest applicable unit before
   using the cost model for a verdict.

Return the cost schedule, a fill ledger and NAV bridge, gross and net results on identical
executable orders where possible, and a stress table for fees/spread, delays and
participation. If costs alter sizing or execution feasibility, also rerun the engine with
its normal sizing and report the changed trades separately.
