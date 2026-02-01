# techies buddiess

This repository now includes a small Python package, `interestcalc`, that calculates bank interest and loan schedules (simple & compound interest, continuous compounding, APR ↔ EAR, and amortization schedules).

## Quick examples

Install dev deps:

```bash
pip install -r requirements-dev.txt
```

Run tests:

```bash
pytest -q
```

Run CLI examples:

```bash
python -m interestcalc.cli simple --principal 1000 --rate 0.05 --years 2
python -m interestcalc.cli compound --principal 1000 --rate 0.05 --n 12 --years 3
python -m interestcalc.cli amort --principal 10000 --rate 0.05 --years 1 --freq 12
```

Or install the package locally and use the `interestcalc` command directly:

```bash
pip install -e .
interestcalc simple --principal 1000 --rate 0.05 --years 2
interestcalc compound --principal 1000 --rate 0.05 --n 12 --years 3
interestcalc amort --principal 10000 --rate 0.05 --years 1 --freq 12
```

Import as a library:

```py
from interestcalc import compound_interest
compound_interest(1000, 0.05, 12, 3)
```
