"""DHC acceptance (handover §5) against the PRIVATE ALGO snapshot. Skipped when the file is absent (CI/public).
Place it at tests/financial_research/fixtures/private/DHC_ALGO_snapshot_20261217.json (git-ignored)."""
from decimal import Decimal as D
from pathlib import Path
import pytest
from scripts import mcp_adapter as A
from scripts.research import build, load_inputs
from scripts.render_report import render
from scripts.validate import check_displayed_against_ledger

ROOT = Path(__file__).resolve().parents[2]
SNAP = Path(__file__).parent / "fixtures/private/DHC_ALGO_snapshot_20261217.json"
pytestmark = pytest.mark.skipif(not SNAP.exists(), reason="private DHC ALGO snapshot not present")

def rel(a, b, tol):
    assert abs(D(a) - D(b)) <= abs(D(b)) * D(tol), (a, b)

@pytest.fixture(scope="module")
def m():
    return build(A.load_snapshot_bundle(SNAP), load_inputs(ROOT / "examples/dhc/inputs.json"))

def test_market_data(m):
    assert m.v("price.ref") == 34400 and m.v("price.sessions") == 19       # 17 Dec intraday excluded
    assert m.v("rel.DHC.pe") == D("6.102") and m.v("rel.DHC.pb") == D("1.424")
    rel(m.v("fy.revenue.2025"), "3631.0", "0.0001"); rel(m.v("fy.ni.2025"), "393.1", "0.0005")
    rel(m.v("q.rev.Q3/2026"), "1093.4", "0.0001"); rel(m.v("q.ni.Q3/2026"), "149.07", "0.0001")

def test_mcp_reconciles_with_statements(m):
    rel(m.v("ytd.rev"), "3106.9", "0.0001"); rel(m.v("ytd.ni"), "464.24", "0.0001")
    assert m.v("recon.ytd.rev") < D("0.2") and m.v("recon.ytd.ni") < D("0.2")

def test_eps_field_is_ttm(m):
    """Contract open question: source EPS = TTM NI / pre-action shares; and price/PE reproduces it."""
    eps = m.v("q.eps.Q3/2026")
    rel(m.v("ttm.ni") * 10**9 / m.v("shares.pre"), eps, "0.0001")
    rel(m.v("probe.eps_implied"), eps, "0.001")

def test_statements_and_actions(m):
    rel(m.v("calc.gm_ytd"), "22.99", "0.001"); rel(m.v("calc.fcf"), "103.02", "0.0002")
    assert m.v("calc.net_cash_st") == D("398.69") and "calc.net_cash" not in m.ledger.claims
    assert m.v("shares.post") == 116_874_582
    rel(m.v("ca.0.terp"), "30363.64", "0.000001")

def test_base_valuation_matches_handover(m):
    base = "Cơ sở (P/E 9x)"
    rel(m.v(f"val.pe.{base}.post"), 40575, "0.001")     # rounded LNST -> 40,597 (0.05%)
    rel(m.v(f"val.pe.{base}.incl"), 45633, "0.001")
    rel(m.v(f"val.pe.{base}.upside"), "32.7", "0.01")
    rel(m.v("sens.0"), "-98.51616", "0"); rel(m.v("sens.1"), "94.8", "0")

def test_gaps_and_blocks_reported(m):
    names = [b[0] for b in m.blocked]
    assert "EV/EBITDA" in names and "DCF FCFF" in names
    assert any("GVT" in g for _, g in m.gaps)
    assert [e["error_codes"] for e in m.source_errors] == [["NO_DATA"]]          # raw code kept for appendix C
    assert any("không có số liệu đã xác minh" in g for _, g in m.gaps)          # analyst-facing wording
    assert any(g.startswith("Lợi nhuận gộp chưa có") for _, g in m.gaps)

def test_render(m, tmp_path):
    out = render(m, tmp_path / "dhc.pdf")
    check_displayed_against_ledger(out["shown"], m.ledger)
