"""Regression tests for ChatGPT review round 2 of PR #1 (commit b40bf10)."""
import copy, json, re, shutil, subprocess
from datetime import date
from decimal import Decimal as D
from pathlib import Path
import pytest
from scripts import mcp_adapter as A
from scripts.research import build, load_inputs, earnings_basis, required_windows
from scripts.render_report import render

FX = Path(__file__).parent / "fixtures"
RAW = json.loads((FX / "synthetic_bundle.json").read_text(encoding="utf-8"))
INPUTS = load_inputs(FX / "synthetic_inputs.json")
GVT_LIVE = {"content": [{"type": "text", "text": "{\"error\":\"NO_DATA\"}"}],
            "structuredContent": {"error_code": "INVALID_ARGUMENT"}, "isError": True}


def _model(items=None, inputs=None):
    items = items if items is not None else RAW["data"] + RAW["peer"]
    return build(A.classify_items(items), inputs or copy.deepcopy(INPUTS), allow_synthetic=True)


# ---- P1-6: conflicting error envelope ----
def test_conflicting_error_codes_are_all_kept():
    with pytest.raises(A.MCPConflictingError) as e:
        A.decode(GVT_LIVE, {"tool": "get_valuation_history", "symbol": "GVT"})
    d = e.value.detail
    assert d["error"] == "CONFLICTING_ERRORS" and d["error_codes"] == ["INVALID_ARGUMENT", "NO_DATA"]
    assert d["error_sources"] == {"text": "NO_DATA", "structuredContent": "INVALID_ARGUMENT"}
    assert d["text_payload"] == {"error": "NO_DATA"} and d["structured_payload"] == {"error_code": "INVALID_ARGUMENT"}
    assert d["symbol"] == "GVT" and d["tool"] == "get_valuation_history" and d["is_error_flag"]

def test_agreeing_codes_and_structured_only_code():
    agree = {"content": [{"type": "text", "text": "{\"error\":\"NO_DATA\",\"warning\":\"w\"}"}],
             "structuredContent": {"error_code": "NO_DATA"}, "isError": True}
    with pytest.raises(A.MCPNoData) as e:
        A.decode(agree)
    assert e.value.detail["warning"] == "w"
    with pytest.raises(A.MCPInvalidArgument):
        A.decode({"structuredContent": {"error_code": "INVALID_ARGUMENT"}, "isError": True})

def test_recorded_call_context_reaches_report(tmp_path):
    items = RAW["data"] + [{"tool": "get_valuation_history", "arguments": {"symbol": "PEERX", "start_date": "2026-04-01"},
                            "result": GVT_LIVE}]
    m = _model(items)
    e = m.source_errors[0]
    assert e["symbol"] == "PEERX" and e["arguments"]["start_date"] == "2026-04-01" and e["error"] == "CONFLICTING_ERRORS"
    gap = [g for t, g in m.gaps if t == "Nguồn dữ liệu"][0]
    assert gap.startswith("PEERX: nguồn dữ liệu trả về thông tin lỗi không nhất quán")
    assert "TOOL_ERROR" not in gap and "from ?" not in gap
    if shutil.which("pdftotext"):
        out = render(m, tmp_path / "r.pdf")
        txt = subprocess.run(["pdftotext", "-layout", out["path"], "-"], capture_output=True, text=True).stdout
        body, appendix = txt.split("Phụ lục A")[0], txt.split("Phụ lục C. Lỗi nguồn dữ liệu")[1]
        assert "INVALID_ARGUMENT" not in body and "NO_DATA" not in body
        assert "INVALID_ARGUMENT" in appendix and "NO_DATA" in appendix and "PEERX" in appendix


# ---- P1-7: YTD and TTM with exactly Q4 previous year .. Q3 current year ----
def _four_quarters():
    f = copy.deepcopy(RAW["data"][1])
    f["rows"] = [
        {"period_end": "2025-12-31", "net_income": 50e9, "net_revenue_raw": 900e9},
        {"period_end": "2026-03-31", "net_income": 52e9, "net_revenue_raw": 950e9},
        {"period_end": "2026-06-30", "net_income": 55e9, "net_revenue_raw": 980e9},
        {"period_end": "2026-09-30", "net_income": 58e9, "net_revenue_raw": 1000e9}]
    return [RAW["data"][0], f, RAW["data"][2], RAW["data"][3]]

def test_ytd_and_ttm_without_prior_year():
    inp = copy.deepcopy(INPUTS); inp["research_date"] = "2026-12-17"; inp["reference_session"] = "2026-06-29"
    m = _model(_four_quarters(), inp)
    assert m.v("ytd.rev") == 2930 and m.v("ytd.ni") == 165 and m.ledger.get("ytd.ni").period == "9M2026"
    assert m.v("ttm.ni") == 215
    assert "ytd.ni_yoy" not in m.ledger.claims                       # comparison needs 9M2025, absent
    assert any("cùng kỳ năm trước" in g and "31/03/2025" in g for _, g in m.gaps)

def test_ttm_requires_consecutive_quarters():
    items = _four_quarters(); items[1]["rows"].pop(1)                # drop Q1/2026 -> gap in the chain
    inp = copy.deepcopy(INPUTS); inp["research_date"] = "2026-12-17"
    m = _model(items, inp)
    assert "ttm.ni" not in m.ledger.claims and "ytd.ni" not in m.ledger.claims
    assert any("4 quý liên tiếp" in g for _, g in m.gaps)

def test_required_windows():
    w = required_windows(date(2026, 9, 30))
    assert w == {"ytd": date(2026, 3, 31), "ytd_yoy": date(2025, 3, 31), "ttm": date(2025, 12, 31),
                 "quarter_yoy": date(2025, 9, 30)}


# ---- P2-8: earnings_basis ----
@pytest.mark.parametrize("s,basis", [({"net_income": {"2026": 1}}, "own"), ({"earnings_basis": "own", "net_income": {"2026": 1}}, "own"),
                                     ({"earnings_basis": "base"}, "base"), ({"use_base_earnings": True}, "base"), ({}, None),
                                     ({"earnings_basis": "own"}, "own")])
def test_earnings_basis_resolution(s, basis):
    assert earnings_basis(s) == basis

@pytest.mark.parametrize("s", [{"earnings_basis": "own", "use_base_earnings": True},
                               {"earnings_basis": "base", "net_income": {"2026": 1}},
                               {"use_base_earnings": True, "net_income": {"2026": 1}},
                               {"earnings_basis": "base", "use_base_earnings": False},
                               {"earnings_basis": "median"}])
def test_contradictory_basis_rejected(s):
    with pytest.raises(ValueError):
        earnings_basis(dict(s, name="X"))

def test_own_basis_without_earnings_blocked():
    inp = copy.deepcopy(INPUTS)
    sc = inp["valuation"]["pe"]["scenarios"][0]; sc.pop("net_income"); sc["earnings_basis"] = "own"
    m = _model(inputs=inp)
    assert "val.pe.Bear.earn" not in m.ledger.claims and any(n == "Kịch bản Bear" for n, _ in m.blocked)

def test_mixed_mode_shown_in_pdf(tmp_path):
    m = _model()
    assert m.tables["pe"]["mode"] == "mixed" and m.tables["pe"]["header"][1] == "Cơ sở LNST"
    if shutil.which("pdftotext"):
        txt = subprocess.run(["pdftotext", "-layout", render(m, tmp_path / "r.pdf")["path"], "-"],
                             capture_output=True, text=True).stdout
        assert "kết hợp kịch bản lợi nhuận và độ nhạy P/E" in txt and "LNST riêng của kịch bản" in txt


# ---- P2-9: EV bridge details ----
def test_bridge_has_shares_date_and_dcf_assumptions(tmp_path):
    m = _model()
    for k in ("val.dcf", "val.ev_ebitda"):
        assert m.v(f"{k}.shares") == 200_000_000
        assert m.ledger.get(f"{k}.equity").notes == "Giá trị vốn chủ thuộc cổ đông công ty mẹ"
    assert m.v("val.dcf.wacc") == 12 and m.v("val.dcf.g") == 3 and m.v("val.dcf.roic") == 15
    inp = copy.deepcopy(INPUTS); del inp["valuation"]["dcf"]["valuation_date"]
    m2 = _model(inputs=inp)
    assert "val.dcf.post" not in m2.ledger.claims and ("DCF FCFF", "chưa khai báo ngày định giá (valuation_date)") in m2.blocked
    if shutil.which("pdftotext"):
        txt = subprocess.run(["pdftotext", "-layout", render(m, tmp_path / "r.pdf")["path"], "-"],
                             capture_output=True, text=True).stdout
        for s in ("Ngày định giá", "Số cổ phiếu (mẫu số)", "WACC", "Tăng trưởng dài hạn g", "ROIC dài hạn",
                  "Giá trị vốn chủ thuộc cổ đông công ty"):   # cell wraps before "mẹ"
            assert s in txt, s


# ---- P2-10: analyst-facing Vietnamese (DHC inputs file is public; check it renders clean) ----
def test_dhc_inputs_have_no_internal_terms():
    txt = (Path(__file__).resolve().parents[2] / "examples/dhc/inputs.json").read_text(encoding="utf-8")
    data = json.loads(txt); data.pop("_note")
    body = json.dumps(data, ensure_ascii=False)
    assert not re.search(r"(?i)handover|prototype|\bbear\b|\bbull\b", body)

def test_pdf_body_has_no_technical_terms(tmp_path):
    if not shutil.which("pdftotext"):
        pytest.skip("pdftotext missing")
    txt = subprocess.run(["pdftotext", "-layout", render(_model(), tmp_path / "r.pdf")["path"], "-"],
                         capture_output=True, text=True).stdout
    body = txt.split("Phụ lục A")[0]
    for term in ("TOOL_ERROR", "NO_DATA", "INVALID_ARGUMENT", "get_fundamentals:", "LATEST_SNAPSHOT", "pit_eligible",
                 "historical_statistics", "_raw", "prototype", "handover", "MCP:"):
        assert term not in body, term


def test_forecast_kind_is_explicit_not_inferred_from_source_label():
    inp = copy.deepcopy(INPUTS); inp["forecast"]["source"] = "Giả định độc lập của chuyên viên"
    assert _model(inputs=inp).ledger.get("fc.revenue.2026").kind == "assumption"
    inp["forecast"]["kind"] = "broker_estimate"
    assert _model(inputs=inp).ledger.get("fc.revenue.2026").kind == "broker_estimate"
    inp["forecast"]["kind"] = "guess"
    with pytest.raises(ValueError):
        _model(inputs=inp)
