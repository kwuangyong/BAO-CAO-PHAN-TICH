# ASEAN MCP ↔ financial-research: integration status

Reference contract: [`ASEAN_MCP_CONTRACT.md`](ASEAN_MCP_CONTRACT.md) (black-box observation, catalog 0.5.1, 2026-12-17 14:04 ICT).
Implementation: `skills/financial-research/scripts/mcp_adapter.py`. No change to the MCP server was required.

## 1. How the adapter maps the contract

| Contract item | Adapter behaviour | Test |
|---|---|---|
| Text block carrying JSON; `structuredContent` sometimes empty | `decode()` accepts dict, JSON string or `{content:[{type:text}]}`. It prefers a non-empty `structuredContent`. | `test_decode_text_block_and_structured` |
| Saved bundles mixing plain JSON, text blocks, `structuredContent` and JSON strings; `isError` with non-JSON text | `load_snapshot_bundle` / `classify_items` decode each item before classifying it. A decode failure becomes a typed error entry (`error`, `error_type`, original detail), never an unrecognised item. | `test_review_round1.py::test_bundle_decodes_every_envelope`, `test_mixed_bundle_and_typed_errors` |
| Text block and `structuredContent` carry different error codes (catalog 0.6.0, live GVT) | Both sources are decoded. Disagreeing codes raise `MCPConflictingError` (`error=CONFLICTING_ERRORS`, `error_codes`, `error_sources`, both payloads). Recorded calls `{tool, arguments, result}` keep tool/symbol/arguments. The PDF body shows a Vietnamese explanation; raw codes go to appendix C. | `test_review_round2.py::test_conflicting_error_codes_are_all_kept`, `test_recorded_call_context_reaches_report` |
| `error=NO_DATA / INVALID_ARGUMENT / UNAUTHORIZED` | Each code raises its own exception (`MCPNoData` etc.) with the original payload kept. An error is never turned into a zero row. | `test_errors_are_typed_not_zero_rows` |
| `synthetic=true`, `pilot_sample_quote` | Rejected as evidence (`SyntheticDataError`). Tests have to pass `allow_synthetic` explicitly, and the report then carries a SYNTHETIC banner. | `test_synthetic_refused`, `test_synthetic_needs_explicit_flag` |
| `get_stock_price` rows include intraday/incomplete sessions | Rows after `reference_session`, and rows with null closes, are excluded and counted. | `test_price_excludes_incomplete_session_and_nulls` |
| `get_fundamentals` nulls, `cfo_status`, `field_mapping: null`, `pit_eligible` | Nulls stay `None`. A null mapping or a non-`AVAILABLE` `cfo_status` is recorded as a gap. `require_pit=True` refuses `pit_eligible=false`. | `test_fundamentals_nulls_preserved_and_pit_guard` |
| `get_valuation_history`, `get_index_valuation` | Uses the latest point on or before the reference session. `missing_latest` and an empty `historical_statistics` are recorded as gaps. | DHC and synthetic report tests |
| `pilot_status.catalog_revision` | `compatible` is true for `0.5.1` and `0.6.0` (live-verified). Any other revision means the schemas must be re-verified first. | `test_status_compat` |
| Bank tools (fields unverified) | `parse_bank_tool` returns only the raw payload and provenance, flagged `verified_fields=False`. There is no field-level parsing. | `test_bank_tools_marked_unverified` |

## 2. Findings from the DHC snapshot (2026-12-17)

- **EPS is TTM.** For Q3/2026, the EPS field `5,637.94` equals (sum of NI Q4/2025–Q3/2026 = 599.03 bn) ÷ 106,249,620 pre-bonus shares, within 0.01%. It also matches price ÷ source P/E (34,400 / 6.102 = 5,637.5). This answers handover open question 1 for this data point; it should still be confirmed with the MCP owner for other tickers.
- **Quarterly sums reconcile with the audited statements.** MCP 9M2026 revenue and net income differ from the company's Q3 BCTC by only 0.0006% and 0.0002%.
- **CFO**: the quarterly series is `PARTIAL` (only Q2/2026 present: 150.2 bn). The annual series is `AVAILABLE`. The report takes 9M CFO from the BCTC, not from MCP.
- **Peer GVT** returned `NO_DATA`. It is reported as a gap and not filled.

## 3. Where the current MCP is not compatible with full research

| # | Issue | Impact | Current workaround |
|---|---|---|---|
| 1 | No share count / outstanding shares field | Per-share valuation cannot run from MCP alone | Analyst supplies `shares` with its source (e.g. VSDC) |
| 2 | No corporate-action feed; no price-adjustment flag | Bonus or dividend events cannot be applied automatically, and prices may be unadjusted | Analyst supplies `corporate_actions`; prices are treated as unadjusted |
| 3 | `gross_profit_raw` and `equity_raw` have no upstream mapping | No gross margin or BS equity from MCP | Taken from the BCTC via `company_disclosures` |
| 4 | Quarterly CFO is partial; no capex, cash, debt or short-term investment fields | No FCF or net cash from MCP | Taken from the BCTC |
| 5 | `publication_date` is null and `pit_eligible=false` in snapshot mode | No point-in-time history; no automatic look-ahead check on MCP rows | The look-ahead check applies to analyst disclosures; MCP rows are disclosed as LATEST_SNAPSHOT |
| 6 | No OHLC or volume; at most 20 sessions; 90-day multiples | No liquidity analysis, no long price charts | Report shows the 19–20 session window |
| 7 | `get_index_valuation` `historical_statistics` was empty, and `eps`/`roe` were null | No multi-year market P/E band | Reported as a gap |
| 8 | Bank output fields unverified | Bank valuation path is not wired to MCP | `justified_pb` engine exists; it needs a verified bank payload |
| 9 | No segment, capacity or industry data | Business and industry section depends on analyst input | Shown as analyst input, not MCP data |
| 10 | Response is a text block rather than a typed `structuredContent` | Clients must decode and validate JSON themselves | `decode()` handles both |

## 4. Data fields to add to MCP (priority order)

1. `shares_outstanding` (with date) and a `corporate_actions` endpoint: ex date, record date, payment date, bonus ratio, cash per share.
2. Full statement lines for P&L, balance sheet and cash flow: gross profit, EBIT, D&A/EBITDA, interest, equity, cash, ST investments, ST/LT debt, minorities, CFO per period, capex.
3. A definitions block: EPS basis (TTM, basic or diluted), ROE denominator, unit scale, consolidated vs parent scope.
4. Publication dates populated, so that `STRICT_PUBLICATION` / PIT works.
5. OHLCV with an adjustment flag, and a longer history window.
6. Populated `historical_statistics` for indices, and confirmation of VN30, HNX and UPCOM.
7. Verified bank field schema: NIM, NPL, LLR, CASA, CAR — each with its definition.
8. Typed `structuredContent` mirroring the text JSON.
