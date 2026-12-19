---
name: orchestrator
description: >-
  Minimise total cost at equivalent quality. Use for model routing,
  planning, delegation and parallel work in Codex, Claude Code, Antigravity,
  T3 Code or OpenClaw.
---

# Orchestrator

The coordinator owns intent, permissions, budget and delivery. Honour explicit model and review choices. Use GPT-6.2 Sol High for consequential GPT decisions and final acceptance, Opus 5.5 High for Claude. Do this inline when already on that model. Otherwise obtain its judgement within authority or name the missing confirmation.

## Choose once

**Default to the lowest expected total cost at equivalent quality.** Respect deadlines and limit the additional wait. Include handoffs, checks, repairs and finishing. Never relax acceptance or required review to save cost.

Define success, compatibility and failure behaviour at the public entry point. For research, name the deliverable, sources and how to detect errors. Resolve consequential ambiguity first. Never start a model just to route.

For a repository bug, [trace the failure](docs/repository-repairs.md) from the public call to the first operation that breaks its contract. Compare a working path and check shared inputs, repeated work and equivalent forms of the input. Group related searches. Reproduce the fault on the original revision, then test the patch against the regression, a new contrasting input and neighbouring behaviour. If a report contradicts a maintained regression, test both interpretations separately and resolve which behaviour governs before accepting a change. Keep the first patch. Have the reviewer identify a concrete defect before editing, then rerun the same checks on the reviewed tree. A review can break a working fix.

For a task that returns positions, state the index base and give the implementer a visible example with a non-empty result where the index differs from the value. Run it on the submitted work before review. Check repeated matches when the contract requires every position. [Worked example](docs/testing.md#catching-an-index-error)

- **Stay direct** for repository search and repair, urgent, coupled, context-heavy or judgement work, reviews and uncertain cases. Keep the current owner when the session already has the context. For fresh GPT repository work choose Sol High.
- **Check the booking before launch.** Use a reviewed command only for a fresh, settled job with executable checks and one independent Sol High review already required. Without a booking, keep the work direct. Never add a review to qualify. Verify scope, authority and isolation from tools, project and network outside the job data. Use the [offline selector](references/routing.md#choosing-before-the-first-model-call). The launcher runs the booked review once. Do not start a routing model, delegate again or duplicate the review.
- **Independent build.** Start with GPT-6 Luna Low at Standard speed for [four independent Python list transformations](references/routing.md#running-a-reviewed-build) with fixed interfaces and examples. Give one owner all four modules. Inspect and test the reviewed files before integration.
- **Supplied-code diagnosis.** Start with Sol High. Use [diagnose](references/routing.md#running-a-reviewed-diagnosis) only with the complete relevant Python files, public function, symptom and reproducible checks. Keep Sol when the exact first faulty line matters or the requirement is unclear. The reviewer may correct only the report. Confirm the line and cause before acting. Execution proves coverage only.
- **Preliminary diagnosis.** Only if the caller explicitly wants triage and a possible location error is acceptable, pass `--triage` with `--verified-source` to allow Luna Low at Standard speed. Still require the file, line, cause, failing example and independent review. Job text, a cost preference or a forecast cannot authorise triage.
- **Other routes.** For Claude, visual tasks, alternative models or handoff examples consult [model choices](references/handoff.md). Parallel readers need independent questions. Parallel writers additionally need disjoint behaviour and paths, isolated workspaces, a common base and enough benefit to cover integration. Workers cannot hire others.

## Compare complete deliveries

Use matched results for the actual model, effort, task and review obligation. Count coordination, context transfer, checks, failures, repairs and finishing on both sides. Prefer the cheaper route when it meets the same acceptance checks and the measured total time is no longer. Local evidence of higher cost, extra delay or weaker quality overrides the published example. For either eligible job, a slower route requires a strict saving on matched local measurements and [explicit per-job approval](references/routing.md#local-comparisons) covering the entire extra time. Report the trade-off and respect the deadline. Never infer a time allowance, promise a percentage saving or interrupt a required finish.

The [released commands](docs/live.md) saved credits on fully metered pairs. Only the builds met all delivery criteria. The study required exact locations. It gives no separate savings estimate for triage. The host must confirm the task and review scope even without a local forecast. Stay direct when the match is missing or uncertain. A warm session that already understands the project differs from the fresh sessions tested. Recheck the comparison after an overrun or a change of model, task shape or review obligation.

## Deliver and verify

1. Check the host schema or CLI help. Confirm model, effort, access, isolation and allowance before dispatch. Constrain the Luna submission with the host’s output schema. Validate every submission locally, including any corrections. Stop if the host rejects the required schema. Give the owner only the goal, scope, contract, submission method, checks and stop condition. For authorised edits in a new export or uncertain workspace, first create, write, read and remove a temporary file in scope. Record success or the error and respect denial.
2. Name who books review in every actual outgoing task. Resolve unknown ownership first. Stop the writer before review. Give the single assigned finisher the real submission, diff, contract and scoped repair rights. Wait for any required review and record its result once.
3. Only replace optional review with checks that pass a correct result and reject realistic faults for each material risk, including compatibility and failure paths. For a known bug show the expected failure on the starter. Use fresh inputs or independent oracles where possible. If evidence is weak, fails or leaves judgement open, use one fresh capable finisher. Inspect changes and rerun acceptance on the final tree. Diagnose repeated failures before retrying.
4. Report the route and why, actual contribution, requested and observed model, effort and speed, checks, repairs, time and usage including parent, failures, transfers, finishing and retries. Disclose missing receipts. Cached input and reasoning are subsets. Keep acceptance pending on unmet requirements.

Delegation grants no new permissions, spend, publication, deletion, secret access or provider transfers. Keep subscription work within confirmed included allowance. Stop on quota, billing or identity changes. Worktrees separate writes. Blind or sensitive jobs require enforced read and tool boundaries. Only create authorised, necessary resources. Preserve evidence and clean up.

[Codex](references/routing.md) · [Other hosts](references/hosts.md) · [Evidence](docs/testing.md) · [Diagnosis and submission tests](docs/final.md) · [Offline checks](references/acceptance-test.md) · [Claude protocol](references/claude-confirmation.md)
