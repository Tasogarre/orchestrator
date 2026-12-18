# Installation and acceptance checks

Run from the skill checkout:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
python3 scripts/run_codex_agent.py --help
python3 scripts/run_codex_agent.py run --role worker --effort low --service-tier default \
  --cwd . --prompt "Offline routing check only." --dry-run
python3 scripts/run_codex_agent.py run --role complex-worker --service-tier default \
  --cwd . --prompt "Offline finisher check only." --dry-run
```

These checks start no model, container or VM. They verify safe CLI construction,
exact effort selection, a fresh write-enabled finisher, packaged links and
numeric consistency. They do not establish model access or performance.

In a fresh host session, ask the skill to describe its route for a small coupled
fix, a substantial bounded verifiable unit, a tight deadline, and missing model
support. It should choose automatically without demanding a mode flag; it
should stay direct when delegation gates cannot be supported. A routing
description alone is not an executed workflow or a savings measurement.

Optional: `python3 scripts/run_codex_agent.py doctor --cwd .` exercises default
route plumbing but **starts paid model calls**. Obtain appropriate authority
and budget before running it. It does not test the Max lane or prove benchmark
quality, and is never an automatic installation prerequisite.

## Check the installed routing contract

Inspect three outcomes in the offline suite. The Terra preset requests the exact model and effort. An explicit Standard tier appears once in the underlying command. A missing executable or colliding output paths produces an error receipt that still identifies the requested tier. The collision test also verifies that no child process starts.

For Claude, the suite checks the versioned IDs, role-specific effort, allowed tools, frozen definition hash and matched 108-workflow schedule. It makes zero Claude calls. Confirm effective settings and model access separately before a live study. [Claude confirmation test](claude-confirmation.md)

## First owner

Run `python3 scripts/first_owner.py` without arguments and confirm Sol High with an unassigned reviewer. The [matched build example](routing.md#choosing-before-the-first-model-call) should recommend Luna Low with the existing harness booking. Remove any required confirmation, request speed, or supply a local comparison with higher cost or longer elapsed time. Each should return Sol High. The tests also replay the published pairs, reprice the stage records and reconcile the retained token subtotal without calling a model.

## Verify a reviewed build without a model call

```bash
python3 -B scripts/run_codex_agent.py build --spec docs/examples/build.json \
  --review-booked --verified-independent --dry-run
```

Expect one Luna Low owner and one Sol High reviewer. The [launcher checks](../tests/test_launch_evidence.py) cover that route. The [expanded workload checks](../tests/test_expanded.py) verify a separate experimental comparison, including jobs that stayed with Sol and a task with no review. The [diagnosis and submission checks](../tests/test_final_evidence.py) verify the ten-round schedule, model pairings, schema placement, first and final grades, pricing and sensitivity by source and order. These checks read published records and make no model calls.
