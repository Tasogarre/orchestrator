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

- **Stay direct** for repository repairs, urgent, coupled, context-heavy or judgement work, reviews and uncertain cases. Check the active planner and executor before adding a handoff.
- **Use one GPT-6 Luna Low implementer** for a fresh, cost-sensitive build that matches the [paired tests](docs/testing.md). The tests covered four small, independent Python list transformations with fixed interfaces, no repository exploration and executable checks for success and failure. Require the host to enforce data-only submissions with no model access to tools, the project or the network. Require authorised Standard execution and one fresh GPT-6.2 Sol High review with repair rights already booked. Give one owner all four modules. Never add review to qualify. For a new job the host can use the [offline selector](references/routing.md#choosing-before-the-first-model-call). The assigned implementer must work directly.
- **Before launching a matched build**, use the [reviewed build command](references/routing.md#running-a-reviewed-build) on a supported Codex host. Validate scope and the existing review booking outside the job data. The command selects, launches, checks and reviews once. Keep the returned files as data until accepted. Do not start a routing parent or duplicate the review.
- **Other routes.** For Claude, visual tasks, alternative models or handoff examples consult [model choices](references/handoff.md). Parallel readers need independent questions. Parallel writers additionally need disjoint behaviour and paths, isolated workspaces, a common base and enough benefit to cover integration. Workers cannot hire others.

## Compare complete deliveries

Use matched results for the actual model, effort, task and review obligation. Count coordination, context transfer, checks, failures, repairs and finishing on both sides. Prefer the cheaper route when it meets the same acceptance checks and the measured total time is no longer. Local evidence of higher cost, extra delay or weaker quality overrides the published example. If a user explicitly accepts a longer wait, report the measured trade-off and respect their deadline. Never infer a time allowance, promise a percentage saving or interrupt a required finish.

Stay direct when the comparison is missing or uncertain. A warm session that already understands the project differs from the fresh sessions tested. Recheck the comparison after an overrun or a change of model, task shape or review obligation.

## Deliver and verify

1. Check the host schema or CLI help. Confirm model, effort, access, isolation and allowance before dispatch. Require a complete submission in the requested format and validate it against the agreed schema. Give the owner only the goal, scope, contract, submission method, checks and stop condition. For authorised edits in a new export or uncertain workspace, first create, write, read and remove a temporary file in scope. Record success or the error and respect denial.
2. Name who books review in every actual outgoing task. Resolve unknown ownership first. Stop the writer before review. Give the single assigned finisher the real submission, diff, contract and scoped repair rights. Wait for any required review and record its result once.
3. Only replace optional review with checks that pass a correct result and reject realistic faults for each material risk, including compatibility and failure paths. For a known bug show the expected failure on the starter. Use fresh inputs or independent oracles where possible. If evidence is weak, fails or leaves judgement open, use one fresh capable finisher. Inspect changes and rerun acceptance on the final tree. Diagnose repeated failures before retrying.
4. Report the route and why, actual contribution, requested and observed model, effort and speed, checks, repairs, time and usage including parent, failures, transfers, finishing and retries. Disclose missing receipts. Cached input and reasoning are subsets. Keep acceptance pending on unmet requirements.

Delegation grants no new permissions, spend, publication, deletion, secret access or provider transfers. Keep subscription work within confirmed included allowance. Stop on quota, billing or identity changes. Worktrees separate writes. Blind or sensitive jobs require enforced read and tool boundaries. Only create authorised, necessary resources. Preserve evidence and clean up.

[Codex](references/routing.md) · [Other hosts](references/hosts.md) · [Evidence](docs/testing.md) · [Diagnosis and submission tests](docs/final.md) · [Offline checks](references/acceptance-test.md) · [Claude protocol](references/claude-confirmation.md)
