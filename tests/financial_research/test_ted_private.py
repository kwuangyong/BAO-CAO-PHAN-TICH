"""Second real case (infrastructure consulting, UPCOM): broker-report consistency + model rebuild.
Data lives only in the git-ignored private fixture; this file contains no broker figures."""
import json
from decimal import Decimal as D
from pathlib import Path
import pytest
from scripts import forecasts as F, valuation as V
from scripts.broker_check import BrokerChecker

FX = Path(__file__).parent / "fixtures/private/TED_broker_ASEANSC_20261110.json"
pytestmark = pytest.mark.skipif(not FX.exists(), reason="private TED broker fixture not present")
KNOWN_FLAGS = {"impl_1y", "impl_med"}   # documented inconsistencies in the source report (p33)


@pytest.fixture(scope="module")
def data():
    return json.loads(FX.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def checker(data):
    c = BrokerChecker(data["figures"])
    for s in ("base", "bear", "bull"):
        c.target_from_eps_pe(f"tp_{s}", f"eps27_{s}", f"pe_{s}")
        c.eps_from_ni(f"eps27_{s}", f"ni27_{s}", "shares", tol="0.001")
        c.upside(f"up_{s}", f"tp_{s}", "price")
    for k in ("1y", "med", "mean", "6m", "3y"):
        c.target_from_eps_pe(f"impl_{k}", "eps27_base", f"pe_{k}")
    c.check("mcap_bn", "mcap_bn", lambda: c.v("price") * c.v("shares") / 10**9, "price x shares", tol="0.001")
    c.growth("g_rev26", "rev26", "rev25"); c.growth("g_rev27", "rev27", "rev26")
    c.growth("g_ni26", "ni26", "ni25"); c.growth("g_ni27", "ni27_base", "ni26")
    c.growth("g_rev9m", "rev9m26", "rev9m25"); c.growth("g_nip9m", "nip9m26", "nip9m25")
    c.growth("g_nic9m", "nic9m26", "nic9m25"); c.growth("g_assets", "assets_sep26", "assets_dec25")
    for y, n, r in (("25", "ni25", "rev25"), ("26", "ni26", "rev26"), ("27", "ni27_base", "rev27")):
        c.ratio_pct(f"nm{y}", n, r)
    c.ratio_pct("gm9m26", "gp9m26", "rev9m26")
    c.check("de_dec25", "de_dec25", lambda: c.v("liab_dec25") / c.v("eq_dec25"), "liab/equity", tol="0.005")
    c.check("de_sep26", "de_sep26", lambda: c.v("liab_sep26") / c.v("eq_sep26"), "liab/equity", tol="0.005")
    c.check("balance_sep26", "assets_sep26", lambda: c.v("liab_sep26") + c.v("eq_sep26"), "L + E = A", tol="0")
    c.check("netcf9m26", "netcf9m26", lambda: c.v("cfo9m26") + c.v("cfi9m26") + c.v("cff9m26"), "CFO+CFI+CFF", tol="0")
    c.check("pe_fwd27", "pe_fwd27", lambda: c.v("price") / c.v("eps27_base"), "price / EPS27F", tol="0.002")
    c.check("cagr_rev", "cagr_rev", lambda: F.cagr(c.v("rev20"), c.v("rev25"), 5) * 100, "CAGR 2020-25", tol="0.005")
    c.check("cagr_ni", "cagr_ni", lambda: F.cagr(c.v("ni20"), c.v("ni25"), 5) * 100, "CAGR 2020-25", tol="0.005")
    return c


def test_scenarios_reproduce(checker):
    by = {r.name: r for r in checker.results}
    for s in ("base", "bear", "bull"):
        assert by[f"tp_{s} = eps27_{s} x pe_{s}"].ok
        assert by[f"up_{s}"].ok


def test_only_known_flags(checker):
    flagged = {r.locator.split("@")[0] for r in checker.summary()["flagged"]}
    assert flagged == KNOWN_FLAGS, [(r.name, r.reported, r.recomputed) for r in checker.summary()["flagged"]]


def test_driver_model_rebuilds_forecast(data, checker):
    f = data["figures"]
    y27 = F.driver_pnl(**{k: v for k, v in data["drivers"]["y2027"].items() if k != "page"})
    assert abs(y27["gross_profit"] - D(f["gp27"]["value"])) < D("0.05")
    assert abs(y27["pbt"] - D(f["pbt27"]["value"])) < D("0.05")
    assert abs(y27["ni_consolidated"] - D(f["nic27"]["value"])) < D("0.05")
    assert abs(y27["ni_parent"] - D(f["ni27_base"]["value"])) < D("0.05")
    q4 = F.driver_pnl(**{k: v for k, v in data["drivers"]["q4_2026"].items() if k != "page"})
    assert abs(D(f["nip9m26"]["value"]) + q4["ni_parent"] - D(f["ni26"]["value"])) < D("0.05")
    assert abs(D(f["gp9m26"]["value"]) + q4["gross_profit"] - D(f["gp26"]["value"])) < D("0.05")
    assert abs(D(f["nic9m26"]["value"]) + q4["ni_consolidated"] - D(f["nic26"]["value"])) < D("0.1")


def test_engine_valuation_matches_report(data):
    f = data["figures"]
    for s in ("base", "bear", "bull"):
        v = V.pe_target(D(f[f"ni27_{s}"]["value"]) * 10**9, f["shares"]["value"], f[f"pe_{s}"]["value"])
        assert abs(v - D(f[f"tp_{s}"]["value"])) / D(f[f"tp_{s}"]["value"]) < D("0.002")
