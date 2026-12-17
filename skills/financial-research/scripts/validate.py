"""Checks run before rendering: report numbers must equal ledger values; no missing required inputs."""
from __future__ import annotations
from decimal import Decimal
from .audit import Ledger


class ValidationError(AssertionError):
    pass


def check_ledger_complete(ledger: Ledger):
    bad = [n for n, c in ledger.claims.items() if not c.provenance or not c.period]
    if bad:
        raise ValidationError(f"claims missing provenance/period: {bad}")


def parse_vi_number(text: str) -> Decimal:
    """Parse '1.234,5' / '-3,3' back to Decimal."""
    t = text.strip().replace(".", "").replace(",", ".")
    return Decimal(t)


def check_displayed_against_ledger(shown, ledger: Ledger):
    """shown: (claim_name, displayed_text). The text is parsed back and must equal the ledger value
    within half a unit of the last displayed digit (i.e. only rounding is allowed)."""
    errs = []
    for name, text in shown:
        c = ledger.get(name)
        if c.value is None:
            if text not in ("n/a", "không khả dụng"):
                errs.append(f"{name}: ledger null but shown {text!r}")
            continue
        try:
            num = parse_vi_number(text)
        except Exception:
            errs.append(f"{name}: unparseable display {text!r}")
            continue
        dec = len(text.split(",")[1]) if "," in text else 0
        if abs(num - c.value) > Decimal(5) * Decimal(10) ** (-dec - 1):
            errs.append(f"{name}: shown {text} vs ledger {c.value}")
    if errs:
        raise ValidationError("; ".join(errs))
