__version__ = "0.1.0"

from .core import (
    simple_interest,
    compound_interest,
    continuous_compound,
    effective_rate,
    apr_from_effective,
    loan_payment,
    amortization_schedule,
)

__all__ = [
    "simple_interest",
    "compound_interest",
    "continuous_compound",
    "effective_rate",
    "apr_from_effective",
    "loan_payment",
    "amortization_schedule",
]