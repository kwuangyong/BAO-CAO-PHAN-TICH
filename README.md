# Financial Research Skills Repository

Phase 1 covers fundamental research, financial-statement analysis, forecasting, valuation, scenario and sensitivity analysis, and PDF report generation, all on top of **ASEAN MCP v0.5.1**. This project is independent of QuanTik.

```text
ChatGPT / Claude ──> skills/financial-research/SKILL.md   (workflow, evidence rules)
                        │
ASEAN MCP (data, auth) ─┤  raw responses saved as an evidence bundle
                        v
scripts/mcp_adapter.py   decode + validate the 10-tool contract, typed errors, no null-filling
scripts/research.py      orchestration -> audited ResearchModel (Ledger of Claims)
  ├ normalize / financial_metrics / forecasts / valuation / corporate_actions  (Decimal engines)
  └ validate.py          ledger completeness, table == ledger
scripts/render_report.py Report Factory (ReportLab PDF, Vietnamese fonts configurable)
```

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests
```

```bash
cd skills/financial-research
python -m scripts.build_report --bundle <evidence.json> --inputs ../../examples/dhc/inputs.json --out ../../output/report.pdf
```

## Data policy (the repository is public)

- **Never commit** ALGO/MCP raw responses, report PDFs, broker reports, credentials or tokens. `.gitignore` excludes `tests/financial_research/fixtures/private/`, `output/` and `*.pdf`.
- CI runs on `fixtures/synthetic_*.json`, which are labelled SYNTHETIC.
- The DHC regression (`test_dhc_regression.py`) runs only when the private snapshot is placed locally.
- `examples/dhc/inputs.json` contains only public company disclosures (BCTC, VSDC) and the handover's independent benchmark assumptions.

Docs: `docs/FINANCIAL_RESEARCH_HANDOFF.md`, `docs/ASEAN_MCP_CONTRACT.md`, `docs/ASEAN_MCP_INTEGRATION.md`.
