"""Valuation engines: P/E on normalised earnings, EV/EBITDA, FCFF DCF, justified P/B. All inputs explicit."""
from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional, Sequence
from .audit import D


class ValuationError(ValueError):
    pass


def normalised_earnings(earnings_by_year: dict, weights: dict) -> Decimal:
    if D(sum(D(w) for w in weights.values())) != 1:
        raise ValuationError("weights must sum to 1")
    missing = [y for y in weights if earnings_by_year.get(y) is None]
    if missing:
        raise ValuationError(f"missing earnings for {missing}")
    return sum(D(earnings_by_year[y]) * D(w) for y, w in weights.items())


def pe_target(net_income, shares, multiple) -> Decimal:
    ni = D(net_income)
    if ni <= 0:
        raise ValuationError("P/E valuation undefined for non-positive earnings")
    if shares <= 0:
        raise ValuationError("share count must be positive")
    return ni / D(shares) * D(multiple)


def ev_ebitda_target(ebitda, multiple, net_debt, minorities, shares) -> Decimal:
    if D(ebitda) <= 0:
        raise ValuationError("EV/EBITDA undefined for non-positive EBITDA")
    if D(shares) <= 0:
        raise ValuationError("share count must be positive")
    ev = D(ebitda) * D(multiple)
    return (ev - D(net_debt) - D(minorities)) / D(shares)


@dataclass
class DCFResult:
    ev: Decimal
    pv_explicit: Decimal
    pv_terminal: Decimal
    terminal_share: Decimal
    equity: Decimal
    per_share: Decimal


def fcff_dcf(fcff: Sequence, wacc, g, net_debt, shares, minorities=0,
             terminal_fcff: Optional[Decimal] = None, mid_year=False) -> DCFResult:
    """fcff: explicit-period FCFF (bn or VND, consistent with net_debt), year 1..N after valuation date.
    terminal_fcff: FCFF in year N+1; defaults to fcff[-1]*(1+g)."""
    wacc, g = D(wacc), D(g)
    if wacc <= g:
        raise ValuationError("WACC must exceed terminal growth")
    if not fcff:
        raise ValuationError("no explicit FCFF")
    pv = Decimal(0)
    for t, cf in enumerate(fcff, start=1):
        exp = D(t) - (Decimal("0.5") if mid_year else 0)
        pv += D(cf) / (1 + wacc) ** exp
    n = len(fcff)
    tcf = D(terminal_fcff) if terminal_fcff is not None else D(fcff[-1]) * (1 + g)
    tv = tcf / (wacc - g)
    pv_tv = tv / (1 + wacc) ** n
    ev = pv + pv_tv
    equity = ev - D(net_debt) - D(minorities)
    if D(shares) <= 0:
        raise ValuationError("share count must be positive")
    return DCFResult(ev, pv, pv_tv, pv_tv / ev, equity, equity / D(shares))


def terminal_fcff_from_roic(nopat_next, g, roic) -> Decimal:
    """Value-driver terminal: FCFF = NOPAT x (1 - g/ROIC)."""
    roic = D(roic)
    if roic <= 0:
        raise ValuationError("ROIC must be positive")
    return D(nopat_next) * (1 - D(g) / roic)


def justified_pb(roe, cost_of_equity, g) -> Decimal:
    roe, ke, g = D(roe), D(cost_of_equity), D(g)
    if ke <= g:
        raise ValuationError("cost of equity must exceed growth")
    return (roe - g) / (ke - g)


def upside(target, price) -> Decimal:
    if D(price) <= 0:
        raise ValuationError("reference price must be positive")
    return D(target) / D(price) - 1


def sensitivity(fn, base: dict, key: str, values: Sequence) -> list:
    out = []
    for v in values:
        kw = dict(base)
        kw[key] = v
        out.append((v, fn(**kw)))
    return out
