---
name: financial-research
description: Financial statement analysis and equity-research reports (Vietnamese or English) using MCP market data, supplied broker PDFs and deterministic Python engines. Triggers include "Làm báo cáo phân tích chuyên sâu cổ phiếu X", "Phân tích BCTC quý mới nhất", "Định giá doanh nghiệp", "Cập nhật báo cáo tài chính".
---
# Financial research

Follow `docs/ASEAN_MCP_INTEGRATION.md` for the data contract and the handover §4 for the workflow.

1. Record the ticker, exchange, research date, reference completed session, currency, horizon and format.
2. Call `pilot_status` and `pilot_subscription`, then fetch the data. Ingest every value through `scripts/normalize.py` (units, period type, scope, data_mode, look-ahead check).
3. Compute metrics with `scripts/financial_metrics.py`. Missing or meaningless values stay `None`.
4. Write scenario assumptions explicitly (`scripts/forecasts.py`). Keep actuals, broker estimates and independent assumptions apart.
5. Value the company with `scripts/valuation.py`: P/E, EV/EBITDA and DCF for corporates; justified P/B for banks. Apply corporate actions with `scripts/corporate_actions.py`.
6. Put every number in the report into an `audit.Ledger` Claim. Generate prose from the ledger, never the other way round.
7. Run `scripts/validate.py` before rendering. Render, inspect each page, and list any remaining data gaps.

Never: invent fields, use `pilot_sample_quote` as evidence, average broker targets across different bases or dates, or present scenarios as probabilities or guarantees.
