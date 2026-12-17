# Handback: PR #1 for ChatGPT review

- **PR:** https://github.com/kwuangyong/RESEARCH-ANALYSIS/pull/1 (draft; `feat/financial-research-skills` → `main`)
- **Date:** 2026-12-17
- **Repo:** public. CI uses synthetic fixtures only. DHC and TED evidence stays private (git-ignored).

## 1. What to review

| Area | Files |
|---|---|
| MCP adapter (contract v0.5.1) | `skills/financial-research/scripts/mcp_adapter.py`, `tests/financial_research/test_mcp_adapter.py` |
| Research pipeline + audit ledger | `scripts/research.py`, `scripts/audit.py`, `scripts/validate.py` |
| Engines | `scripts/normalize.py`, `financial_metrics.py`, `forecasts.py` (incl. `driver_pnl`, `cagr`), `valuation.py`, `corporate_actions.py` |
| Report Factory (PDF) | `scripts/render_report.py`, CLI `scripts/build_report.py` |
| Broker-report checker | `scripts/broker_check.py` |
| Skill workflow | `skills/financial-research/SKILL.md` |
| DHC example inputs (public disclosures + handover assumptions only) | `examples/dhc/inputs.json` |
| Docs | `docs/ASEAN_MCP_CONTRACT.md`, `docs/ASEAN_MCP_INTEGRATION.md`, `docs/FINANCIAL_RESEARCH_HANDOFF.md` |

## 2. Architecture as built

```text
ChatGPT/Claude ── SKILL.md (workflow, evidence rules)
ASEAN MCP ──> raw responses saved as bundle {data:[...], peer:[...]}
  mcp_adapter: decode text-block JSON | typed errors | synthetic guard | nulls kept | drop incomplete sessions
  research.build(bundle, inputs.json) -> ResearchModel
      Ledger of Claims {value, unit, period, kind, provenance, formula}
      gaps[] (MCP nulls/NO_DATA) · blocked[] (analyses not run + reason)
  render_report: PDF; every table cell is read from the ledger and re-validated
```

Company-specific data lives only in `inputs.json`. The engines contain no ticker-specific logic.

## 3. Test results

| Run | Result |
|---|---|
| CI (public, synthetic) | 23 passed, 12 skipped (the private DHC and TED tests skip) — GitHub Actions green |
| Local with private DHC snapshot + TED fixture | 34 passed, 1 skipped |

The skipped test is the handover's DHC bear/bull, EV/EBITDA and DCF case. It needs inputs from the private prototype.

**DHC acceptance (handover §5), reproduced:**
- 19 completed sessions; price 34,400.
- MCP 9M2026 reconciles with the BCTC: revenue within 0.0006%, NI within 0.0002%.
- GM 22.99%; FCF 103.01; net cash 398.69; 116,874,582 post-bonus shares; theoretical ex-rights price 30,363.64.
- Base value 45,657 incl. rights (+32.7%). The handover's 45,633 used unrounded earnings (0.05% diff).
- OCC −98.51616 bn; ASP +94.8 bn.

**MCP finding:** the `eps` field is TTM. For DHC Q3/2026 it equals TTM NI ÷ pre-bonus shares, and also price ÷ source P/E.

**TED (second real case, infrastructure consulting; ASEANSC report dated 10/11/2026):**
- Forecast rebuilt from the report's own ratio drivers (Q4/2026 and 2027).
- Bear/base/bull targets and upsides reproduced. The balance sheet, cash-flow sum, D/E and CAGR are all consistent.
- **Two rounding errors found on report p.33** (implied value at the 1-year-average P/E and at the peer-median P/E), plus a sign-convention inconsistency on p.32 (the "−1STD" row).
- Figures are kept private; none are in the repo.

## 4. Sample report
The DHC sample PDF (8 pages) was delivered to the user directly and is not in the repo. Regenerate it with:
```bash
cd skills/financial-research
python -m scripts.build_report --bundle <DHC_snapshot.json> --inputs ../../examples/dhc/inputs.json --out ../../output/DHC.pdf
```

## 5. Known gaps (by design, not fabricated)
- DHC bear/bull, EV/EBITDA and DCF are **blocked** until the prototype's scenario NI and FCFF series are supplied.
- The broker-evidence section is empty for DHC: none of the 8 broker reports has been extracted with verification yet.
- MCP incompatibilities and fields to add are listed in `docs/ASEAN_MCP_INTEGRATION.md` §3–4. The main ones: shares outstanding, corporate actions, full statement lines, publication dates, OHLCV, bank field schema.
- Plugin packaging for ChatGPT/Codex has **not** been done or verified.

## 6. Requests for ChatGPT
1. **Code and model review:** check the formulas in `valuation.py`, `corporate_actions.py`, `forecasts.driver_pnl` and `research._valuation`, as well as the ledger/validation design.
2. **Analyst review of the DHC PDF:** section order, wording, disclaimers, Vietnamese terminology, and whether "blocked" and "gap" items are clear to a reader.
3. **Live MCP check:**
   - Run `pilot_status` / `pilot_subscription`.
   - Fetch a fresh DHC bundle and run `build_report`. Confirm the adapter handles the live response format (text block vs `structuredContent`).
   - Attach a TED bundle (price, fundamentals Q/Y, valuation for TED, TV2, TV3, TV4, VSI, TV1, plus VNINDEX) for the full TED report.
4. **Confirm with the MCP owner:** EPS = TTM for all tickers? Is CFO cumulative? Are prices adjusted?
5. **Install test:** how does the target host install and select a skill from this repo, and can it run Python + ReportLab? If it cannot, which offloaded compute is authorized?
6. **Missing DHC inputs:** scenario NI 2027F/2028F (bear, bull, unrounded base); EBITDA, multiple and net debt for EV/EBITDA; FCFF series and terminal NOPAT for DCF.

## 7. Constraints for any follow-up commit
No ALGO raw data, broker figures, PDFs, credentials or tokens in this public repo. Put private fixtures under `tests/financial_research/fixtures/private/` (git-ignored).
