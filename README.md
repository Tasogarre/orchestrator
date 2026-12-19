<picture>
  <source media="(max-width: 640px)" srcset="assets/orchestrator-compact.svg">
  <img src="assets/orchestrator.svg" alt="Orchestrator. One model builds, checks run, and an independent reviewer can repair the result." width="100%">
</picture>

# Orchestrator

**Orchestrator helps a coding agent choose who should do the work.** The aim is to spend fewer credits getting a correct result, including the cost of checking and repairing it.

If you need someone to search a repository and fix a bug, keep the agent that knows the project in charge. If you have a reproducible example and the relevant files, you can request a reviewed diagnosis. Confirm the explanation and source line before relying on it.

Two kinds of fresh Python jobs can start with GPT-6 Luna Low when an independent GPT-6.2 Sol High review is already booked.

| What you have | Command | What you get |
| --- | --- | --- |
| The relevant files, a symptom and executable examples | [diagnose](references/routing.md#running-a-reviewed-diagnosis) | A reviewed explanation, source line and reproduced mismatch |
| Four independent list transformations with fixed interfaces | [build](references/routing.md#running-a-reviewed-build) | Four checked modules for you to inspect and integrate |

[Install](#install-and-try) · [Preview a launch](#choose-the-model-before-launch) · [See the results](#what-we-measured) · [Explore the tests](docs/testing.md) · [Read the skill](SKILL.md)

## Install and try

Orchestrator is a set of instructions your session reads. Installing it starts no service and changes no account settings. If the destination already exists, check it before cloning.

**Codex**

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Tasogarre/orchestrator.git "$HOME/.agents/skills/orchestrator"
```

Start a fresh session in your project and try a task with a concrete constraint.

> Use $orchestrator to add a speed option to the CLI. Keep existing commands working, test invalid values and show me who reviewed the change.

<details>
<summary>Claude Code, OpenClaw, Antigravity and T3 Code</summary>

For Claude Code, run the following and start a fresh session. Type `/orchestrator` followed by your task.

```bash
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/Tasogarre/orchestrator.git "$HOME/.claude/skills/orchestrator"
```

To load the [Claude 5.5 roles](agents/claude-5.5.json), run this from your project.

```bash
claude --model claude-opus-5-5 --effort high \
  --agents "$(cat "$HOME/.claude/skills/orchestrator/agents/claude-5.5.json")"
```

For OpenClaw, run `openclaw skills install git:Tasogarre/orchestrator@main --global` and name the skill in your task. In Antigravity or T3 Code, register the skill directory in your host’s configuration. [Host setup](references/hosts.md)

</details>

<details>
<summary>Check the installation offline</summary>

Run these from the clone. The first command tests the package. The second previews a decision without calling a model.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
python3 scripts/first_owner.py
```

With no job details, expect Sol High and no review booking. [Try the matched example](references/routing.md#choosing-before-the-first-model-call) to see when the answer changes. To update a clean clone, run `git pull --ff-only` and restart the session. Pin a release for repeatable installs.

</details>

## Choose the model before launch

Run the previews from the clone root. Try the diagnosis example first. A framing function reports four characters for “café”, but the receiver expects five UTF-8 bytes. The [example input](docs/examples/diagnosis.json) includes both source files and a passing control.

```bash
python3 -B scripts/run_codex_agent.py diagnose --spec docs/examples/diagnosis.json \
  --review-booked --verified-source --dry-run
```

For a build, use the [four-module example](docs/examples/build.json).

```bash
python3 -B scripts/run_codex_agent.py build --spec docs/examples/build.json \
  --review-booked --verified-independent --dry-run
```

Both previews select Luna Low and one fresh Sol High reviewer without running the source or calling a model. The host must verify the scope and review booking independently. Omit the scope confirmation to preview Sol High. For an exact source location, replace `--verified-source` with `--direct`. If there is no booked review, stay with the current owner.

Live jobs require a supported macOS host and a signed-in Codex Pro profile. The launcher leaves your checkout untouched. [Check the host requirements](references/routing.md#what-the-reviewed-commands-do) and [how to handle a measured delay](references/routing.md#local-comparisons).

## What we measured

### What the released commands saved

**Reviewed builds passed all three checks for cost, time and quality.** Diagnosis was cheaper and faster on the metered pairs, but two attempts missed the required result. When the first faulty line matters, keep Sol in charge.

We ran 60 matched jobs through the released commands. Both routes had one independent GPT-6.2 Sol High review booked. The first model was either GPT-6.2 Sol High or GPT-6 Luna Low with structured output.

| Workload | Accepted, Sol first | Accepted, Luna first | Estimated credits saved | Time saved |
| --- | ---: | ---: | ---: | ---: |
| Four-module Python builds | 12/12 | 12/12 | 57.0% | 22.6% |
| Supplied Python diagnoses | 48/48 | 46/48 | 51.7% on 47 pairs | 11.5% on 47 pairs |

One diagnosis identified the right mechanism but cited the line where the error took effect. Another stopped before review without a usage receipt. Both count as failures. The cost and time comparison excludes the interrupted pair. Without cache discounts, the estimated savings were 52.2% for builds and 46.0% for diagnoses.

**The review matters.** Before review, Luna passed 34 of 48 diagnoses and Sol passed 47. The reviewer rescued 12 Luna reports. On the metered diagnoses, Luna plus review cost 7.9% more than Sol’s first pass alone. Only use this comparison for work where you already require independent review.

These runs used Standard service and rates frozen on 17 December 2026. Totals include startup, checks, review, repairs and shutdown. Preparing the inputs, locating the files and grading the result were outside the comparison. Estimated credits describe model use. The paid subscription balance stayed unchanged.

[Explore all 60 jobs, the failure analysis and uncertainty](docs/live.md)

<details>
<summary>How the results compare with different task formats</summary>

The following studies used Standard service, observed cache use and the same independent Sol High review on both sides. They priced all delivery work at the 17 December 2026 rates and excluded common preparation and external grading.

| Separate comparison | Estimated credits | Elapsed time |
| --- | ---: | ---: |
| [Six builds before schema enforcement](docs/launch.md), Luna Low versus Sol High | 75.4% less | 24.3% less |
| [60 diagnoses with model-written tests](docs/final.md), Luna Low versus Sol High | 43.0% less | 16.8% less |
| [12 implementation jobs](docs/final.md#does-enforcing-the-submission-format-help), Luna Low with an enforced schema versus prompted JSON | 0.3% less | 5.6% more |

The last comparison kept the model fixed. Enforcement removed six malformed submissions. All 12 passed after review under either format.

</details>

### How well does selection work across different jobs?

We tested a separate experimental rule on **30 jobs** covering diagnosis, regression tests, data adapters, features and cases that should stay with Sol. The rule assigned 24 jobs to GPT-6 Luna Low and kept six with GPT-6.2 Sol High. Direct Sol High handled all 30 in the comparison. Both routes included a fresh Sol High reviewer on the same 29 jobs.

Both routes passed 30/30 at delivery. The candidate used **26.3% fewer estimated credits and took 8.1% longer**. Direct Sol passed all 30 at first submission. The candidate needed ten rescues.

The 30 jobs were deliberately balanced across five groups. Your project may have a different mix. [See all 30 cases and five reversed repeats](docs/expanded.md).

These comparisons used Standard service and rates frozen on 17 December 2026. We counted observed cache use and all model work required for delivery, including the same review obligation on each side. Shared preparation and independent grading are excluded. Estimated credits measure model consumption. Your subscription bill may stay the same.

### Finding a bug in an existing project

**Keep Sol High in charge of repository repairs.** On six bugs in Django, SymPy and youtube-dl, direct GPT-6.2 Sol High passed five before review. GPT-6 Luna High passed two. With a fresh GPT-6.2 Sol High reviewer able to repair either submission, both finished at **5/6**.

| Six repository bugs | Sol High | Luna High |
| --- | ---: | ---: |
| Estimated credits including review | 20.797 | 13.715 |
| Total elapsed time | 794.7 s | 654.9 s |

Luna with review used **34.1% fewer estimated credits** and took **17.6% less time**. Sol had to rescue three Luna submissions. Both routes missed the same Django case, where the issue report and the upstream tests disagree. [See the cases, conflicting expectations and grades](docs/repository-repairs.md).

These are fresh sessions with read-only source search. Estimates include implementation and review at Standard rates frozen on 17 December 2026 with observed cache use. Six pairs cannot establish equal reliability on other projects.

<details>
<summary>Separate comparison of six small builds assigned by the host</summary>

**One Luna Low implementer with Sol High review used 73.9% fewer estimated credits and took 57.9% less time** across six small Python builds. Both routes passed all six after review.

| Six matched builds | GPT-6.2 Sol High | GPT-6 Luna Low |
| --- | ---: | ---: |
| Passed before review | 6/6 | 5/6 |
| Passed after review | 6/6 | 6/6 |
| Estimated credits | 3.838 | 1.003 |
| Total elapsed time | 215.1 s | 90.6 s |

Each job required four independent list transformations. Both routes included the same checks and a fresh **GPT-6.2 Sol High** reviewer with permission to repair the submitted files. On one task Luna returned the values at balance points when the caller needed their indices. Sol corrected it. [See the check that catches this mistake](docs/testing.md#catching-an-index-error).

One long Sol review widened the gap. Removing that pair still left Luna **69.4% cheaper and 44.1% quicker** across the other five jobs. Estimates use Standard rates frozen on 17 December 2026 and observed cache use. They measure model usage, not changes to a subscription bill.

These results cover fresh, host-assigned jobs with no repository exploration. Six pairs cannot establish a general speed or quality advantage. Results are not guaranteed. [See every pair, the cold-cache comparison and the limits](docs/testing.md).

</details>

## How it works

1. **Agree on success.** Set the scope, checks and review owner. If your host has booked a review, say so in the task to avoid a second one.
2. **Choose one owner.** Prefer lower total cost at equal quality. Stay direct for urgent work, shared decisions or missing evidence. A predicted delay rules out Luna unless the caller explicitly accepts that much extra time for this job.
3. **Check the actual result.** Run the checks, repair failures and check again. Report the route, what changed, time, usage and anything still unverified.

The host controls model access and permissions. A live session can choose differently from the offline helper. [Model choices](references/handoff.md) · [Routing examples](references/routing.md) · [Claude results](references/claude-subscription-study.md)

## Testing and research

**401,609,769 tokens** are accounted for across retained research, testing and optimisation records. This is a verified subtotal. It excludes missing records, unmetered work and coordinating conversations.

[Token breakdown](docs/testing.md#how-many-tokens-went-into-testing) · [Study data](docs/results.json) · [Research sources](references/research.md)

## Release history

| Version | Date | What changed |
| --- | --- | --- |
| [1.9.1](https://github.com/Tasogarre/orchestrator/releases/tag/v1.9.1) | 19 Dec 2026 | Published live checks of both reviewed commands across 60 paired jobs, with costs, timing, failure analysis and an updated token ledger. |
| [1.9.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.9.0) | 19 Dec 2026 | Added reviewed diagnosis for supplied Python files, structured Luna submissions and a per-job option for a measured delay. |
| [1.8.2](https://github.com/Tasogarre/orchestrator/releases/tag/v1.8.2) | 18 Dec 2026 | Documented 60 paired diagnoses and 12 submission tasks, with separate checks on cause, file format and review costs. |
| [1.8.1](https://github.com/Tasogarre/orchestrator/releases/tag/v1.8.1) | 18 Dec 2026 | Published results for 30 coding jobs and five repeat pairs, with case descriptions, cost breakdowns and checks on review quality. |
| [1.8.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.8.0) | 18 Dec 2026 | Added a Codex command that chooses the implementer before launch, checks the files and runs one booked review. |
| [1.7.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.7.0) | 18 Dec 2026 | Added guidance for tracing repository bugs and checking disputed requirements, with six paired repairs and review results. |
| [1.6.1](https://github.com/Tasogarre/orchestrator/releases/tag/v1.6.1) | 18 Dec 2026 | Added a check for confusing positions with values, including repeated matches. |
| [1.6.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.6.0) | 18 Dec 2026 | Matched small Python builds to Luna Low with Sol review. Published six paired tests and a token ledger. |
| [1.5.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.5.0) | 18 Dec 2026 | Added cost and time forecasts for individual jobs and batches. |
| [1.4.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.4.0) | 17 Dec 2026 | Made the lowest total cost at equivalent quality the default. |
| [1.3.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.3.0) | 17 Dec 2026 | Added offline selection of an implementer before launch and published matched comparisons. |
| [1.2.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.2.0) | 11 Dec 2026 | Named the reviewer in each task brief to avoid paying for duplicate reviews. |
| [1.1.1](https://github.com/Tasogarre/orchestrator/releases/tag/v1.1.1) | 10 Dec 2026 | Clarified review ownership and published the blind Claude 5.5 results. |
| [1.1.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.1.0) | 10 Dec 2026 | Added Claude 5.5 roles, Terra and Standard speed. Published coding and visual tests. |
| [1.0.0](https://github.com/Tasogarre/orchestrator/releases/tag/v1.0.0) | 30 Sep 2026 | Introduced automatic task assignment, acceptance checks and token accounting. |
