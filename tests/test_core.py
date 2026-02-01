import math
import pytest
from interestcalc import (
    simple_interest,
    compound_interest,
    continuous_compound,
    effective_rate,
    apr_from_effective,
    loan_payment,
    amortization_schedule,
)


def test_simple_interest():
    assert simple_interest(1000, 0.05, 2) == 1100


def test_compound_interest():
    val = compound_interest(1000, 0.05, 2, 3)
    assert pytest.approx(val, rel=1e-9) == 1000 * (1 + 0.05 / 2) ** 6


def test_continuous_compound():
    val = continuous_compound(1000, 0.05, 3)
    assert pytest.approx(val, rel=1e-9) == 1000 * math.exp(0.05 * 3)


def test_effective_and_apr():
    apr = 0.12
    ear = effective_rate(apr, 12)
    apr_back = apr_from_effective(ear, 12)
    assert pytest.approx(apr, rel=1e-9) == apr_back


def test_loan_and_amortization():
    principal = 10000
    rate = 0.05
    years = 1
    payment = loan_payment(principal, rate, years, 12)
    p, schedule = amortization_schedule(principal, rate, years, 12)
    assert pytest.approx(payment, rel=1e-9) == p
    # final balance should be (near) 0
    assert abs(schedule[-1]["balance"]) < 1e-6
    # sum of principal payments is principal
    total_principal = sum(s["principal"] for s in schedule)
    assert pytest.approx(total_principal, rel=1e-6) == principal