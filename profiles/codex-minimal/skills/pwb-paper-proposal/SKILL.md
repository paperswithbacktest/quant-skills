---
name: pwb-paper-proposal
description: Use when preparing an offline Tradewind daily paper proposal before an Interactive Brokers paper handoff.
---

For Tradewind 0.0.9, the offline command is `python -m tradewind.live.daily --meta FILE --dir STATE --broker sim --propose --as-of YYYY-MM-DD --sim-cash AMOUNT --sim-currency CCY --account-currency CCY --fresh-prices none --borrow-source none`. Use a separate state directory per simulated account. `--account-currency` is an expected currency assertion; choose the simulated balance currency with `--sim-currency`. If stale or failed sleeves must block, set `--stale-symbol-policy block --sleeve-error-policy block`. Preserve the proposal and reconcile before any paper-account send. Check actual managed account identity separately from mode and port. Use the broker's own paper connection only when explicitly configured and authorized.
