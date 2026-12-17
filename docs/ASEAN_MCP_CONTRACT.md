# ASEAN MCP — External contract & integration architecture
As observed: 2026-12-17 14:04 ICT. Scope: external interface, black-box observations; not server source code.

## 1. Runtime status (verified)
- Version and catalog revision: 0.5.1; tool_count: 10; mode: live-enabled.
- Oracle connected and verified; upstream ALGO reachable; evidence: FRESH_QUERY_REPORTED_BY_ALGO.
- Institutional subscription at check time; 7 permitted live tools. Entitlements/quotas are dynamic.
- No report generation, backtest, OHLCV history, or filesystem tools in this catalog.

## 2. Input schemas / limits

Notation: ? = optional; dates are strings (use ISO YYYY-MM-DD); DataMode = LATEST_SNAPSHOT | STRICT_PUBLICATION.
Inputs below are declared by the tool catalog, not guessed from server code.

| Tool | Required inputs | Optional inputs | Semantic contract |
|---|---|---|---|
| get_stock_price | symbol: string | sessions: number | Up to 20 sessions; close in source VND, not full OHLCV or intraday ticks |
| get_fundamentals | symbol: string | frequency: Q/Y; start_date, end_date; data_mode | Up to 730 days; Q/Y; default STRICT_PUBLICATION, requires valid publication date; no automatic fallback. |
| get_valuation_history | symbol: string | start_date, end_date | P/E and P/B; max 90 days; default latest 30 days. |
| get_index_valuation | index: VNINDEX/VN30/HNXINDEX/UPCOMINDEX | start_date, end_date; lookback_years: 0/1/3/5 | Up to 90 days returned; statistics 1/3/5 years if enough data; only VNINDEX/HOSE source confirmed. |
| get_bank_metrics | symbols: string[]; start_date, end_date | data_mode | Quarterly bank metrics; max 10 tickers, 730 days; absent data stays null. |
| get_bank_peer_comparison | symbols: string[]; period_end | data_mode | Compare up to 10 banks in same quarter, raw values and missing ticker information. |
| get_bank_sector_metrics | period_end | data_mode | Aggregate same-period ratios as sum of numerators / sum of denominators; coverage; scope/units not fully verified. |
| pilot_status | none | none | Health, catalog, connection state, live mode. |
| pilot_subscription | none | none | Own plan, expiry, remaining quota, live tool permissions. |
| pilot_sample_quote | symbol: DEMO_A/DEMO_B | none | Synthetic test value; never use as market price. |

## 3. Output schemas: verified observations
The adapter has returned a text block containing JSON-encoded data (rather than a consistently populated structuredContent). Some errors return both text and structured error metadata. Decode flexibly, validate types, preserve original evidence. These are observed outputs, not exhaustive formally declared output schemas.

The four market/fundamental tools are verified using the saved DHC/market actual snapshot of 2026-12-17; pilot tools verified at the current check. Exact bank output fields have not been verified by a fresh authorized bank query in this inspection.

### get_stock_price
Top-level: symbol, source, synthetic, as_of, retrieved_at_utc, rows, unit_note.
Row: trade_date, close_vnd.
No OHLC, volume, corporate-action adjustment flag, intraday timestamp. Exclude incomplete sessions and independently verify corporate actions.

### get_fundamentals
Top-level: symbol, source, synthetic, rows, as_of, retrieved_at_utc, field_mapping, financial_source, cfo_source, data_mode, frequency, publication_verified, pit_eligible, date_basis, period_start_requested, period_end_requested, cfo_status, unit_note, warning.
Row: period_end, publication_date (nullable), eps, roe, bvps, net_income, net_revenue_raw, gross_profit_raw, total_assets_raw, equity_raw, operating_cf_raw (numeric fields may be null).

Observed upstream mapping:
| Output | Upstream identifier, where observed |
|---|---|
| eps | EPS |
| net_income | NET_INC |
| net_revenue_raw | NET_REV |
| total_assets_raw | TOT_ASSETS |
| roe | ROE |
| bvps | BVPS |
| gross_profit_raw | mapping unavailable |
| equity_raw | mapping unavailable |
| operating_cf_raw | COMPANY_CF_INDIRECT.CCFI_20 |

financial_source = FS_REPORT_WIDE. cfo_source = COMPANY_CF_INDIRECT.CCFI_20. These are reported source identifiers, not a verified database DDL or join definition.

For current research, explicitly request LATEST_SNAPSHOT when appropriate; publication_date can be null, publication_verified false, pit_eligible false. Strict publication must not silently fall back. EPS not guaranteed TTM, ROE scale/definition and amount units must be verified, CFO may be YTD or partially available, not automatically converted to quarterly. Never invent unavailable values or mix parent vs consolidated scopes.

### get_valuation_history
Top-level: symbol, source, synthetic, as_of, retrieved_at_utc, rows, unit_note.
Row: trade_date, pe, pb (may be null).
Source multiples, not necessarily standardized EPS definitions.

### get_index_valuation
Top-level: index, source, synthetic, as_of, requested_start, requested_end, retrieved_at_utc, latest, rows, units, missing_latest, historical_statistics, method.
Row/latest: trade_date, pe, pb, eps, roe (nullable).
Observed VNINDEX source: ALGO get_index_data / HOSE. Statistics depend on sufficient history; retain missing_latest and method.

### get_bank_metrics / get_bank_peer_comparison / get_bank_sector_metrics
Only semantic input and output descriptions verified from current catalog. Before coding field-level parsers, obtain authorized example responses and confirm mappings, scopes, unit scales, precise ratio formulas, aggregation coverage and nulls. Never assume NIM/NPL/CASA/CAR fields exist merely because they are expected in banking research.

### pilot_status
Observed: version, catalog_revision, catalog_sha256, tool_count, mode, oracle_connected, status, upstream_reachable, oracle_verified, oracle_evidence, oracle_checked_at_utc, oracle_latency_ms.
Do not treat latency_ms=0 as proof of zero end-to-end latency.

### pilot_subscription
Observed: plan, expires_utc, remaining_minute, remaining_24h, live_tools. Use permissions dynamically, never hardcode quota or credentials.

### pilot_sample_quote
Observed: symbol, sample_value, synthetic=true, unit, warning. DEMO_A returned 100 demo points. Not a financial quote.

### Errors
Observed no-data response includes error=NO_DATA, source and warning; adapter reported INVALID_ARGUMENT for one missing peer. Reauthentication error UNAUTHORIZED is an adapter/connection status. Do not conflate permission, upstream outage, unsupported symbol, no-data or input-validation failures. Preserve original error detail; do not convert to a valid zero row.

## 4. External architecture: facts vs inference

```text
ChatGPT / Skills (workflow, analysis, generation)
  |
  v
ASEAN MCP plugin connection
  |  authentication / entitlement / catalog
  v
ASEAN MCP server (10 exposed functions)
  |  financial / pricing / valuation / banks; pilot functions
  v
ALGO / Oracle upstream (connectivity verified)
  |  FS_REPORT_WIDE, COMPANY_CF_INDIRECT.CCFI_20,
  |  get_index_data/HOSE (observed reported sources)
  v
Normalized JSON response / provenance / missing data
```

Confirmed externally: tool schemas, source labels, success/error payloads, health, entitlement, and reported source identifiers.
Inferred logical separation only: authentication gateway, tool registry, data-adapter/service layers.
Not verified: backend language/framework, directory structure, Oracle schema/SQL joins, deployment topology, auth implementation, caching, rate-limit implementation, background jobs or any hidden Report Factory code. Audit actual repo to establish these.

## 5. Recommended financial-research skill integration
Keep MCP as data layer; skill orchestrates calls and combines user-supplied financial reports and public primary disclosures with deterministic Python financial calculations. Do not require new MCP tools for document formatting if authorized host supports needed scripts. Read source contracts and evidence first.

Minimum flow:
1. pilot_status and/or subscription as necessary.
2. get_stock_price, get_fundamentals Q/Y, get_valuation_history, get_index_valuation; bank tools only when applicable/authorized.
3. Normalize by period, scope, unit, currency, publication date, share count and missingness; reconcile with primary statements.
4. Build metrics, forecasts, valuation, scenario and sensitivities.
5. Render report, audit values to evidence, disclose limits.

Missing data for comprehensive research: full cash-flow/BS/P&L line items, shares/outstanding and actions, industry data/capacity, historical traded volume/OHLCV, robust point-in-time availability, bank field definitions. Existing tools are sufficient for partial equity research with corroborating reports, not a complete automated financial-model feed or reliable quant backtest. Never bypass authentication or send internal raw data into public repositories.

See FINANCIAL_RESEARCH_HANDOFF.md for the DHC regression benchmark and scope.
