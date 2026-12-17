"""Offline recommendation for a new Codex job. No launch or review booking."""
import argparse
import json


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
    return {
        "model": "gpt-6.2-sol" if reason else "gpt-6-luna",
        "effort": "high" if reason else "max",
        "review_owner": "harness" if args.sol_finish_booked else None,
        "reason": reason or "one bounded owner with an existing Sol finish",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--work", choices=["independent-build", "coupled", "review"])
    parser.add_argument("--priority", choices=["cost", "speed"], default="cost",
                        help="Prefer lower cost by default. Use speed for urgent work.")
    parser.add_argument("--settled", action="store_true", help="Scope and shared decisions are settled")
    parser.add_argument("--checks", action="store_true", help="Behaviour and failure checks are available")
    parser.add_argument("--luna-ready", action="store_true", help="Luna Max is authorised, supported and isolated")
    parser.add_argument("--sol-finish-booked", action="store_true", help="Harness will run one fresh Sol High review with repair access")
    print(json.dumps(choose(parser.parse_args())))


if __name__ == "__main__":
    main()
