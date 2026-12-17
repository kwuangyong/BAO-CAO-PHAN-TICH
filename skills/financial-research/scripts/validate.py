"""Checks run before rendering: report numbers must equal ledger values; no missing required inputs."""
from __future__ import annotations
from decimal import Decimal
from .audit import Ledger


class ValidationError(AssertionError):
    pass


def check_tables_against_ledger(table_rows, ledger: Ledger, tol=Decimal("0.005")):
    """table_rows: iterable of (claim_name, displayed_value)."""
    errs = []
    for name, shown in table_rows:
        c = ledger.get(name)
        if c.value is None:
            if shown not in (None, "n/a", "—"):
                errs.append(f"{name}: ledger null but shown {shown}")
            continue
        if abs(Decimal(str(shown)) - c.value) > abs(c.value) * tol + Decimal("0.5"):
            errs.append(f"{name}: shown {shown} != ledger {c.value}")
    if errs:
        raise ValidationError("; ".join(errs))


def check_ledger_complete(ledger: Ledger):
    bad = [n for n, c in ledger.claims.items() if not c.provenance or not c.period]
    if bad:
        raise ValidationError(f"claims missing provenance/period: {bad}")
