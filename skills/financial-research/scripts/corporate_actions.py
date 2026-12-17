"""Corporate actions: stock bonus / split and cash dividend adjustments (ex-date aware)."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, ROUND_FLOOR
from typing import Optional
from .audit import D


@dataclass(frozen=True)
class CorporateAction:
    record_date: date
    ex_date: Optional[date]
    payment_date: Optional[date]
    bonus_ratio: Decimal = Decimal(0)   # 0.10 for 100:10
    cash_per_share: Decimal = Decimal(0)  # VND per pre-action share
    source: str = ""


def post_action_shares_max(pre_shares: int, bonus_ratio) -> int:
    """Upper bound; fractional entitlements are rounded down per holder so actual may be lower."""
    return pre_shares + int((Decimal(pre_shares) * D(bonus_ratio)).to_integral_value(ROUND_FLOOR))


def theoretical_ex_price(price, act: CorporateAction) -> Decimal:
    return (D(price) - act.cash_per_share) / (1 + act.bonus_ratio)


def value_per_pre_action_share(post_action_value, act: CorporateAction) -> Decimal:
    """Comparable value for one share held before the record date: post value x (1+bonus) + cash.
    The bonus shares are not profit; this only restores comparability with the pre-action price."""
    return D(post_action_value) * (1 + act.bonus_ratio) + act.cash_per_share


def chain_theoretical_price(price, actions) -> Decimal:
    """Apply pending actions in chronological order: p -> (p - cash)/(1 + bonus)."""
    p = D(price)
    for a in sorted(actions, key=lambda a: a.record_date):
        p = (p - a.cash_per_share) / (1 + a.bonus_ratio)
    return p


def chain_value_per_pre_action_share(post_all_value, actions) -> Decimal:
    """Value of one share held before ALL pending actions, given a value per share after all of them.
    Cash of a later action is paid per share outstanding at its record date (i.e. after earlier bonuses)."""
    v = D(post_all_value)
    for a in sorted(actions, key=lambda a: a.record_date, reverse=True):
        v = v * (1 + a.bonus_ratio) + a.cash_per_share
    return v


def is_pre_action(as_of: date, act: CorporateAction) -> bool:
    cut = act.ex_date or act.record_date
    return as_of < cut
