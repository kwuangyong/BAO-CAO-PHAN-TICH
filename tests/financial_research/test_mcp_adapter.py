import json
from datetime import date
import pytest
from scripts import mcp_adapter as A

PRICE = {"symbol": "ABC", "source": "ALGO", "synthetic": False, "as_of": "2026-12-17", "retrieved_at_utc": "t",
         "rows": [{"trade_date": "2026-12-17", "close_vnd": 11}, {"trade_date": "2026-12-16", "close_vnd": 10},
                  {"trade_date": "2026-12-15", "close_vnd": None}], "unit_note": "VND"}

def test_decode_text_block_and_structured():
    wrapped = {"content": [{"type": "text", "text": json.dumps(PRICE)}]}
    assert A.decode(wrapped)["symbol"] == "ABC"
    assert A.decode({"content": [], "structuredContent": PRICE})["symbol"] == "ABC"
    assert A.decode(json.dumps(PRICE))["symbol"] == "ABC"

@pytest.mark.parametrize("err,exc", [("NO_DATA", A.MCPNoData), ("INVALID_ARGUMENT", A.MCPInvalidArgument),
                                     ("UNAUTHORIZED", A.MCPUnauthorized), ("WEIRD", A.MCPError)])
def test_errors_are_typed_not_zero_rows(err, exc):
    with pytest.raises(exc) as e:
        A.decode({"error": err, "source": "ALGO", "warning": "w"})
    assert e.value.detail["warning"] == "w"   # original detail preserved

def test_price_excludes_incomplete_session_and_nulls():
    ps = A.parse_stock_price(PRICE, reference_session=date(2026, 12, 16))
    assert ps.reference == (date(2026, 12, 16), 10) and len(ps.rows) == 1 and len(ps.excluded) == 2

def test_synthetic_refused():
    with pytest.raises(A.SyntheticDataError):
        A.parse_stock_price(dict(PRICE, synthetic=True), reference_session=date(2026, 12, 16))
    with pytest.raises(A.SyntheticDataError):
        A.parse_sample_quote({"symbol": "DEMO_A", "sample_value": 100, "synthetic": True})

FUND = {"symbol": "ABC", "source": "ALGO", "synthetic": False, "retrieved_at_utc": "t", "data_mode": "LATEST_SNAPSHOT",
        "frequency": "Q", "pit_eligible": False, "publication_verified": False, "cfo_status": "PARTIAL",
        "field_mapping": {"gross_profit_raw": None},
        "rows": [{"period_end": "2026-09-30", "publication_date": None, "eps": 1.5, "net_income": 7,
                  "gross_profit_raw": None, "operating_cf_raw": None}]}

def test_fundamentals_nulls_preserved_and_pit_guard():
    r = A.parse_fundamentals(FUND)
    row = r.rows[0]
    assert row["gross_profit_raw"] is None and row["operating_cf_raw"] is None and row["roe"] is None
    assert str(row["eps"]) == "1.5" and r.cfo_status == "PARTIAL"
    with pytest.raises(A.MCPError):
        A.parse_fundamentals(FUND, require_pit=True)

def test_schema_error_on_missing_fields():
    with pytest.raises(A.MCPSchemaError):
        A.parse_fundamentals({"symbol": "ABC", "rows": []})

def test_status_compat():
    s = A.parse_status({"version": "0.5.1", "catalog_revision": "0.5.1", "tool_count": 10, "mode": "live-enabled"})
    assert s["compatible"]
    assert A.parse_status({"version": "0.6.0", "catalog_revision": "0.6.0", "tool_count": 10, "mode": "x"})["compatible"]
    assert not A.parse_status({"version": "0.7", "catalog_revision": "0.7.0", "tool_count": 11, "mode": "x"})["compatible"]

def test_bank_tools_marked_unverified():
    assert A.parse_bank_tool({"rows": []}, "get_bank_metrics")["verified_fields"] is False
