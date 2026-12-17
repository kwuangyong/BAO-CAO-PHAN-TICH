"""Scenario container: explicit, parameterised assumptions; actuals and forecasts never mixed."""
from __future__ import annotations
from dataclasses import dataclass, field
from decimal import Decimal
from .audit import D


@dataclass
class Scenario:
    name: str
    revenue: dict                       # year -> value
    net_income: dict                    # year -> value
    gross_margin: dict = field(default_factory=dict)
    multiple: Decimal = Decimal(0)
    source: str = "independent_assumption"  # or broker:<name>, company_guidance

    def __post_init__(self):
        self.multiple = D(self.multiple)


def check_no_overlap(actual_years, forecast_years):
    overlap = set(actual_years) & set(forecast_years)
    if overlap:
        raise ValueError(f"forecast years overlap actuals: {sorted(overlap)}")


def commodity_gp_sensitivity(volume_t, input_coeff, shock_usd_per_t, fx) -> Decimal:
    """Gross-profit impact (VND) of an input price shock under fixed volume, before pass-through."""
    return -D(volume_t) * D(input_coeff) * D(shock_usd_per_t) * D(fx)


def asp_gp_sensitivity(volume_t, shock_vnd_per_kg) -> Decimal:
    return D(volume_t) * 1000 * D(shock_vnd_per_kg)


def driver_pnl(revenue, gross_margin, sga_pct, net_fin_pct, tax_rate, minority_share):
    """Rebuild a simple P&L from ratio drivers (all ratios as decimals). Returns dict in revenue units.
    PBT = GP - SG&A + net financial result; consolidated NI = PBT x (1 - tax); parent NI = NI x (1 - minority)."""
    rev = D(revenue)
    gp = rev * D(gross_margin)
    sga = rev * D(sga_pct)
    fin = rev * D(net_fin_pct)
    pbt = gp - sga + fin
    ni = pbt * (1 - D(tax_rate))
    parent = ni * (1 - D(minority_share))
    return {"revenue": rev, "gross_profit": gp, "sga": sga, "net_fin": fin, "pbt": pbt,
            "ni_consolidated": ni, "ni_parent": parent}


def cagr(first, last, years) -> Decimal:
    if D(first) <= 0 or years <= 0:
        raise ValueError("CAGR needs a positive start value and years > 0")
    if D(last) <= 0:
        raise ValueError("CAGR undefined for a non-positive end value")
    return (D(last) / D(first)) ** (Decimal(1) / D(years)) - 1
