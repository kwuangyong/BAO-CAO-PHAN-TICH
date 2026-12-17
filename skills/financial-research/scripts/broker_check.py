"""Consistency checks for figures extracted from a broker / research report.

Input is a list of extracted claims (value + page locator). Each check recomputes an identity
from the report's own inputs and flags differences beyond tolerance. The report's figures are
evidence of the broker's opinion, never facts about the company."""
from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal
from typing import Callable, Optional
from .audit import D


@dataclass
class CheckResult:
    name: str
    reported: Decimal
    recomputed: Decimal
    diff_rel: Decimal
    ok: bool
    locator: str
    formula: str


def _rel(a, b):
    a, b = D(a), D(b)
    return abs(a - b) / abs(b) if b else abs(a - b)


class BrokerChecker:
    def __init__(self, figures: dict, default_tol="0.002"):
        """figures: key -> {"value": number, "page": int|str}"""
        self.f = figures
        self.tol = D(default_tol)
        self.results: list[CheckResult] = []

    def v(self, key) -> Decimal:
        return D(self.f[key]["value"])

    def loc(self, *keys) -> str:
        return ", ".join(f"{k}@p{self.f[k].get('page', '?')}" for k in keys if k in self.f)

    def check(self, name, reported_key, recompute: Callable[[], Decimal], formula, keys=(), tol=None,
              abs_tol: Optional[Decimal] = None):
        rep = self.v(reported_key)
        rec = D(recompute())
        diff = _rel(rec, rep)
        ok = diff <= (D(tol) if tol is not None else self.tol) or (abs_tol is not None and abs(rec - rep) <= D(abs_tol))
        r = CheckResult(name, rep, rec, diff, ok, self.loc(reported_key, *keys), formula)
        self.results.append(r)
        return r

    # ---- reusable identities ----
    def target_from_eps_pe(self, target, eps, pe, round_to=100):
        def rec():
            raw = self.v(eps) * self.v(pe)
            return (raw / round_to).quantize(Decimal(1)) * round_to
        return self.check(f"{target} = {eps} x {pe}", target, rec, "EPS x P/E, rounded", (eps, pe),
                          tol="0", abs_tol=round_to / 2)

    def eps_from_ni(self, eps, ni_bn, shares, tol="0.002"):
        return self.check(f"{eps} = {ni_bn}/{shares}", eps, lambda: self.v(ni_bn) * 10**9 / self.v(shares),
                          "NI / shares", (ni_bn, shares), tol=tol)

    def upside(self, upside_pct, target, price):
        return self.check(f"{upside_pct}", upside_pct, lambda: (self.v(target) / self.v(price) - 1) * 100,
                          "target/price - 1", (target, price), tol="0", abs_tol=Decimal("0.05"))

    def growth(self, g_pct, cur, prev):
        return self.check(f"{g_pct}", g_pct, lambda: (self.v(cur) / self.v(prev) - 1) * 100,
                          "cur/prev - 1", (cur, prev), tol="0", abs_tol=Decimal("0.15"))

    def ratio_pct(self, r_pct, num, den, abs_tol="0.05"):
        return self.check(f"{r_pct}", r_pct, lambda: self.v(num) / self.v(den) * 100, "num/den",
                          (num, den), tol="0", abs_tol=D(abs_tol))

    def summary(self):
        bad = [r for r in self.results if not r.ok]
        return {"checks": len(self.results), "flags": len(bad), "flagged": bad}
