# Harness adapters

This is a portable instruction skill, not a router daemon, universal agent API,
or model-profile installer. Installation makes the doctrine available; the host
model must apply it while the skill is active. Native model selection and
permission enforcement vary by harness and account.

## Codex

Install as a directory containing SKILL.md under `$HOME/.agents/skills`, or
the repository's `.agents/skills`. Invoke `$orchestrator` in the task prompt.
Use the actual exposed agent tool for supported native model overrides. Do not
guess effort or isolation arguments. The bundled CLI helper is a fallback when
the native tool cannot express the route; it does not alter global settings.

Updating the skill does not update a Codex `--profile` entry. A profile chooses
configuration; the skill chooses task ownership within that configuration.
Do not add or change a global profile as an implicit installation step.

On supported macOS hosts the [reviewed commands](routing.md#what-the-reviewed-commands-do) can select a model before launch for four independent Python modules or a [diagnosis from supplied files](routing.md#running-a-reviewed-diagnosis). The host controls scope, budget and the existing review booking. Use Sol High for diagnosis by default. Only the host can pass `--triage` with `--verified-source` for a preliminary report where the exact location is optional. The host requests structured output on Luna’s first turn and checks every submission. A model already running in a chat does not change automatically.

## Claude Code

Install under `$HOME/.claude/skills/orchestrator` or
`.claude/skills/orchestrator`, then invoke `/orchestrator`.
The [session agent definitions](../agents/claude-5.5.json) pin Haiku 5.5 Medium for bounded work, Sonnet 5.5 High for implementation or repair, and Opus 5.5 High for a capable independent finish. From an existing project directory, start a session with the installed definitions:

```bash
claude --model claude-opus-5-5 --effort high \
  --agents "$(cat "$HOME/.claude/skills/orchestrator/agents/claude-5.5.json")"
```

The interactive CLI takes the JSON contents as one argument. Use a compatible version with `--agents` support. Invoke `/orchestrator` with the task, and ask the parent to use the named agent without an overriding model alias. Definitions apply to this session. Sonnet can implement directly when it has the context. For consequential planning and final acceptance, use the Opus High owner. In a native Claude handoff, put the actual review assignment in the task message sent to the parent or named agent. For a scheduled harness review, use the [tested sentence](duplicate-review-study.md). The worker tools allow local verification and scoped edits under the existing permission policy. For blind tests, expose only the guest case tool through the verified test transport.

An organisation allowlist, environment effort override, fallback or Fast setting can change actual execution. Check the effective route in the host and its receipts. For a subscription-only run, confirm an included login and available allowance with overage disabled. Refuse an unverified billing route. [Subagent definitions](https://code.claude.com/docs/en/sub-agents) · [Model configuration](https://code.claude.com/docs/en/model-config) · [Frozen Claude test](claude-confirmation.md)

## OpenClaw

Install through OpenClaw's skills mechanism or in its configured skill directory.
Use its available agent/delegation tools and configured allowlists. A model ID
alone does not establish a callable agent, access to credentials, or permission
to spawn a child. Respect the host's existing provider and routing authority.
When the exact required lower-cost/finisher route is unavailable, stay direct.

## Antigravity and T3 Code

Install under `$HOME/.agents/skills/orchestrator` and expose `$HOME/.agents/skills`
through Antigravity's `skills.json` (both standalone `~/.gemini/config/skills.json`
and T3 Code's Antigravity provider config when active).

Inspect the active mode and the effective planner, executor and thinking levels. Antigravity can pair a planner and executor in one conversation. Depending on plan, planners include Gemini 4 Neon, Gemini 4 Carbon and Claude Opus 5.5. Executors include Gemini 4 Hydrogen, Gemini 4 Neon and Claude Sonnet 5.5. Check the actual choices in the model picker or with `agy models`. Configure per-role effort within the Orchestrator picker. With Neon on both sides at equal effort, it runs directly. For a genuine built-in pair, let it handle one coherent unit. Apply the ordinary ownership rules in single-model mode. Separate research or disjoint implementation can still warrant an explicitly authorised child. [Google model guidance](https://antigravity.google/docs/models/)

T3 Code can route across providers and isolate worktrees when its exposed delegation schema supports them. Use the exact catalogue identifiers, follow the returned handoff instructions and account for all child stages.

For all hosts, a new user or machine needs the relevant CLI/harness, model access
and credentials established separately. No credentials, personal workspace
paths, custom agent identities or user-specific config are bundled here.

Official installation references:

- [Codex skills](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Antigravity skills](https://antigravity.google/docs/skills.md)
- [OpenClaw skills](https://docs.openclaw.ai/tools/skills)
