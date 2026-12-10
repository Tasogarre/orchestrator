---
name: orchestrator
description: >-
  Choose a single owner, a lower-cost worker or a fresh finisher for a task.
  Use for cost-sensitive model routing, planning, delegation, parallel research
  and verified delivery in Codex, Claude Code, Antigravity, T3 Code or OpenClaw.
---

# Orchestrator

The current capable session owns the user's intent, permissions, budget and final decision. Choose the least expensive route that can meet the acceptance contract. Include the cost of finding out, handing over, checking and repairing. Respect deadlines and explicit requirements for independent judgement.

## Choose the route

1. **Define done.** Name the public entry point, the observable result, one behaviour existing users rely on and a relevant failure path. For a non-code task, name the deliverable, authoritative evidence and how a reviewer can spot a wrong answer. Resolve missing authority or consequential ambiguity with the user.
2. **Price staying here first.** Implement directly when the current session has the context, the task is short or tightly coupled, verification needs judgement, or another context is unlikely to repay its setup. Keep consequential planning with the capable owner. Make the routing choice inline. Never launch another model solely to choose a model.
3. **Consider one cheaper owner.** Delegate a coherent unit when the task is clear, the host supports its model, effort and access, and the handoff plus all required checks and repairs are plausibly cheaper. Factor in cached context and any required independent review on *both* routes. With incomplete evidence, retain the current capable owner. On a native planner/executor host, check which pair and effort are active before adding a handoff.
4. **Decide how the work earns acceptance.** A deterministic check can replace optional model review only when it exercises the user-facing behaviour, accepts a known-correct result and rejects a plausible, consequential fault. When the requested change fixes a known failure, first show that the check fails on the unchanged starter for the expected reason. For each material risk, include a test that can distinguish the correct outcome from that specific fault. Cover compatibility and failure paths. Use fresh inputs or a separate oracle where possible. If the check is weak, fails or leaves a material judgement unresolved, use one fresh capable finisher with permission to repair. Name who will run a required independent review. If the caller or harness will supply a fresh finisher after submission, hand it the actual work and record its result once. If the review belongs to you, dispatch it once.
5. **Accept and account.** Inspect the actual submission, compare it with the starter, run acceptance on the final tree and report what passed. Count failed stages, retained parent work, transfer, finishing and retries. Disclose missing receipts or uncertain identity. If no supported route satisfies the contract, report the outstanding requirement.

### Choose a model the host can actually run

| Job | Codex | Claude Code |
| --- | --- | --- |
| Bounded implementation with an established acceptance check | GPT-6 Luna at Max is the first cheap candidate for the measured task class | Haiku 5.5 Medium is a candidate for narrow, testable work |
| Another single owner | GPT-6.1 Terra High is an option when its capability is relevant and the job justifies the cost | Sonnet 5.5 High for broader implementation and repair |
| Capable current owner or fresh finisher | GPT-6.2 Sol High, or the already capable parent for direct work | Sonnet 5.5 High, or Opus 5.5 High when the task needs architectural or cross-cutting judgement |

Choose one viable route. Never send the same task through every tier to find the cheapest model. Do not infer that Terra is needed between Luna and Sol. Keep Astra or Opus in the current session when the task needs their judgement. A family name, alias or fast parent session does not establish the child's model, effort or speed. For controlled comparisons, pin Standard speed explicitly and set identical finishing obligations on both arms. For Claude coding tasks like the [nine-task study](references/claude-subscription-study.md), choose Sonnet High with the required checks and finishing when every delivery must pass. It delivered 27/27 at the lowest estimated cost among routes that passed all 27. Haiku Medium delivered all 18 bounded transformations and eight of nine repository changes after finishing. Consider it first for comparable bounded work with a qualified check.

For static charts, tables and calendars like the [tested screenshot panel](references/subscription-study.md), price Luna first when accuracy and cost lead. Terra High is a faster alternative to Luna on that panel. Verify actions separately before using static-image results to route interactive computer work.

## Dispatch and finish

Give the owner the goal, owned paths, visible contract, permitted submission tool, checks and stop condition. Send only the context it needs. An exported directory can be writable without Git history. When the task authorises edits and the workspace is freshly exported or its write boundary is uncertain, give the worker a concrete first action through the authorised submission tool. Have it create a temporary file in the owned directory, write a value, read it back and remove it. Record success or the actual error before implementation. Respect a genuine denial.

Use one writer per coherent unit. Stop that writer before a fresh finisher starts. Give the finisher the contract and actual diff, scoped write access, and the instruction to preserve correct behaviour and repair demonstrated defects. Rerun acceptance after repairs. If two attempts fail the same check, diagnose the shared assumption before spending more.

Parallel readers can inspect independent questions when the user and host permit it. Parallel writers need disjoint behaviour as well as disjoint paths, isolated workspaces, a common base and enough benefit to cover integration. A shared schema, lockfile or runtime usually calls for one owner. Workers must not recursively hire more agents.

## Authority and receipts

Prefer a native mechanism that exposes the required model, effort, context and workspace boundary. Check its schema or CLI help before dispatch. Use the [Codex runner and model routes](references/routing.md) or [Claude and other host adapters](references/hosts.md) when applicable. Unsupported identity, permissions or isolation are reasons to stay with a supported owner. A worktree separates changes. Sensitive or blind evaluations also need an enforced file and tool boundary.

Delegation grants no new authority to spend, publish, push, deploy, delete, access secrets or send data to another provider. Keep subscription-only work on the confirmed subscription with sufficient included allowance. Stop at a quota, billing or identity change. Create VMs or containers only when the task warrants and authorises them. Retain the evidence, then clean up resources created for that task.

Record the chosen route and reason, model/effort/speed requested and observed, actual contribution, checks, repairs, elapsed time and known usage. Use the actual diff to establish whether the worker changed a file. Report a quota estimate as an estimate. Cached input and reasoning output are subsets of their respective totals.

[Evidence and limits](references/evaluation.md) · [Offline acceptance checks](references/acceptance-test.md) · [Claude 5.5 confirmation protocol](references/claude-confirmation.md)
