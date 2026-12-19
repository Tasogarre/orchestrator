"""Offline recommendation for a new Codex job. No launch or review booking."""
import argparse
from decimal import Decimal
import json
import re


SOL = {"model": "gpt-6.2-sol", "effort": "high"}
LUNA = {"model": "gpt-6-luna", "effort": "low"}


def amount(value):
    if not re.fullmatch(r"[0-9]{1,12}(?:[.][0-9]{1,9})?", value):
        raise argparse.ArgumentTypeError("expected a non-negative decimal, up to 9 decimal places")
    return Decimal(value)


def positive(value):
    number = amount(value)
    if not number:
        raise argparse.ArgumentTypeError("expected a positive estimate")
    return number


def local_objection(forecast, batch, max_extra=None):
    """A local comparison can rule out the tested route, never qualify a new one."""
    if not forecast:
        return None
    direct_cost, routed_cost, direct, routed = forecast
    if batch and batch[0] < direct:
        return "batch must include the current job"
    if routed_cost >= direct_cost:
        return "no local cost advantage"
    if routed > direct and (max_extra is None or routed - direct > max_extra):
        return "local evidence predicts a delay outside the authorised time"
    return None


def choose(args):
    diagnosis = args.work == "diagnosis"
    triage = getattr(args, "triage", False)
    if triage and not diagnosis:
        raise ValueError("--triage requires --work diagnosis")
    allowance = getattr(args, "max_extra_seconds", None)
    if allowance is not None and not args.forecast:
        raise ValueError("--max-extra-seconds requires a matched --forecast")
    requirements = (
        (args.work != "repository-repair", "repository repairs require direct diagnosis"),
        (diagnosis or args.work == "independent-build", "work is coupled, a review or unclassified"),
        (args.priority == "cost", "speed takes priority"),
        (args.settled, "implementation boundaries are not confirmed"),
        (args.checks, "observable acceptance checks are not confirmed"),
        (args.verified_source, "supplied Python source and diagnosis scope are not confirmed")
        if diagnosis else (args.matches_panel, "no match to the measured four-module Python builds"),
        (not diagnosis or triage, "diagnosis defaults to Sol for exact fault location"),
        (args.luna_ready, "Luna Low access and isolation are not confirmed"),
        (args.sol_finish_booked, "no confirmed independent Sol High finish"),
    )
    reason = next((why for ok, why in requirements if not ok), None)
    if reason is None:
        reason = local_objection(args.forecast, args.batch_seconds, allowance)
    task = "supplied Python triage" if diagnosis else "independent Python build"
    plan = {
        **(SOL if reason else LUNA),
        "review_owner": "harness" if args.sol_finish_booked else None,
        "reason": reason or f"matched {task} with an existing Sol finish",
    }

    if not reason and args.forecast and args.forecast[3] > args.forecast[2]:
        plan["extra_seconds"] = format(args.forecast[3] - args.forecast[2], "f")
        plan["max_extra_seconds"] = format(allowance, "f")
    if args.batch_seconds:
        plan["next_reserved_seconds"] = format(args.batch_seconds[1], "f")
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--work", choices=["independent-build", "diagnosis", "repository-repair", "coupled", "review"])
    parser.add_argument("--priority", choices=["cost", "speed"], default="cost",
                        help="Prefer lower cost by default. Use speed for urgent work.")
    parser.add_argument("--settled", action="store_true", help="Scope and shared decisions are settled")
    parser.add_argument("--checks", action="store_true", help="Behaviour and failure checks are available")
    parser.add_argument("--verified-source", action="store_true",
                        help="complete supplied Python source, diagnosis only, isolated checks, no repository access")
    parser.add_argument("--triage", action="store_true",
                        help="diagnosis only: a preliminary explanation is useful without an exact fault location")
    parser.add_argument("--matches-panel", action="store_true",
                        help="Four independent Python list transforms, Standard, data only, no tools, project or network access (docs/testing.md)")
    parser.add_argument("--luna-ready", action="store_true", help="Luna Low is authorised, supported and isolated")
    parser.add_argument("--sol-finish-booked", action="store_true", help="Harness will run one fresh Sol High review with repair access")
    parser.add_argument("--forecast", type=positive, nargs=4,
                        metavar=("SOL_COST", "LUNA_COST", "SOL_SECONDS", "LUNA_SECONDS"),
                        help="Optional local comparison including checks, repairs and the same finish")
    parser.add_argument("--max-extra-seconds", type=amount,
                        help="explicitly approved additional time for this job, requires --forecast")
    parser.add_argument("--batch-seconds", type=amount, nargs=2, metavar=("DIRECT_TOTAL", "RESERVED_EXTRA"),
                        help="Legacy serial total and reservation, passed through without borrowing")
    args = parser.parse_args()
    try:
        print(json.dumps(choose(args)))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
