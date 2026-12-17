# ASEAN MCP — Integration Contract for the Skills Repository

Status: **DRAFT, built from observation only.** Date: 2026-12-17.

## 0. Sources consulted and what was missing

| Source | Result |
|---|---|
| ASEAN MCP server source / architecture docs | **Not found.** None of the GitHub repos this session can reach contains the MCP server, its tool definitions or its manifest. |
| `kappyphm/quantik-server`, `kappyphm/quantik-super-system` (public) | No MCP tool implementation. One ops note (`deploy/production/PROVIDER-2026-10-18.md`) says that "MAS/ASEAN probes have mixed freshness/OHLC results; not yet integrated or certified". That project is QuanTik, which the handover keeps separate, so nothing from it is adopted here. |
| `docs/handover/FINANCIAL_RESEARCH_HANDOFF.md` §1 | The only contract evidence available: ChatGPT's runtime observation (catalog 0.5.1, 2026-12-17 11:07 ICT). |

**Action needed:** share the MCP repo, or export its `tools/list` JSON. Every schema below must then be checked against the real definitions. No credentials, endpoints, tenant IDs or tokens are recorded in this document.

## 1. Tool catalog (observed, catalog revision 0.5.1)

| Tool | Inputs (observed) | Limits | Skill use |
|---|---|---|---|
| `pilot_status` | — | — | Health and catalog revision. Call first and record the revision in the report metadata. |
| `pilot_subscription` | — | — | Entitlement and quota. Dynamic, so never hardcode it. Read it before running large batches. |
| `get_stock_price` | `symbol`, `sessions` | sessions ≤ 20 | Reference close. Drop any intraday row for the current session. |
| `get_fundamentals` | `symbol`, `frequency` Q/Y, `start_date`, `end_date`, `data_mode` | window ≤ 730 days | P&L/BS/CF fields. EPS definition (TTM or not) is unconfirmed. |
| `get_valuation_history` | `symbol`, `start`, `end` | ≤ 90 days | Source P/E and P/B for cross-checks only. |
| `get_index_valuation` | `index`, `start`, `end`, `lookback_years` ∈ {0,1,3,5} | VNINDEX verified only | Market multiple context. |
| `get_bank_metrics` | `symbols` (≤10), `start`, `end`, `data_mode` | 730 days | Bank P/B–ROE path. |
| `get_bank_peer_comparison` | `symbols` (≤10), `period_end`, `data_mode` | — | Same-quarter peer table. |
| `get_bank_sector_metrics` | `period_end`, `data_mode` | — | Sector aggregate and coverage. |
| `pilot_sample_quote` | `DEMO_A` \| `DEMO_B` | — | **Synthetic. Never market evidence.** The normalizer rejects `SYNTHETIC` data for actual results. |

Not present in the catalog: Report Factory, Quant Backtest. The skill must not assume either exists.

## 2. Data conventions the skills must follow

- **`data_mode`**: `STRICT_PUBLICATION` is the default. `LATEST_SNAPSHOT` is allowed for current research only, and the report must disclose it. Never substitute it silently where point-in-time data is required. Implemented in `scripts/normalize.py` (`DATA_MODES`, look-ahead check on `published_on`).
- **Units**: store all values in VND (scale 1) internally. Record the source unit (`vnd`/`mn_vnd`/`bn_vnd`) when ingesting.
- **Periods**: tag every value `quarter | ytd | annual | point`. Do not mix types in one ratio. CFO may be cumulative (YTD).
- **Scope**: consolidated vs separate. Request the scope explicitly; a mismatch is an error, not a fallback.
- **Nulls**: a missing field stays `None` and is logged as a gap. Never zero-fill it (examples: gross profit, equity, peer data such as GVT).
- **Provenance**: record the tool name, retrieved_at (ICT), catalog revision, data_mode and the request window for every observation.
- **Price**: use completed sessions only. Record the reference session date.
- **Corporate actions**: distinguish ex, record, payment and completion dates. MCP prices are not confirmed adjusted, so treat them as unadjusted until verified.

## 3. Failure modes the skill must surface

| Condition | Behaviour |
|---|---|
| 401/403 or unentitled | Stop with a blocker message. Do not fall back to sample tools. |
| Offline | Use user-approved offline data only, labelled `OFFLINE_FIXTURE`. |
| Empty result (e.g. GVT) | Record a gap and omit the peer. Never fill it in. |
| Window over the limit | Split the request into chunks within the documented limits. |
| Catalog revision ≠ 0.5.1 | Re-verify the schemas before proceeding. |

## 4. Open questions for the MCP owner

1. Is EPS in `get_fundamentals` TTM, quarterly or YTD? Basic or diluted?
2. Is CFO per-period or cumulative? Which field names are returned?
3. Are prices adjusted for corporate actions?
4. Which indices besides VNINDEX are supported?
5. Is there an authorized compute tool for hosts that cannot run Python?
