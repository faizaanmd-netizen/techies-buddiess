"""Interest calculation utilities.

Functions:
- simple_interest
- compound_interest
- continuous_compound
- effective_rate
- apr_from_effective
- loan_payment
- amortization_schedule
"""
from math import exp
from typing import List, Dict, Tuple


def simple_interest(principal: float, rate: float, years: float) -> float:
    """Return final amount after simple interest (principal + interest).

    rate is the annual rate expressed as decimal (e.g., 0.05 for 5%).
    """
    if principal < 0 or rate < 0 or years < 0:
        raise ValueError("principal, rate and years must be non-negative")
    return principal * (1 + rate * years)


def compound_interest(principal: float, rate: float, n_per_year: int, years: float) -> float:
    """Return final amount after compound interest.

    n_per_year is the number of compoundings per year (e.g., 12 for monthly).
    """
    if principal < 0 or rate < 0 or n_per_year <= 0 or years < 0:
        raise ValueError("invalid parameters")
    return principal * (1 + rate / n_per_year) ** (n_per_year * years)


def continuous_compound(principal: float, rate: float, years: float) -> float:
    """Return final amount with continuous compounding: P * e^(r*t)."""
    if principal < 0 or rate < 0 or years < 0:
        raise ValueError("invalid parameters")
    return principal * exp(rate * years)


def effective_rate(apr: float, n_per_year: int) -> float:
    """Convert APR to Effective Annual Rate (EAR).

    EAR = (1 + APR/n) ** n - 1
    """
    if apr < 0 or n_per_year <= 0:
        raise ValueError("invalid parameters")
    return (1 + apr / n_per_year) ** n_per_year - 1


def apr_from_effective(ear: float, n_per_year: int) -> float:
    """Convert Effective Annual Rate (EAR) to APR (nominal rate with n compounding periods).

    APR = n * ((1 + EAR) ** (1/n) - 1)
    """
    if ear < -1 or n_per_year <= 0:
        raise ValueError("invalid parameters")
    return n_per_year * ((1 + ear) ** (1 / n_per_year) - 1)


def loan_payment(principal: float, annual_rate: float, years: float, payments_per_year: int = 12) -> float:
    """Return the periodic payment for a typical amortizing loan.

    Uses formula: A = rP / (1 - (1+r)^-N) where r = periodic rate, N = total payments.
    """
    if principal < 0 or annual_rate < 0 or years <= 0 or payments_per_year <= 0:
        raise ValueError("invalid parameters")
    r = annual_rate / payments_per_year
    N = int(round(years * payments_per_year))
    if r == 0:
        return principal / N
    return r * principal / (1 - (1 + r) ** -N)


def amortization_schedule(
    principal: float, annual_rate: float, years: float, payments_per_year: int = 12
) -> Tuple[float, List[Dict]]:
    """Generate an amortization schedule.

    Returns (payment_per_period, schedule) where schedule is a list of dicts with keys:
    - period (1-based index)
    - payment
    - interest
    - principal
    - balance
    """
    if principal < 0 or annual_rate < 0 or years <= 0 or payments_per_year <= 0:
        raise ValueError("invalid parameters")
    payment = loan_payment(principal, annual_rate, years, payments_per_year)
    balance = principal
    r = annual_rate / payments_per_year
    N = int(round(years * payments_per_year))
    schedule: List[Dict] = []

    for period in range(1, N + 1):
        interest = balance * r
        principal_paid = payment - interest
        # Fix potential rounding on last payment
        if principal_paid > balance:
            principal_paid = balance
            payment = interest + principal_paid
        balance = balance - principal_paid
        schedule.append(
            {
                "period": period,
                "payment": round(payment, 10),
                "interest": round(interest, 10),
                "principal": round(principal_paid, 10),
                "balance": round(balance, 10),
            }
        )
    return round(payment, 10), schedule