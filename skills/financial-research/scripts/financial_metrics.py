"""Historical metrics. Returns None (not 0) when an input is missing or a ratio is meaningless."""
from __future__ import annotations
from decimal import Decimal
from typing import Optional


def safe_div(a, b) -> Optional[Decimal]:
    if a is None or b is None or b == 0:
        return None
    return Decimal(a) / Decimal(b)


def growth(cur, prev) -> Optional[Decimal]:
    if cur is None or prev is None or prev <= 0:
        return None  # growth from a non-positive base is not meaningful
    return cur / prev - 1


def margin(numer, revenue):
    return safe_div(numer, revenue)


def simple_fcf(cfo, capex_cash):
    """capex_cash is a positive outflow. Same period basis required by caller."""
    if cfo is None or capex_cash is None:
        return None
    return cfo - capex_cash


def net_cash(cash, st_investments, st_debt, lt_debt=Decimal(0)):
    if None in (cash, st_investments, st_debt, lt_debt):
        return None
    return cash + st_investments - st_debt - lt_debt


def pe_multiple(price, eps):
    """P/E is undefined for non-positive EPS."""
    if eps is None or eps <= 0 or price is None:
        return None
    return Decimal(price) / eps


def return_on(numer, avg_denominator):
    if avg_denominator is None or avg_denominator <= 0:
        return None
    return safe_div(numer, avg_denominator)
