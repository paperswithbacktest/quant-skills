---
name: market-data-selection
description: Select licensed, point-in-time market datasets and verify PWB dataset semantics before backtesting.
---

# Select data

Identify the required universe, fields, frequency, observation times, publication times, revisions, corporate actions and history. Search PWB dataset metadata when connected; inspect current tool schemas and account rights. If data are unavailable, record the missing dependency; do not invent a substitute.
Use documented pwb.datasets.load_dataset or get_pricing with bounded symbol/date/column selections where supported. Verify coverage, timezones, units, missingness and distribution on representative observations. Never publish restricted data or credentials. Record exact dataset revision and any proxy. Test point-in-time availability before each decision, not just timestamps stored in the table.
