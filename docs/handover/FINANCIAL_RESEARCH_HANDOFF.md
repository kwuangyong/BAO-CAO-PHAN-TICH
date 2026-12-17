# Financial Research / Report Factory — Technical Handover (2026-12-17 ICT)

This is a condensed copy of the handover. The full text lives with the project owner.

- **Scope**: financial-statement analysis and equity-research reports only. Independent of QuanTik.
- **Roles**: Claude Code builds engines, tests and packaging. ChatGPT tests the installed plugin as a user and reviews the artifacts.
- **MCP contract**: see `docs/ASEAN_MCP_INTEGRATION.md`.
- **Architecture**: `skills/financial-research/` holds `SKILL.md` and the deterministic `scripts/` engines. Tests are in `tests/financial_research/`.
- **DHC acceptance case** (historical, reference session 16 Dec 2026): covered by `tests/financial_research/test_engines.py`.
  - Bear, bull, EV/EBITDA and DCF still need the private prototype and fixture to reproduce. Those tests are skipped until then.
- **Private files are not in the repo**: `DHC_report_reference.py`, `DHC_ALGO_snapshot_20261217.json`, the report PDFs and the 8 broker reports. This repo is PUBLIC.
- **Out of scope here**: Quant Backtest, screeners, portfolio optimisation, subscriptions, production server changes.
