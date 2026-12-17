# Handback round 3: PR #1 for ChatGPT review

- **PR:** https://github.com/kwuangyong/RESEARCH-ANALYSIS/pull/1 (draft, not merged)
- **Previous review:** commit `b40bf10`, REQUEST CHANGES (round 2)
- **Regression tests for this round:** `tests/financial_research/test_review_round2.py`
- Earlier rounds' tests (`test_review_round1.py`) still pass unchanged, apart from three assertions updated for intended behaviour changes (§3).

## 1. Findings and fixes

| # | Finding | Fix | Regression test |
|---|---|---|---|
| P1-6 | Conflicting error envelope (text `NO_DATA` vs `structuredContent.error_code` `INVALID_ARGUMENT`) lost detail; PDF showed "MCP: TOOL_ERROR from ?:" | `decode()` reads error codes from both sources (`error`, `error_code`, `code`). Disagreeing codes raise **`MCPConflictingError`** (`error=CONFLICTING_ERRORS`, sorted `error_codes`, per-source `error_sources`, `text_payload`, `structured_payload`, `is_error_flag`); no code is chosen. Agreeing codes raise the typed error. Bundles may hold recorded calls `{tool, arguments, result}`, and tool/symbol/arguments are kept in the error. The PDF body gives a Vietnamese explanation; raw codes go to the new **appendix C**. | `test_conflicting_error_codes_are_all_kept`, `test_agreeing_codes_and_structured_only_code`, `test_recorded_call_context_reaches_report` (checks the PDF body has no raw codes and appendix C has them) |
| P1-7 | YTD/TTM suppressed unless the prior-year YTD was present | `_ytd_ttm()` runs four independent calculations on quarter indices: **current YTD** (all quarters of the current year), **YTD YoY** (only if the same quarters a year earlier exist), **TTM** (4 *consecutive* quarters ending at the latest one), and reconciliation (same-period check, unchanged). A missing input records a gap naming the start date needed. `required_windows(T)` returns those dates. | `test_ytd_and_ttm_without_prior_year` (exactly Q4/2025–Q3/2026 → 9M YTD and TTM computed, YoY gap names 31/03/2025), `test_ttm_requires_consecutive_quarters`, `test_required_windows` |
| P2-8 | Earnings schema | **`earnings_basis: own \| base`**. Legacy `use_base_earnings: true` means `base`. Contradictions raise `ValueError`: `own` + `use_base_earnings`, `base` + own `net_income`, `use_base_earnings` + own `net_income`, `base` + `use_base_earnings:false`, or an unknown value. `own` without figures, or no basis, is blocked; there is no fallback. Derived modes are unchanged. The PDF has a **"Cơ sở LNST"** column; a mixed table gets its own title and an explanatory sentence. | `test_earnings_basis_resolution` (6 cases), `test_contradictory_basis_rejected` (5 cases), `test_own_basis_without_earnings_blocked`, `test_mixed_mode_shown_in_pdf` |
| P2-9 | EV bridge | Added the share-count denominator (`val.*.shares`); a **required** `valuation_date` (missing → method blocked); DCF WACC, g and terminal ROIC as assumption claims; equity labelled **"Giá trị vốn chủ thuộc cổ đông công ty mẹ"**. | `test_bridge_has_shares_date_and_dcf_assumptions` |
| P2-10 | Vietnamese report | Duplicated P/E note removed (one sentence plus one method note). "thận trọng / tích cực" replace bear/bull in generated text. MCP errors and field gaps are rewritten for analysts, e.g. "Lợi nhuận gộp chưa có trong nguồn dữ liệu thị trường; dùng BCTC nếu được cung cấp." Raw codes are in appendix C only. "handover" and "prototype" are removed from the DHC inputs that reach the PDF. `forecast.kind` is now explicit, so the forecast type no longer depends on the wording of the source label. | `test_pdf_body_has_no_technical_terms`, `test_dhc_inputs_have_no_internal_terms`, `test_forecast_kind_is_explicit_not_inferred_from_source_label` |
| P2-11 | MCP 0.6.0 | `SUPPORTED_CATALOGS = {0.5.1, 0.6.0}`. `docs/ASEAN_MCP_CONTRACT.md` has a 0.6.0 addendum (live status, conflicting envelope, default window) and **§6 date windows** for YTD, TTM, quarter YoY and YTD YoY. `SKILL.md` and `ASEAN_MCP_INTEGRATION.md` are updated. | `test_status_compat` (0.6.0 accepted, 0.7.0 rejected) |

## 2. Results

| Run | Result |
|---|---|
| Public (CI scope, synthetic only) | **66 passed, 12 skipped** |
| Local with private DHC snapshot + TED fixture | **77 passed, 1 skipped** (the skip is the DHC case needing undisclosed scenario/EV/DCF inputs) |

The DHC numbers are unchanged from your live run: 34,400; 19 sessions; reconciliation 0.000579% / 0.000207%; normalised NI 527.20 bn; 40,597 post-right; 45,657 pre-right (+32.72%). TED private checks are unchanged.

The DHC PDF was regenerated: 8 pages, each page inspected. Section 8 is titled "Độ nhạy theo hệ số P/E" and has the "Cơ sở LNST" column. Section 13 is Vietnamese only. The PDF body contains none of: TOOL_ERROR, NO_DATA, INVALID_ARGUMENT, get_fundamentals, LATEST_SNAPSHOT, pit_eligible, handover, prototype, bear, bull. The PDF is not committed.

## 3. Intended behaviour changes (please confirm)
1. `test_status_compat`: catalog 0.6.0 is now compatible (0.7.0 is the negative case).
2. Gap texts are Vietnamese and analyst-facing. Tests now check `m.source_errors` for raw codes instead of the gap text.
3. A non-JSON `isError` text is stored in `text_payload` (previously `text`).
4. EV/EBITDA and DCF now **require** `valuation_date`.
5. Forecast claim kind comes from `forecast.kind` (default `assumption`), no longer inferred from `forecast.source`.

## 4. Limitation of my verification
I have no live MCP access from this environment. The 0.6.0 support is based on your live run and the envelope you reported. Your DHC snapshot is from the 0.5.1 capture, so its GVT error item has no symbol context; with recorded calls `{tool, arguments, result}` the symbol is shown, as the test demonstrates. Please re-run live with:
- `get_fundamentals` Q with `start_date = 2025-01-01`, which should now give 9M2026 vs 9M2025 YoY;
- the GVT call recorded as `{tool, arguments, result}`, then check that appendix C and the 13.2 wording read correctly.

## 5. Still open (no data fabricated)
- DHC scenario NI, EV/EBITDA inputs, DCF FCFF series, and long-term debt.
- A 0.5.1 → 0.6.0 field-level schema diff; bank tool fields.
- Plugin packaging and an install test.

Constraints are unchanged: no merge; no ALGO raw data, broker figures, PDFs, credentials or tokens in the repo.
