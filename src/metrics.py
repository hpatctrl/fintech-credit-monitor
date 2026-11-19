"""Standard credit metrics, defined exactly as in METHODOLOGY.md."""
from __future__ import annotations

from typing import Sequence


def _avg(begin: float, end: float) -> float:
    return (begin + end) / 2.0


def annualized_nco_rate(gross_chargeoffs: float, recoveries: float, begin_receivables: float,
                        end_receivables: float, months: int = 3) -> float:
    """(Charge-offs - recoveries) / average receivables, annualized."""
    avg = _avg(begin_receivables, end_receivables)
    if avg <= 0:
        raise ValueError("Average receivables must be positive")
    return (gross_chargeoffs - recoveries) / avg * (12.0 / months)


def delinquency_rate(past_due_balance: float, end_receivables: float) -> float:
    if end_receivables <= 0:
        raise ValueError("Receivables must be positive")
    return past_due_balance / end_receivables


def reserve_coverage(allowance: float, end_receivables: float) -> float:
    if end_receivables <= 0:
        raise ValueError("Receivables must be positive")
    return allowance / end_receivables


def months_of_chargeoffs_covered(allowance: float, net_chargeoffs_in_period: float, months: int = 3) -> float:
    monthly = net_chargeoffs_in_period / months
    if monthly <= 0:
        return float("inf")
    return allowance / monthly


def risk_adjusted_margin(revenue: float, net_chargeoffs: float, begin_receivables: float,
                         end_receivables: float, months: int = 3) -> float:
    avg = _avg(begin_receivables, end_receivables)
    if avg <= 0:
        raise ValueError("Average receivables must be positive")
    return (revenue - net_chargeoffs) / avg * (12.0 / months)


def cumulative_net_loss(monthly_net_losses: Sequence[float], original_pool_balance: float) -> list[float]:
    """CNL curve: running sum of net losses / original pool balance, one point per month."""
    if original_pool_balance <= 0:
        raise ValueError("Original pool balance must be positive")
    out, running = [], 0.0
    for loss in monthly_net_losses:
        running += loss
        out.append(running / original_pool_balance)
    return out


def monthly_payment_rate(collections: float, begin_receivables: float) -> float:
    if begin_receivables <= 0:
        raise ValueError("Receivables must be positive")
    return collections / begin_receivables


def excess_spread(portfolio_yield: float, chargeoff_rate: float, investor_coupon: float,
                  servicing_fee: float = 0.02) -> float:
    """All inputs annualized decimals (0.20 = 20%)."""
    return portfolio_yield - chargeoff_rate - investor_coupon - servicing_fee
