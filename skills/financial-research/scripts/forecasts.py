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
