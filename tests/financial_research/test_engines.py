"""DHC values come from the handover document's acceptance case (historical, not a live quote)."""
from datetime import date
from decimal import Decimal as D
import pytest
from scripts import normalize as N, financial_metrics as M, valuation as V, forecasts as F
from scripts.corporate_actions import CorporateAction, theoretical_ex_price, value_per_pre_action_share, post_action_shares_max

BN = D(10) ** 9
DHC = CorporateAction(record_date=date(2026, 12, 25), ex_date=None, payment_date=date(2027, 1, 22),
                      bonus_ratio=D("0.10"), cash_per_share=D(1000), source="VSDC 204056")

def close(a, b, rel="0.0005"): assert abs(D(a) - D(b)) <= abs(D(b)) * D(rel), (a, b)

def test_dhc_cash_and_margins():
    close(M.margin(D("714.15"), D("3106.9")), D("0.22986"))
    close(M.simple_fcf(D("578.44"), D("475.43")), D("103.02"), "0.001")
    assert M.net_cash(D("452.98"), D("1020.98"), D("1075.27")) == D("398.69")

def test_dhc_corporate_actions():
    assert post_action_shares_max(106_249_620, D("0.1")) == 116_874_582
    close(theoretical_ex_price(34400, DHC), D("30363.64"), "0.00001")
    for post, incl, up in [(17702, 20472, "-0.405"), (40575, 45633, "0.327"), (56116, 62727, "0.823")]:
        v = value_per_pre_action_share(post, DHC)
        close(v, incl, "0.0001"); close(V.upside(v, 34400), D(up), "0.005")

def test_dhc_base_pe_from_rounded_lnst():
    ni = V.normalised_earnings({2027: D(466) * BN, 2028: D(670) * BN}, {2027: D("0.7"), 2028: D("0.3")})
    # Rounded LNST gives 40,597; the handover's 40,575 used unrounded model earnings (~0.05% diff).
    close(V.pe_target(ni, 116_874_582, 9), 40575, "0.001")

def test_dhc_commodity_sensitivity():
    assert F.commodity_gp_sensitivity(316_000, D("1.2"), 10, 25_980) == D("-98516160000.0")
    assert F.asp_gp_sensitivity(316_000, 300) == D(94_800_000_000)

@pytest.mark.skip(reason="Handover bear/bull, EV/EBITDA and DCF need scenario earnings and FCFF from the private prototype (not supplied)")
def test_dhc_bear_bull_dcf_evebitda(): ...

def test_failure_modes():
    with pytest.raises(V.ValuationError): V.pe_target(-1, 100, 9)
    assert M.pe_multiple(100, D(0)) is None and M.growth(5, -1) is None
    with pytest.raises(V.ValuationError): V.fcff_dcf([1], "0.05", "0.06", 0, 1)

def test_contract_rules():
    ds = N.Dataset("XYZ", "VND")
    ds.add(field="cfo", value=None, unit="bn_vnd", period="9M2026", period_type="ytd", scope="consolidated",
           source="get_fundamentals", retrieved_at="t", data_mode="STRICT_PUBLICATION")
    assert ds.get("cfo", "9M2026") is None and ds.gaps
    with pytest.raises(N.DataContractError): ds.require("cfo", "9M2026")
    ds.add(field="rev", value=1, unit="bn_vnd", period="Q", period_type="quarter", scope="consolidated",
           source="pilot_sample_quote", retrieved_at="t", data_mode="SYNTHETIC")
    with pytest.raises(N.DataContractError): ds.get("rev", "Q")
    ds.add(field="ni", value=1, unit="bn_vnd", period="Q4", period_type="quarter", scope="separate",
           source="x", retrieved_at="t", data_mode="STRICT_PUBLICATION", published_on=date(2027, 1, 30))
    with pytest.raises(N.DataContractError): ds.get("ni", "Q4")            # scope mismatch
    with pytest.raises(N.DataContractError): ds.get("ni", "Q4", scope="separate", as_of=date(2026, 12, 17))  # look-ahead
    with pytest.raises(ValueError): N.check_same_period_type("quarter", "ytd")

def test_generic_bank_synthetic():
    """SYNTHETIC bank, different industry: justified P/B path, no DHC assumptions."""
    pb = V.justified_pb("0.18", "0.13", "0.05")
    close(pb, D("1.625"))
    r = V.fcff_dcf([100, 110, 120], "0.12", "0.03", 50, 10)
    assert 0 < r.terminal_share < 1 and r.per_share > 0


def test_driver_pnl_and_cagr():
    p = F.driver_pnl(1000, "0.25", "0.15", "0.01", "0.2", "0.1")
    assert p["pbt"] == D("110.00") and p["ni_consolidated"] == D("88.000") and p["ni_parent"] == D("79.2000")
    assert abs(F.cagr(100, 200, 5) - D("0.148698")) < D("0.000001")
    with pytest.raises(ValueError):
        F.cagr(-1, 2, 3)


def test_broker_checker_flags_inconsistency():
    from scripts.broker_check import BrokerChecker
    c = BrokerChecker({"eps": {"value": 1000, "page": 2}, "pe": {"value": "7.5", "page": 2},
                       "tp": {"value": 7500, "page": 2}, "tp_bad": {"value": 7700, "page": 3},
                       "px": {"value": 6000, "page": 2}, "up": {"value": 25, "page": 2}})
    assert c.target_from_eps_pe("tp", "eps", "pe").ok
    assert not c.target_from_eps_pe("tp_bad", "eps", "pe").ok
    assert c.upside("up", "tp", "px").ok
    s = c.summary()
    assert s["flags"] == 1 and "tp_bad@p3" in s["flagged"][0].locator
