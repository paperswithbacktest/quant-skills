---
name: transaction-cost-modeling
description: Model realistic commissions, spread, slippage, financing and borrowing in Tradewind research.
---

# Trading costs

Check the installed engine documentation and existing strategy assumptions. Identify commission, bid-ask spread, execution lag, slippage, turnover, financing, borrow availability/rates and market impact where material. Distinguish bps per side from round trip and annual from per-period rates.
Use actual orders/fills and position state, not a single annual haircut on returns. Test small synthetic cases and reconcile gross/net NAV and turnover. Stress fees and delayed fills; report scenarios and unsupported cost components rather than implying all costs are modeled.
