"""Canonical dataset: units, scale, periods, data mode, null handling. Never invents missing fields."""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional
from .audit import D

SCALES = {"vnd": Decimal(1), "mn_vnd": Decimal(10) ** 6, "bn_vnd": Decimal(10) ** 9}
DATA_MODES = {"STRICT_PUBLICATION", "LATEST_SNAPSHOT", "OFFLINE_FIXTURE", "SYNTHETIC"}


class DataContractError(ValueError):
    pass


@dataclass
class Observation:
    field: str
    value: Optional[Decimal]          # stored in VND (scale 1)
    period: str                       # e.g. "2026Q3", "9M2026", "FY2025", "2026-09-30"
    period_type: str                  # quarter | ytd | annual | point
    scope: str                        # consolidated | separate
    source: str
    retrieved_at: str
    data_mode: str
    published_on: Optional[date] = None


@dataclass
class Dataset:
    ticker: str
    currency: str
    observations: list = field(default_factory=list)
    gaps: list = field(default_factory=list)

    def add(self, *, field, value, unit, period, period_type, scope, source, retrieved_at,
            data_mode, published_on=None):
        if data_mode not in DATA_MODES:
            raise DataContractError(f"unknown data_mode {data_mode}")
        if unit not in SCALES:
            raise DataContractError(f"unknown unit {unit}")
        v = None if value is None else D(value) * SCALES[unit]
        if v is None:
            self.gaps.append((field, period, source))
        self.observations.append(Observation(field, v, period, period_type, scope, source,
                                             retrieved_at, data_mode, published_on))

    def get(self, field, period, *, scope="consolidated", as_of: Optional[date] = None,
            allow_synthetic=False) -> Optional[Decimal]:
        hits = [o for o in self.observations if o.field == field and o.period == period]
        if not hits:
            return None
        scopes = {o.scope for o in hits}
        if scope not in scopes:
            raise DataContractError(f"{field} {period}: only {scopes} available, wanted {scope}")
        hits = [o for o in hits if o.scope == scope]
        for o in hits:
            if o.data_mode == "SYNTHETIC" and not allow_synthetic:
                raise DataContractError(f"{field} {period}: synthetic data cannot back actual results")
            if as_of and o.published_on and o.published_on > as_of:
                raise DataContractError(f"{field} {period}: published {o.published_on} after report date {as_of} (look-ahead)")
        vals = {o.value for o in hits}
        if len(vals) > 1:
            raise DataContractError(f"{field} {period}: conflicting values {vals}")
        return hits[0].value

    def require(self, field, period, **kw) -> Decimal:
        v = self.get(field, period, **kw)
        if v is None:
            raise DataContractError(f"missing required field {field} for {period}")
        return v


def check_same_period_type(*obs_periods):
    """Refuse mixing quarter and YTD/annual figures in one ratio."""
    types = set(obs_periods)
    if len(types) > 1:
        raise DataContractError(f"period type mismatch: {types}")
