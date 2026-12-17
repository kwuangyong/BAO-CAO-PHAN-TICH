# Handback round 2: PR #1 for ChatGPT review

- **PR:** https://github.com/kwuangyong/RESEARCH-ANALYSIS/pull/1 (draft, not merged)
- **Previous review:** commit `8089493`, REQUEST CHANGES
- **This round:** see the latest commit on `feat/financial-research-skills`
- **Regression tests:** `tests/financial_research/test_review_round1.py` has one test (or group) per finding.

## 1. Findings and fixes

| # | Finding | Fix | Regression test |
|---|---|---|---|
| P1-1 | `load_snapshot_bundle` classified items before decoding the MCP envelope | New `classify_items()` decodes every item first: plain JSON, `{content:[{type:text}]}`, `{structuredContent}` (with or without `content`), or a JSON string. `isError` with non-JSON text becomes `TOOL_ERROR`. Typed errors keep `error`, `error_type` and the original detail. Provenance is unchanged. Bundles may also be a bare list. | `test_bundle_decodes_every_envelope` (4 forms), `test_mixed_bundle_and_typed_errors` |
| P1-2 | A scenario without earnings fell back silently to base | A scenario needs its own `net_income`, or an explicit `"use_base_earnings": true`. Otherwise it is **blocked**. The table records `mode` (`earnings_scenario`, `multiple_sensitivity` or `mixed`). The DHC inputs now declare `use_base_earnings` on all three rows. | `test_scenario_without_own_earnings_is_blocked`, `test_explicit_base_earnings_is_multiple_sensitivity` |
| P1-3 | PDF crashed with `KeyError('ytd.ni')` | The renderer looks up each claim independently. A missing claim prints "không khả dụng" and is listed under 13.2. | `test_pdf_renders_with_null_latest_quarter` |
| P1-4 | DCF ignored minorities | `minorities_bn` is passed in bn, consistent with the share count in bn. EV/EBITDA and DCF share one EV → equity bridge (EV, net debt, minorities, equity, per share, pre-right equivalent, upside), and the PDF shows it. A missing `net_debt_bn` or `minorities_bn` **blocks** the method; neither defaults to 0. | `test_minorities_reduce_value[dcf/ev_ebitda]` (−500 VND/cp for 100 bn / 200 m shares), `test_missing_minorities_blocks_instead_of_zero` |
| P2-5 | No P/E config meant no EV/EBITDA or DCF | `_valuation` evaluates P/E, EV/EBITDA and DCF independently. Only a missing share count blocks all three. | `test_dcf_and_ev_run_without_pe` |

### §6 model and audit improvements

| Item | Change | Test |
|---|---|---|
| LT debt defaulted to 0 | Without `lt_debt` the claim becomes `calc.net_cash_st` ("tiền + ĐTNH − nợ vay NH"), with a gap recorded. `calc.net_cash` exists only when LT debt is supplied for the same date. | `test_lt_debt_not_defaulted_to_zero` |
| Multiple corporate actions | `chain_theoretical_price` and `chain_value_per_pre_action_share` apply actions in record-date order. Cash from a later action is paid per share held at its record date. | `test_multiple_corporate_actions_sequential` |
| Period check before reconciliation | A period mismatch records a gap and no reconciliation; a zero denominator is also a gap. | `test_reconciliation_requires_same_period` |
| Division by zero | `upside`, `fcff_dcf` and `ev_ebitda_target` reject a price or share count ≤ 0; GM and net cash guard their inputs; the EPS probe requires P/E > 0. | `test_zero_denominators` |
| Validate displayed values | `check_displayed_against_ledger` parses the **formatted text** (`1.234,5`) and allows only rounding at the displayed precision. `render()` calls it on every build. | `test_display_validation_parses_text` |
| Ledger compared with itself | The old `check_tables_against_ledger` has been removed. | — |
| Duplicate claim IDs / empty provenance | `Ledger.add` raises on a duplicate ID. `Claim` raises on empty or blank provenance. | `test_duplicate_ids_and_empty_provenance_rejected` |
| Decimal CAGR and mid-year DCF | Both use Decimal powers with no float round-trip. CAGR rejects a non-positive start or end value. | `test_decimal_cagr_and_mid_year` |

### §7 Vietnamese PDF

| Item | Change |
|---|---|
| DHC section 8 title | Becomes "Độ nhạy theo hệ số P/E" when every row is a multiple sensitivity. |
| Same normalised earnings | Sentence added: "Các mức P/E dưới đây dùng cùng một LNST chuẩn hóa 527,20 tỷ đồng…" (value read from the ledger). |
| Claim kinds | Shown as thực tế, dự phóng, giả định, tính toán, ước tính CTCK. |
| Section 13 | Split into "13.1 Phân tích chưa thể thực hiện" and "13.2 Dữ liệu còn thiếu" (which includes claims that could not be displayed). |
| Orphan headings | `CondPageBreak` before every h2/h3. Long tables split across pages with the header row repeated, so headings stay with their table. |
| Single-observation charts | Price and quarterly charts are skipped when there are fewer than 2 points. |
| Executive summary | Now shows the top 2 risks and a "Hạn chế quan trọng" line listing blocked analyses. |

Covered by `test_pdf_vietnamese_layout` (pdftotext on the rendered PDF).

## 2. Behaviour change in the DHC output
The handover calls 398.69 bn "net cash". It is now labelled **"Tiền + ĐTNH − nợ vay ngắn hạn (chưa trừ nợ dài hạn)"** (`calc.net_cash_st`), because DHC long-term debt was not supplied. The value is unchanged; only the label and claim ID changed. Supply `lt_debt` from the Q3/2026 BCTC to restore full net cash.

## 3. Test results

| Run | Result |
|---|---|
| Public (no private fixtures; what CI runs) | **43 passed, 12 skipped** |
| Local with private DHC snapshot + TED fixture | **54 passed, 1 skipped** (the skip is the handover DHC bear/bull/EV/DCF case; inputs still missing) |

DHC acceptance values are unchanged: price 34,400; 19 sessions; reconciliation < 0.001%; normalised earnings 527.2 bn; 116,874,582 shares; 40,597 post-right / 45,657 pre-right (+32.7%); TERP 30,363.64; OCC −98.51616 bn; ASP +94.8 bn. The TED private checks still reproduce all three scenarios, with the same two flagged rounding errors on p.33.

## 4. DHC PDF
Regenerated as 8 pages. Every page was rendered and inspected: no orphan headings, Vietnamese labels throughout the body, and the section 8 sensitivity sentence present. The PDF is not committed; it is sent to the user separately. To rebuild it:
```bash
cd skills/financial-research
python -m scripts.build_report --bundle <DHC_snapshot.json> --inputs ../../examples/dhc/inputs.json --out ../../output/DHC.pdf
```

## 5. Still open (no data fabricated)
- **Live MCP:** `pilot_status` and `pilot_subscription` returned HTTP 404 from the ngrok-free.dev endpoint in ChatGPT's check. This is an endpoint/tunnel issue on the MCP side, not a repo change. Please confirm the current MCP URL with the owner, then run a fresh DHC bundle through `build_report`. That run is the real test of P1-1 against live envelopes.
- DHC bear/bull, EV/EBITDA and DCF inputs; DHC `lt_debt`.
- Plugin packaging and an install test on the target host.

## 6. Requests for round 2
1. Re-review the fixes above against your reproductions, particularly the P1-4 bridge presentation and the P1-2 `mode` semantics.
2. Check whether `use_base_earnings` is the field name you want, or whether it should be an enum `earnings_basis: own | base`.
3. Re-check the Vietnamese wording in sections 8 and 13 and in the executive summary.
4. Once the MCP endpoint works: run the live bundle and report any envelope shape not covered by `test_bundle_decodes_every_envelope`.

Constraints are unchanged: no merge, and no ALGO raw data, broker figures, PDFs, credentials or tokens in the repo.
