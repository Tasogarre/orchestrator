"""Offline recommendation for a new Codex job. No launch or review booking."""
import argparse
from decimal import Decimal
import json
import re


def amount(value):
    if not re.fullmatch(r"[0-9]{1,12}(?:[.][0-9]{1,9})?", value):
        raise argparse.ArgumentTypeError("expected a non-negative decimal, up to 9 decimal places")
    return Decimal(value)


def positive(value):
    number = amount(value)
    if not number:
        raise argparse.ArgumentTypeError("expected a positive estimate")
    return number


def assess_forecast(forecast, batch):
    if not forecast:
        return "missing comparable cost and time estimates", 0
    direct_cost, routed_cost, direct, routed = forecast
    total, reserved = batch or (direct, 0)
    if total < direct:
        return "batch must include the current job", 0
    if routed_cost * 5 > direct_cost * 4:
        return "expected saving below 20%", 0
    extra = max(0, routed - direct)
    if extra > max(15, direct / 2):
        return "individual time limit exceeded", 0
    if (reserved + extra) * 4 > total:
        return "batch time limit exceeded", 0
    return None, extra


def choose(args):
    requirements = (
        (args.work == "independent-build", "work is coupled, a review or unclassified"),
        (args.priority == "cost", "speed takes priority"),
        (args.settled, "implementation boundaries are not confirmed"),
        (args.checks, "observable acceptance checks are not confirmed"),
        (args.luna_ready, "Luna Max access and isolation are not confirmed"),
        (args.sol_finish_booked, "no confirmed independent Sol High finish"),
    )
    reason = next((why for ok, why in requirements if not ok), None)
    extra = 0
    if reason is None:
        reason, extra = assess_forecast(args.forecast, args.batch_seconds)
    plan = {
        "model": "gpt-6.2-sol" if reason else "gpt-6-luna",
        "effort": "high" if reason else "max",
        "review_owner": "harness" if args.sol_finish_booked else None,
        "reason": reason or "one bounded owner with an existing Sol finish",
    }

    if args.batch_seconds:
        reserved = args.batch_seconds[1] + extra
        plan["next_reserved_seconds"] = format(reserved, "f")
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--work", choices=["independent-build", "coupled", "review"])
    parser.add_argument("--priority", choices=["cost", "speed"], default="cost",
                        help="Prefer lower cost by default. Use speed for urgent work.")
    parser.add_argument("--settled", action="store_true", help="Scope and shared decisions are settled")
    parser.add_argument("--checks", action="store_true", help="Behaviour and failure checks are available")
    parser.add_argument("--luna-ready", action="store_true", help="Luna Max is authorised, supported and isolated")
    parser.add_argument("--sol-finish-booked", action="store_true", help="Harness will run one fresh Sol High review with repair access")
    parser.add_argument("--forecast", type=positive, nargs=4,
                        metavar=("SOL_COST", "LUNA_COST", "SOL_SECONDS", "LUNA_SECONDS"),
                        help="All-in estimates including checks, repairs and the same finish")
    parser.add_argument("--batch-seconds", type=amount, nargs=2, metavar=("DIRECT_TOTAL", "RESERVED_EXTRA"),
                        help="Serial total including this job and extra time already committed for other jobs")
    print(json.dumps(choose(parser.parse_args())))


if __name__ == "__main__":
    main()
