"""Simple CLI for interest calculations."""
import argparse
import json
from .core import (
    simple_interest,
    compound_interest,
    continuous_compound,
    effective_rate,
    apr_from_effective,
    amortization_schedule,
)


def _print(d):
    print(json.dumps(d, indent=2))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="interestcalc", description="Interest calculator")
    sub = parser.add_subparsers(dest="command")

    p_simple = sub.add_parser("simple", help="Simple interest")
    p_simple.add_argument("--principal", type=float, required=True)
    p_simple.add_argument("--rate", type=float, required=True, help="annual rate as decimal, e.g., 0.05")
    p_simple.add_argument("--years", type=float, required=True)

    p_comp = sub.add_parser("compound", help="Compound interest")
    p_comp.add_argument("--principal", type=float, required=True)
    p_comp.add_argument("--rate", type=float, required=True)
    p_comp.add_argument("--n", type=int, default=12)
    p_comp.add_argument("--years", type=float, required=True)

    p_cont = sub.add_parser("continuous", help="Continuous compounding")
    p_cont.add_argument("--principal", type=float, required=True)
    p_cont.add_argument("--rate", type=float, required=True)
    p_cont.add_argument("--years", type=float, required=True)

    p_ear = sub.add_parser("ear", help="Convert APR to EAR")
    p_ear.add_argument("--apr", type=float, required=True)
    p_ear.add_argument("--n", type=int, default=12)

    p_apr = sub.add_parser("apr", help="Convert EAR to APR")
    p_apr.add_argument("--ear", type=float, required=True)
    p_apr.add_argument("--n", type=int, default=12)

    p_am = sub.add_parser("amort", help="Amortization schedule")
    p_am.add_argument("--principal", type=float, required=True)
    p_am.add_argument("--rate", type=float, required=True)
    p_am.add_argument("--years", type=float, required=True)
    p_am.add_argument("--freq", type=int, default=12)

    args = parser.parse_args(argv)
    if args.command == "simple":
        amt = simple_interest(args.principal, args.rate, args.years)
        _print({"final_amount": amt})
    elif args.command == "compound":
        amt = compound_interest(args.principal, args.rate, args.n, args.years)
        _print({"final_amount": amt})
    elif args.command == "continuous":
        amt = continuous_compound(args.principal, args.rate, args.years)
        _print({"final_amount": amt})
    elif args.command == "ear":
        ear = effective_rate(args.apr, args.n)
        _print({"ear": ear})
    elif args.command == "apr":
        apr = apr_from_effective(args.ear, args.n)
        _print({"apr": apr})
    elif args.command == "amort":
        payment, schedule = amortization_schedule(args.principal, args.rate, args.years, args.freq)
        _print({"payment": payment, "schedule": schedule})
    else:
        parser.print_help()


if __name__ == "__main__":
    main()