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

- **Stay direct** for urgent, coupled, context-heavy or judgement work, reviews and uncertain cases. Check the active planner and executor before adding a handoff.
- **Cost-first GPT build.** Require independent modules, settled decisions, bounded scope, behavioural checks, authorised isolated Luna Max access and a fresh Sol High finish with repair rights already booked. If these conditions and the forecasts below pass, choose **one GPT-6 Luna Max owner for the whole build**. Give it all units together. Before launch a host can use [first_owner.py](scripts/first_owner.py) with [explicit job facts](references/routing.md). In a running session account for remaining parent work, transfer and cached context. Stay direct if the saving or equivalent quality is uncertain. Never add a reviewer to qualify. An assigned owner implements directly and cannot delegate again.
- **Other routes.** For Claude, visual tasks, alternative models or handoff examples consult [model choices](references/handoff.md). Parallel readers need independent questions. Parallel writers additionally need disjoint behaviour and paths, isolated workspaces, a common base and enough benefit to cover integration. Workers cannot hire others.

## Check cost and time before handing off

Use recent comparable end-to-end estimates for both routes including the same review. Keep slow runs, rejected submissions and full repairs in the estimate. After an overrun, reforecast before routing again. For repeated overruns use the higher of the mean route time and the direct mean plus the median paired delay. Without reliable comparable evidence stay direct. Require at least 20% expected savings. Allow at most 15 extra seconds when direct work takes up to 30 seconds, otherwise 50% extra. Also keep the whole committed serial workload within 25% of its direct time. Carry the selector’s reservation forward in serial order. Never borrow from unconfirmed work or speculative speedups. A standalone job is its own workload. Charge overruns against the remaining budget. Never interrupt a required finish to meet the target. Aim for 15–25% overall savings. These are forecast limits, not runtime guarantees.

## Deliver and verify

1. Check the host schema or CLI help. Confirm model, effort, access, isolation and allowance before dispatch. Require a complete submission in the requested format and validate it against the agreed schema. Give the owner only the goal, scope, contract, submission method, checks and stop condition. For authorised edits in a new export or uncertain workspace, first create, write, read and remove a temporary file in scope. Record success or the error and respect denial.
2. Name who books review in every actual outgoing task. Resolve unknown ownership first. Stop the writer before review. Give the single assigned finisher the real submission, diff, contract and scoped repair rights. Wait for any required review and record its result once.
3. Only replace optional review with checks that pass a correct result and reject realistic faults for each material risk, including compatibility and failure paths. For a known bug show the expected failure on the starter. Use fresh inputs or independent oracles where possible. If evidence is weak, fails or leaves judgement open, use one fresh capable finisher. Inspect changes and rerun acceptance on the final tree. Diagnose repeated failures before retrying.
4. Report the route and why, actual contribution, requested and observed model, effort and speed, checks, repairs, time and usage including parent, failures, transfers, finishing and retries. Disclose missing receipts. Cached input and reasoning are subsets. Keep acceptance pending on unmet requirements.

Delegation grants no new permissions, spend, publication, deletion, secret access or provider transfers. Keep subscription work within confirmed included allowance. Stop on quota, billing or identity changes. Worktrees separate writes. Blind or sensitive jobs require enforced read and tool boundaries. Only create authorised, necessary resources. Preserve evidence and clean up.

[Codex](references/routing.md) · [Other hosts](references/hosts.md) · [Evidence](references/evaluation.md) · [Offline checks](references/acceptance-test.md) · [Claude protocol](references/claude-confirmation.md)
