"""Generic (non-DHC, different industry) case on a SYNTHETIC fixture: proves the pipeline is ticker-agnostic."""
import shutil, subprocess
from pathlib import Path
from decimal import Decimal
import pytest
from scripts import mcp_adapter as A
from scripts.research import build, load_inputs
from scripts.render_report import render
from scripts.validate import check_displayed_against_ledger

FX = Path(__file__).parent / "fixtures"

@pytest.fixture(scope="module")
def model():
    return build(A.load_snapshot_bundle(FX / "synthetic_bundle.json"), load_inputs(FX / "synthetic_inputs.json"),
                 allow_synthetic=True)

def test_synthetic_needs_explicit_flag():
    with pytest.raises(A.SyntheticDataError):
        build(A.load_snapshot_bundle(FX / "synthetic_bundle.json"), load_inputs(FX / "synthetic_inputs.json"))

def test_generic_model(model):
    v = model.v
    assert v("price.ref") == 50000                     # 30/6 row is after reference session
    assert v("q.ni_yoy.Q1/2026") == pytest.approx(Decimal(30))
    assert v("q.eps.Q3/2025") is None                  # null stays null
    assert v("calc.fcf") == 40
    # Bear/Bull use their own earnings; Base falls back to the forecast table
    assert v("val.pe.Bear.earn") == 185 and v("val.pe.Base.earn") == 225 and v("val.pe.Bull.earn") == 255
    assert v("val.pe.Base.post") == Decimal(225) * 10**9 / 200_000_000 * 12
    assert v("val.pe.Base.incl") == v("val.pe.Base.post")          # no pending corporate action
    assert v("val.ev_ebitda.post") == (Decimal(400) * 7 - 300) * 10**9 / 200_000_000
    assert 0 < v("val.dcf.tv_share") < 100
    assert any(t == "So sánh ngang ngành" and g.startswith("PEERX") for t, g in model.gaps)
    assert not model.blocked

def test_render_and_validate(model, tmp_path):
    out = render(model, tmp_path / "r.pdf")
    check_displayed_against_ledger(out["shown"], model.ledger)
    assert out["shown"] and all(isinstance(t, str) for _, t in out["shown"])
    assert Path(out["path"]).stat().st_size > 10_000
    if shutil.which("pdftotext"):
        txt = subprocess.run(["pdftotext", "-layout", out["path"], "-"], capture_output=True, text=True).stdout
        for s in ("Định giá theo kịch bản", "Phân tích chưa thể thực hiện", "Dữ liệu còn thiếu", "Sổ kiểm toán", "giả định", "thực tế", "13.500"):
            assert s in txt, s   # Vietnamese glyphs extracted intact; base post value 13.500
