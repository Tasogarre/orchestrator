"""Shared host authority and strict JSON contracts for reviewed jobs."""
from argparse import ArgumentTypeError, Namespace
import json
import os
from pathlib import Path

from first_owner import LUNA, SOL, amount, choose, positive


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def load_spec(path, fields):
    job = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)
    if (not isinstance(job, dict) or set(job) != {"priority", *fields}
            or job["priority"] not in ("cost", "speed")):
        raise ValueError("expected a cost or speed priority and exactly " + ", ".join(fields))
    return job


def object_schema(properties):
    return dict(type="object", properties=properties, required=list(properties), additionalProperties=False)


def plan(args, job, work="independent-build"):
    if not args.review_booked:
        raise ValueError("this command needs an existing independent review booking")
    if (os.getenv("CODEX_ORCHESTRATOR_SOL_MODEL", SOL["model"]) != SOL["model"]
            or os.getenv("CODEX_ORCHESTRATOR_LUNA_MODEL", LUNA["model"]) != LUNA["model"]):
        raise ValueError("custom models need a separately verified route")
    delay = getattr(args, "max_extra_seconds", None)
    try:
        forecast = [positive(x) for x in args.forecast] if args.forecast else None
        allowance = amount(delay) if delay is not None else None
    except ArgumentTypeError as exc:
        raise ValueError(str(exc)) from exc
    owner = choose(Namespace(
        work=work, priority=job["priority"], settled=not args.direct, checks=True,
        verified_source=work == "diagnosis" and args.verified_source,
        triage=getattr(args, "triage", False),
        matches_panel=work == "independent-build" and args.verified_independent, luna_ready=True,
        sol_finish_booked=True, forecast=forecast, batch_seconds=None,
        max_extra_seconds=allowance))
    if args.direct:
        owner["reason"] = "direct Sol requested"
    return {"owner": owner, "review": SOL.copy(), "service_tier": "default",
            "owner_schema": owner["model"] == LUNA["model"]}
