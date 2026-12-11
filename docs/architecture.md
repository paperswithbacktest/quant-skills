# Architecture

- `skills/` holds the four skills, the only canonical content. The JSON
  bundle (`scripts/build_bundle.py`), the plugin ZIP
  (`scripts/build_plugin.py`) and the MCP's `list_skills` / `get_skill` serve
  the same files from one release tag.
- Numerical methods live in pwb-toolbox (`pwb.research_*`, `pwb.backtesting`);
  execution lives in Tradewind; the catalog, datasets and MCP live on the
  website. A skill says when to call them, it does not reimplement them.
- `examples/` holds one short example per skill. Tests run them offline on
  synthetic data through the installed packages and resolve every API name a
  skill cites (`tests/test_api_references.py`).
- Premium strategy code, catalog figures and private research stay out of
  this repository.
