"""Regression tests for ChatGPT review of PR #1 (commit 8089493). One test (or group) per finding."""
import copy, json
from datetime import date
from decimal import Decimal as D
from pathlib import Path
import pytest
from scripts import mcp_adapter as A, forecasts as F, valuation as V
from scripts.audit import Claim, Ledger
from scripts.corporate_actions import CorporateAction, chain_theoretical_price, chain_value_per_pre_action_share
from scripts.research import build, load_inputs
from scripts.render_report import render
from scripts.validate import check_displayed_against_ledger, ValidationError

FX = Path(__file__).parent / "fixtures"
RAW = json.loads((FX / "synthetic_bundle.json").read_text(encoding="utf-8"))
INPUTS = load_inputs(FX / "synthetic_inputs.json")


def _model(items=None, inputs=None):
    items = items if items is not None else RAW["data"] + RAW["peer"]
    return build(A.classify_items(items), inputs or copy.deepcopy(INPUTS), allow_synthetic=True)


# ---- P1-1: bundle items wrapped in MCP envelopes ----
def _wrap_text(p): return {"content": [{"type": "text", "text": json.dumps(p)}]}
def _wrap_sc(p): return {"structuredContent": p}

@pytest.mark.parametrize("wrap", [lambda p: p, _wrap_text, _wrap_sc, json.dumps])
def test_bundle_decodes_every_envelope(wrap):
    b = A.classify_items([wrap(x) for x in RAW["data"]] + RAW["peer"])
    assert len(b["prices"]) == 1 and len(b["fundamentals"]) == 1 and len(b["valuation"]) == 1 and len(b["index"]) == 1
    assert [e["error"] for e in b["errors"]] == ["NO_DATA"]

def test_mixed_bundle_and_typed_errors(tmp_path):
    items = [RAW["data"][0], _wrap_text(RAW["data"][1]), _wrap_sc(RAW["data"][2]), RAW["data"][3],
             _wrap_text({"error": "UNAUTHORIZED", "source": "MCP", "warning": "reauth"}),
             {"content": [{"type": "text", "text": "upstream timeout"}], "isError": True}]
    f = tmp_path / "b.json"; f.write_text(json.dumps({"data": items}), encoding="utf-8")
    b = A.load_snapshot_bundle(f)
    assert len(b["prices"]) == len(b["fundamentals"]) == len(b["valuation"]) == len(b["index"]) == 1
    errs = {e["error"]: e for e in b["errors"]}
    assert errs["UNAUTHORIZED"]["error_type"] == "MCPUnauthorized" and errs["UNAUTHORIZED"]["warning"] == "reauth"
    assert errs["TOOL_ERROR"]["text_payload"] == "upstream timeout"
    assert b["prices"][0]["source"] == "SYNTHETIC fixture"        # provenance preserved


# ---- P1-2: scenario earnings never silently fall back to base ----
def test_scenario_without_own_earnings_is_blocked():
    inp = copy.deepcopy(INPUTS)
    del inp["valuation"]["pe"]["scenarios"][0]["net_income"]          # Bear, no use_base_earnings flag
    m = _model(inputs=inp)
    assert "val.pe.Bear.earn" not in m.ledger.claims
    assert any(n == "Kịch bản Bear" for n, _ in m.blocked)

def test_explicit_base_earnings_is_multiple_sensitivity():
    inp = copy.deepcopy(INPUTS)
    for s in inp["valuation"]["pe"]["scenarios"]:
        s.pop("net_income", None); s["use_base_earnings"] = True
    m = _model(inputs=inp)
    assert m.tables["pe"]["mode"] == "multiple_sensitivity"
    assert m.v("val.pe.Bear.earn") == m.v("val.pe.Bull.earn") == 225
    assert _model().tables["pe"]["mode"] == "mixed"


# ---- P1-3: missing latest-quarter NI must not crash the PDF ----
def test_pdf_renders_with_null_latest_quarter(tmp_path):
    items = copy.deepcopy(RAW["data"] + RAW["peer"])
    items[1]["rows"][-1]["net_income"] = None
    m = _model(items)
    out = render(m, tmp_path / "r.pdf")
    assert "ytd.ni" not in m.ledger.claims and "ytd.ni" in out["missing"]


# ---- P1-4: minorities flow through the DCF and EV/EBITDA bridges ----
@pytest.mark.parametrize("key", ["dcf", "ev_ebitda"])
def test_minorities_reduce_value(key):
    base = _model().v(f"val.{key}.post")
    inp = copy.deepcopy(INPUTS); inp["valuation"][key]["minorities_bn"] = 100
    m = _model(inputs=inp)
    assert base - m.v(f"val.{key}.post") == 500                   # 100 bn / 200 m shares
    assert m.v(f"val.{key}.equity") == m.v(f"val.{key}.ev") - m.v(f"val.{key}.net_debt") - 100

def test_missing_minorities_blocks_instead_of_zero():
    inp = copy.deepcopy(INPUTS); del inp["valuation"]["dcf"]["minorities_bn"]
    m = _model(inputs=inp)
    assert "val.dcf.post" not in m.ledger.claims and any(n == "DCF FCFF" for n, _ in m.blocked)


# ---- P2-5: methods are independent ----
def test_dcf_and_ev_run_without_pe():
    inp = copy.deepcopy(INPUTS); del inp["valuation"]["pe"]
    m = _model(inputs=inp)
    assert "val.dcf.post" in m.ledger.claims and "val.ev_ebitda.post" in m.ledger.claims
    assert ("Định giá P/E", "chưa cung cấp giả định P/E") in m.blocked


# ---- §6 model & audit ----
def test_lt_debt_not_defaulted_to_zero():
    inp = copy.deepcopy(INPUTS)
    inp["company_disclosures"] += [
        {"field": f, "value": v, "unit": "bn_vnd", "period": "2026-03-31", "period_type": "point",
         "published_on": "2026-04-28", "source": "SYNTHETIC statement"}
        for f, v in (("cash", 100), ("st_investments", 50), ("st_debt", 30))]
    m = _model(inputs=inp)
    assert "calc.net_cash" not in m.ledger.claims and m.v("calc.net_cash_st") == 120
    inp["company_disclosures"].append({"field": "lt_debt", "value": 70, "unit": "bn_vnd", "period": "2026-03-31",
                                       "period_type": "point", "published_on": "2026-04-28", "source": "SYNTHETIC"})
    assert _model(inputs=inp).v("calc.net_cash") == 50

def test_multiple_corporate_actions_sequential():
    a1 = CorporateAction(date(2027, 1, 10), None, None, D("0.10"), D(1000), "s1")
    a2 = CorporateAction(date(2027, 3, 10), None, None, D("0.20"), D(500), "s2")
    assert chain_theoretical_price(D(34400), [a2, a1]) == ((D(34400) - 1000) / D("1.1") - 500) / D("1.2")
    # one pre share -> 1.1 shares after a1 (+1000) -> 1.32 shares after a2 (+500 x 1.1)
    assert chain_value_per_pre_action_share(D(10000), [a1, a2]) == D(10000) * D("1.32") + 1000 + 550
    inp = copy.deepcopy(INPUTS)
    inp["corporate_actions"] = [{"record_date": "2027-03-10", "bonus_ratio": "0.2", "cash_per_share": 500, "source": "s2"},
                                {"record_date": "2027-01-10", "bonus_ratio": "0.1", "cash_per_share": 1000, "source": "s1"}]
    m = _model(inputs=inp)
    assert m.v("shares.post") == 264_000_000
    assert abs(m.v("val.pe.Base.incl") - (m.v("val.pe.Base.post") * D("1.32") + 1550)) < D("1e-15")

def test_reconciliation_requires_same_period():
    inp = copy.deepcopy(INPUTS)
    inp["company_disclosures"].append({"field": "revenue_ytd", "value": 950, "unit": "bn_vnd", "period": "6M2026",
                                       "period_type": "ytd", "published_on": "2026-04-28", "source": "SYNTHETIC"})
    m = _model(inputs=inp)
    assert "recon.ytd.rev" not in m.ledger.claims and any("không đối chiếu" in g for _, g in m.gaps)

def test_zero_denominators():
    with pytest.raises(V.ValuationError): V.upside(100, 0)
    with pytest.raises(V.ValuationError): V.fcff_dcf([1], "0.1", "0.02", 0, 0)
    with pytest.raises(V.ValuationError): V.ev_ebitda_target(10, 5, 0, 0, 0)

def test_display_validation_parses_text():
    L = Ledger(); L.add(Claim("x", D("45657.10"), "VND", "p", "derived", ("s",)))
    check_displayed_against_ledger([("x", "45.657")], L)
    with pytest.raises(ValidationError): check_displayed_against_ledger([("x", "45.700")], L)

def test_duplicate_ids_and_empty_provenance_rejected():
    L = Ledger(); L.add(Claim("x", D(1), "u", "p", "actual", ("s",)))
    with pytest.raises(ValueError): L.add(Claim("x", D(2), "u", "p", "actual", ("s",)))
    with pytest.raises(ValueError): Claim("y", D(1), "u", "p", "actual", ())
    with pytest.raises(ValueError): Claim("y", D(1), "u", "p", "actual", ("",))

def test_decimal_cagr_and_mid_year():
    g = F.cagr(D("860.5"), D("1796.4"), 5)
    assert isinstance(g, D) and abs(g - D("0.1586")) < D("0.0001")
    end = V.fcff_dcf([100, 100], "0.1", "0.02", 0, 1)
    mid = V.fcff_dcf([100, 100], "0.1", "0.02", 0, 1, mid_year=True)
    assert isinstance(mid.pv_explicit, D) and mid.pv_explicit > end.pv_explicit
    assert abs(mid.pv_explicit - (D(100) / D("1.1") ** D("0.5") + D(100) / D("1.1") ** D("1.5"))) < D("1e-20")


# ---- §7 PDF ----
def test_pdf_vietnamese_layout(tmp_path):
    import shutil, subprocess
    if not shutil.which("pdftotext"):
        pytest.skip("pdftotext missing")
    inp = copy.deepcopy(INPUTS)
    for s in inp["valuation"]["pe"]["scenarios"]:
        s.pop("net_income", None); s["use_base_earnings"] = True
    inp["risks"] = ["Rủi ro A.", "Rủi ro B."]
    items = copy.deepcopy(RAW["data"] + RAW["peer"]); items[0]["rows"] = items[0]["rows"][1:2]   # one price point
    m = _model(items, inp)
    out = render(m, tmp_path / "r.pdf")
    txt = subprocess.run(["pdftotext", "-layout", out["path"], "-"], capture_output=True, text=True).stdout
    assert "Độ nhạy theo hệ số P/E" in txt and "dùng cùng một LNST chuẩn hóa 225,00 tỷ đồng" in txt
    assert "Rủi ro chính" in txt and "Phân tích chưa thể thực hiện" in txt and "Dữ liệu còn thiếu" in txt
    import re
    body = txt.split("Phụ lục A")[0]
    assert not re.search(r"\b(derived|assumption|actual|forecast)\b", body), "untranslated claim kind"
    assert m.series["price"] and len(m.series["price"]) == 1     # chart skipped, no crash
