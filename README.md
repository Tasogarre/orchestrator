<p align="center">
  <img src="assets/orchestrator.svg" alt="Orchestrator. Choose an owner and verify the result." width="100%">
</p>

# Orchestrator

**Get a correct result at the lowest cost the task supports.** Orchestrator helps your current AI session decide whether to do the work itself, give it to one cheaper model, or bring in a fresh model to check and repair it. An existing session applies the skill inline. A host that knows the job requirements can also choose the first owner before making a model call.

[How it works](#how-it-works) · [Results](#what-we-measured) · [Install](#install) · [Claude 5.5](#claude-55) · [Research](references/research.md)

## How it works

```mermaid
---
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 18
    padding: 8
---
flowchart LR
    accTitle: How Orchestrator chooses an owner and verifies delivery
    accDescr: Confirm the scope and review owner. Choose one implementer, with lower total cost preferred at equivalent quality. Sol or Opus confirms from the final evidence. A required review or insufficient checks trigger one fresh finisher. Diagnose any remaining failure.
    A["Confirm scope<br/>and review owner"] -->|Stay direct| B["Capable owner<br/>implements"]
    A -->|Eligible build| C["One cheaper owner<br/>implements"]
    B --> D["Inspect work<br/>and run checks"]
    C --> D
    D -->|Checks pass,<br/>review optional| E["Sol or Opus<br/>confirms success"]
    D -->|Review needed| F["One fresh finisher<br/>checks and repairs"]
    F -->|Recheck passes| E
    F -->|Still failing| G["Diagnose the<br/>unmet requirement"]
    classDef accepted fill:#176150,stroke:#125342,color:#ffffff
    classDef blocked fill:#fff0d6,stroke:#a7722f,color:#4c3212
    class E accepted
    class G blocked
```

**Which route should I use?** Prefer lower total cost at equivalent quality within a time budget. For a bounded build with independent parts, settled decisions, behavioural checks, authorised isolated Luna Max access and a fresh Sol High finish already booked, assign the whole build to one Luna owner only if forecasts pass. Require at least 20% expected savings. Allow at most 15 extra seconds for jobs up to 30 seconds, otherwise 50% extra. Also cap the projected increase at 25% across the committed serial workload, including when it is a single job. With no reliable estimates, stay direct. Keep a capable owner for deadlines, shared state, judgement calls or uncertain savings. Every route must pass the same checks. Check the [eligibility rules and offline selector](references/routing.md#choosing-before-the-first-model-call) before launch.

**Who plans and signs off?** GPT-6.2 Sol High for GPT work and Opus 5.5 High for Claude work. When a task needs a plan, that model makes the consequential decisions itself. A cheaper worker can implement the plan and run checks. Sol or Opus confirms success from the actual submission, the final checks and any required review. When it is already the parent, that confirmation happens in the same session. Use a fresh finisher when independent review is required or the checks leave a material question open.

**Put the reviewer in the task prompt.** If your harness has already booked Opus, give the parent the tested sentence: “The external harness will run a fresh Opus High finisher on your actual submission afterwards.” For a booked GPT review, name GPT-6.2 Sol High. If the parent owns the review, tell the worker: “Return your submission and checks to the parent. The parent will arrange the required independent review.” If review is conditional, say what would trigger it. Wait for any required review before marking the task complete. [Blind handoff study](references/duplicate-review-study.md)

Suppose you add a speed setting to a command-line tool. A dry run shows the flag, and the normal tests pass. What happens if the tool cannot start? In our repository case, checking the failure receipt exposed implementations that looked complete. A stronger check can save a model review when it proves the behaviour the user needs. Independent review still runs whenever the task requires it.

The parent already has the context. Opening a cheaper model, briefing it and asking a third model to check it can cost more than finishing directly. The skill considers all three costs.

## What we measured

### Cost and time limits

The goal is 15 to 25% lower total cost without weakening quality. **The latest test did not establish those savings.** The final selector kept all nine held-out tasks with GPT-6.2 Sol High. Both arms passed 9/9. Guarded runs took 133.9 seconds against 140.2 direct and used 4.008 estimated credits against 3.748. This measures variation between Sol runs.

Each route includes all owner and independent Sol High finishing activity. Estimates use observed caching and frozen Standard rates from 17 December 2026. The host supplied forecasts before launch. The selector cannot enforce a running timer. [Held-out study and limits](references/guardrail-study.md) · [Workflow data](docs/guardrail-workflows.csv) · [Stage data](docs/guardrail-stages.csv)

### Earlier first-owner study before time limits

On 18 fresh tasks, choosing the owner **before launch** saved **18.8%** in estimated credits and took **20.8% longer** than direct Sol. Running the tested candidate inside Sol cost **72.0% more** and took **61.9% longer**. All three routes passed 18/18. The selector missed the study’s 20% savings target. The cost-first default reflects a preference for smaller savings at equivalent quality. On the six eligible builds it saved 49.1% and took 62.6% longer. Equal test results cannot guarantee equivalent quality on future tasks.

The host already knew which six builds had independent modules and assigned one GPT-6 Luna Max owner to each. It used GPT-6.2 Sol High on six coupled changes and six reviews. Every route included the same fresh Sol High finish. These Standard estimates include all model stages at 17 December 2026 rates and observed caching. The controlled tests used isolated submissions, with no interactive shell or prior session history. [Study, forecast and limitations](references/owner-study.md) · [Workflow data](docs/owner-workflows.csv) · [Stage data](docs/owner-stages.csv)

### Earlier evidence

**The stronger checks caught defects.** On 21 sealed coding submissions the earlier checks accepted three defective results. The stronger checks rejected all five defective submissions and kept all 16 correct ones. They also caught eight of nine independently designed faults that passed the ordinary examples.

![Total estimated credits and tasks accepted for Luna, Terra and Sol, before and after conditional repair. Full values follow.](assets/december-coding.svg)

| Six coding tasks | Owner alone: accepted · credits | With repair: accepted · credits | Fresh Sol repairs |
| --- | ---: | ---: | ---: |
| Luna Max | 4/6 · 0.381 | 6/6 · 2.387 | 2 |
| Terra High | 3/6 · 1.473 | 6/6 · 3.654 | 3 |
| Sol High | 6/6 · 5.723 | 6/6 · 5.723 | 0 |

All three routes delivered all six after applying the same repair rule. Luna plus two Sol repairs cost **58.3% less** than direct Sol at the observed cache mix and **60.1% less** with inputs priced cold. This comparison reused the original owners and charged every fresh repair. It had no paid routing parent. Separate live tests ran the previous and revised skill texts through three identical tasks with a Sol High parent. Both passed **3/3** and chose the same routes. The revised text used **9.041** estimated credits against **9.601** previously. The 5.8% difference fell below the 20% decision threshold, as did the 5.2% difference at cold-cache rates.

**Where Terra fits.** All three models read six generated screenshots correctly. Luna cost 0.150 estimated credits and took 61 active seconds. Terra took 38 seconds at 0.503 credits. Sol took 37 seconds at 2.793 credits. Choose Luna first for these examples when cost matters most. Terra is an option when the time matters too. The panel covered static charts, tables and calendars.

These are estimates from signed-in, Standard-speed model stages at 10 December 2026 rates and the observed cache mix. They do not measure a reduction in subscription charges. The study includes the repository feature where a stronger check and a fresh finisher mattered, the all-cold estimates, the grader's scope discrepancy and the full cost ledger. [December study and limitations](references/subscription-study.md) · [Published credit rates](https://learn.chatgpt.com/docs/pricing)

The original GPT-6 Luna Max plus GPT-6 Sol High finishing study saved **30.7% and 34.8%** in estimated API cost at 23 September 2026 rates on two selected tasks. Both arms received the same fresh Sol finish and blind grading. Those September diagnostics were **not executions of the published automatic-routing skill**. The historical research subtotal was 345,097,261 tokens across 426 deduplicated calls. Its price basis and exclusions are in the [historical evaluation](references/evaluation.md).

Results are not guaranteed. A task, model draw, prior context, cache mix, runtime permission or missed failure path can change the outcome. [Machine-readable results](docs/results.json) · [Research behind the decisions](references/research.md)

## Install

Install in your preferred host. If the destination exists, inspect it first. For multiple hosts, a single clone can be linked to their skill directories.

| Host | Install | Invoke |
| --- | --- | --- |
| Codex | `mkdir -p "$HOME/.agents/skills" && git clone https://github.com/Tasogarre/orchestrator.git "$HOME/.agents/skills/orchestrator"` | `Use $orchestrator to implement this change.` |
| Claude Code | `mkdir -p "$HOME/.claude/skills" && git clone https://github.com/Tasogarre/orchestrator.git "$HOME/.claude/skills/orchestrator"` | `/orchestrator` followed by the task |
| OpenClaw | `openclaw skills install git:Tasogarre/orchestrator@main --global` | Name the skill in your task prompt |
| Antigravity or T3 Code | Register the skill directory through your host's existing skill configuration. | Activate the skill in the current session. |

Start on a model you trust to decide what is correct. Give it the constraint that matters, for example, “Keep the existing API, prove the failure path, and favour lower cost over speed.” It can keep the work in your current session. Installing the skill does not change your account or start a service.

### Codex

The helper can request GPT-6 Luna Max, GPT-6.1 Terra High or GPT-6.2 Sol High. To see the request without calling a model, run this from the installed skill directory:

```bash
python3 scripts/run_codex_agent.py run --role terra-worker --service-tier default \
  --review-owner parent --cwd . --prompt "Verify this bounded repair." --dry-run
```

Use `default` for explicit Standard speed. The receipt records the requested tier. For image inputs, use the host's image-capable interface. [Roles, batch format and examples](references/routing.md)

### Claude 5.5

The [session definitions](agents/claude-5.5.json) make **Haiku 5.5 Medium** available for narrow, testable work, **Sonnet 5.5 High** for implementation and repair, and **Opus 5.5 High** for consequential judgement. Start Claude Code from the project you want to work on:

```bash
claude --model claude-opus-5-5 --effort high \
  --agents "$(cat "$HOME/.claude/skills/orchestrator/agents/claude-5.5.json")"
```

**For similar coding work, Sonnet High was the cheapest implementation route that delivered every task.** Across nine tasks run three times, Sonnet delivered **27/27** for **$5.08** in estimated usage, including required reviews and repairs. The Opus routing parent delivered **27/27 for $10.16**. Direct Opus delivered 25/27 for $9.12. Haiku Medium cost the least at $3.12 and passed 26/27, including all 18 bounded transformations. These are Standard API-rate equivalents from a subscription-only run on 10 December 2026.

The parent implemented all 27 tasks itself. On the nine runs where the harness promised a fresh review, the parent also hired its own Opus reviewer. In a blind follow-up, changing the skill wording alone left duplicate reviews at nine per version. The change passed 17/18 deliveries against 18/18 and cost 5.5% more per accepted delivery. Naming the harness as reviewer in the task prompt took duplicates from 9/9 to 0/9 under each version. When your harness has scheduled the review, tell the parent explicitly. [Blind review-ownership test](references/duplicate-review-study.md)

All 12 thinking-level runs passed without repair. Haiku Low, Sonnet Medium and Opus Medium each cost less than the higher setting on both tasks. Each setting had one draw per task, so the configured effort levels stay in place. [Study, costs and chart](references/claude-subscription-study.md) · [Frozen protocol](references/claude-confirmation.md) · [Claude host setup](references/hosts.md)

### Verify and update

From the clone, run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`. It runs offline. For a clean Git install, update with `git pull --ff-only` and start a fresh session. Pin a reviewed release or commit for repeatable deployments.

[Offline installation checks](references/acceptance-test.md) · [Contribution rules](AGENTS.md) · [MIT licence](LICENSE)
