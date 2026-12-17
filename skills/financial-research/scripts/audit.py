"""Audit model: every calculated number carries value, unit, period, provenance, formula and kind."""
from __future__ import annotations
from dataclasses import dataclass, field, asdict
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional

KINDS = {"actual", "forecast", "assumption", "broker_estimate", "derived"}


def D(x) -> Optional[Decimal]:
    """Convert to Decimal via str (avoids float artefacts). None stays None."""
    if x is None:
        return None
    if isinstance(x, Decimal):
        return x
    return Decimal(str(x))


def rnd(x: Decimal, places: int = 2) -> Decimal:
    return x.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class Claim:
    name: str
    value: Optional[Decimal]
    unit: str
    period: str
    kind: str
    provenance: tuple = ()
    formula: str = ""
    notes: str = ""

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError(f"unknown claim kind {self.kind!r}")
        if not self.provenance or not all(str(p).strip() for p in self.provenance):
            raise ValueError(f"claim {self.name!r}: empty provenance")

    def to_dict(self):
        d = asdict(self)
        d["value"] = None if self.value is None else str(self.value)
        return d


@dataclass
class Ledger:
    claims: dict = field(default_factory=dict)

    def add(self, c: Claim) -> Claim:
        if c.name in self.claims:
            raise ValueError(f"duplicate claim id {c.name!r}")
        self.claims[c.name] = c
        return c

    def get(self, name: str) -> Claim:
        return self.claims[name]
