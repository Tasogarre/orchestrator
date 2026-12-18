# Model and execution routing

Choose ownership in the current session. A preset selects a worker when the host can support it. The parent still owns acceptance. Consult the [decision rules](../SKILL.md) before starting another context.

## Choosing before the first model call

For a fresh job the host can choose the first implementer offline. This example assumes four small Python list transformations, fixed interfaces, executable checks, Standard speed and an independent review the caller has already booked. [Check the actual tasks and limitations](../docs/testing.md) before declaring a match.

```bash
python3 scripts/first_owner.py --work independent-build \
  --settled --checks --matches-panel --luna-ready --sol-finish-booked
```

This recommends one `gpt-6-luna` owner at `low` with `review_owner=harness`. Give the owner all four modules together as data. The host must block shell, network, tools and project access for each model, accept only the agreed file submissions and run checks separately. If the host cannot enforce these boundaries, stay direct. The harness must then run the booked independent Sol High review on the submitted files. The helper starts no model, grants no access and cannot inspect the project or verify a booking.

| Confirmation | What the host has verified |
| --- | --- |
| `--work independent-build` | The modules have separate outputs and no shared state or open design decisions. |
| `--settled --checks` | The scope is fixed. Checks cover normal use, compatibility and failures. |
| `--matches-panel` | The host enforces data-only submissions, with no shell, network, tools or project access. Task, effort, context and review match the paired builds. There is no local evidence of weaker quality, higher cost or longer time. |
| `--luna-ready` | The host can run an authorised and isolated Luna Low session at Standard speed. |
| `--sol-finish-booked` | A fresh GPT-6.2 Sol High reviewer has access to the work and permission to repair it. |

Omitting any confirmation keeps the job with Sol High. So does `--priority speed`. Cost is the default. No flag changes the service tier. Use direct execution for existing repositories that require exploration, shared state, reviews or new kinds of work.

The [broader study](../docs/expanded.md) supplied selected source files for each task. Its experimental assignments do not qualify other work for this command. The [60-diagnosis comparison](../docs/final.md) started with the relevant files and a booked Sol review. Finding those files, repairing the repository and implementing a feature remain with the current owner. A valid response format alone cannot qualify a task.

### Running a reviewed build

The `build` command chooses the first model locally, starts one implementer and hands its submission to one fresh GPT-6.2 Sol High reviewer. The existing `run` and `batch` commands continue to honour their explicit roles. Installing the skill leaves active chats and their starting models alone.

Try a [sample contract](../docs/examples/build.json) offline from the repository root.

```bash
python3 -B scripts/run_codex_agent.py build --spec docs/examples/build.json \
  --review-booked --verified-independent --dry-run
```

The preview should show GPT-6 Luna Low and one Sol High review. It performs no account lookup, model call or code execution. Omit `--verified-independent` for the conservative Sol route, or use `--direct` to request Sol explicitly. A speed priority or an unfavourable [local forecast](../scripts/first_owner.py) also keeps the job with Sol. Supply forecasts as `--forecast SOL_COST LUNA_COST SOL_SECONDS LUNA_SECONDS` including the same review and verification on both sides.

**What the host must verify.** Only use this command with trusted job specifications for four fresh Python list transformations. The host must already require and authorise the independent review. The command performs that review itself. Do not book another one. Check each description against the task, including urgency, independence, hidden dependencies and data permissions. Pass `--verified-independent` only after verifying the complete match above. A description that quietly asks to read a project file still depends on a project, whatever the JSON says. Keep repository work, mixed requirements and arbitrary text outside this command.

The JSON accepts only `priority` (cost or speed) and four `modules`. Each module has a distinct lowercase Python `name`, a `contract` and `examples` containing pairs of input and expected output lists. Include empty and nonempty cases. For positions, show an example where the position differs from the value. Each file must implement `solve(xs)`, preserve the input and return an integer list. Non-integer elements, including Booleans, must raise `ValueError`. The host checks the examples and a bad input before review and again afterwards.

**Live operation.** This adapter requires macOS with `sandbox-exec`, the system developer tools Python, a native Codex CLI on PATH and a signed-in ChatGPT Pro profile with file authentication and included allowance. For authorised live work replace `--dry-run` with `--scratch` and an existing trusted directory for disposable sessions. Both stages use Standard speed. The transport starts in a fresh directory with model tools disabled. A separate sandbox runs the submitted functions without project or network access. Missing isolation, model changes, unavailable allowance or missing accounting stop the job. The reserve and balance checks cannot change account billing settings. Never authorise a paid fallback implicitly.

Read the exit status and the JSON together. `verified` means that the reviewed files passed the supplied checks. Check the returned `files` against any additional requirements before integrating them. The command returns source as data and never applies it to your checkout. The response also contains the first submission, both check results, the route, stage receipts and timings. Keep it private. On failure preserve any receipts and investigate before retrying.

### Debugging an existing repository

Use `python3 scripts/first_owner.py --work repository-repair` for a fault that requires tracing existing code. It keeps Sol High in charge even if a local forecast favours a handoff. The [paired repairs](../docs/repository-repairs.md) found substantial dependence on a reviewer and one disputed requirement. The small-build flags cannot qualify repository work.

Compare the symptom with the supported behaviour. Provide a failing example and a related case that must keep working. Preserve the initial patch, identify any specific defect that warrants a review edit and run the same checks on both versions. If two sources disagree, show the effect of each interpretation and settle the contract with the responsible owner.

### Local comparisons

Use `--forecast SOL_COST LUNA_COST SOL_SECONDS LUNA_SECONDS` to supply comparable full-delivery estimates in the same cost units and elapsed seconds. Include failures and the same review on both sides. Local figures showing no saving or a slower delivery veto the recommendation. A forecast alone cannot establish a match.

For compatibility, `--batch-seconds DIRECT_TOTAL RESERVED_EXTRA` still returns the existing reservation as `next_reserved_seconds`. It cannot fund a slower job. A supplied direct total smaller than the direct job estimate invalidates the comparison. No automatic time or savings allowance applies.

## Execution roles

| Codex helper role | Model | Effort | Access |
| --- | --- | --- | --- |
| explorer / probe | GPT-6 Luna | Low / Medium | Read-only |
| worker / worker-high | GPT-6 Luna | High / XHigh | Write |
| worker with explicit effort override | GPT-6 Luna | Low for the paired builds, Max for a requested Max run | Write |
| terra-worker | GPT-6.1 Terra | High | Write |
| complex-worker | GPT-6.2 Sol | High | Write |
| reviewer / critical-reviewer | GPT-6.2 Sol | High / XHigh | Read-only |
| advisor | GPT-6.2 Sol | High | Read-only |

Use a write-enabled complex-worker when an independent finisher must repair. A reviewer can report a defect but cannot fix it. An already capable parent can also own the change directly. Terra is a single-owner option for focused work where its capabilities matter, including interpreting visual evidence on a host that accepts images. The bundled runner accepts text prompts. Use an image-capable native interface for screenshot inputs.

For a single job, set `--review-owner`. For batch jobs, set `review_owner` per task. The helper adds the assignment to the prompt sent on stdin, and a dry run shows it in `review_handoff`.

| Value | Use when |
| --- | --- |
| `parent` | The parent handles acceptance and arranges any required independent review. |
| `harness` | An external harness has already booked a fresh GPT-6.2 Sol High finisher. For a different scheduled reviewer, name it directly in the task and omit the flag. |
| `finisher` | This invocation is the independent review. Use a write-enabled role when a repair is authorised. |

Without an explicit value, the helper honours a review assignment already written in the task. Otherwise it assigns the review to the recipient of a reviewer or critical-reviewer job, and leaves the parent responsible for all other jobs. The flag describes an arrangement made by the caller. The helper launches only the requested job.

## Offline examples

From the installed skill directory, preview the model, effort and review assignment without calling a model. The worker preset uses `workspace-write`, which permits tools and project access. These previews cannot reproduce the isolated experiment. Keep `--dry-run` in place when checking a matched recommendation.

```bash
python3 scripts/run_codex_agent.py run --role worker --effort low --review-owner harness \
  --service-tier default --cwd . --prompt "Implement the scoped change." --dry-run
python3 scripts/run_codex_agent.py run --role terra-worker \
  --service-tier default --cwd . --prompt "Check the narrow repair." --dry-run
python3 scripts/run_codex_agent.py run --role complex-worker \
  --service-tier default --cwd . --prompt "Verify the contract and repair demonstrated defects." --dry-run
```

Single runs accept `--service-tier default` (Standard) or `priority`. In a batch, set `service_tier` on each job. Omitting the field or using JSON `null` leaves the command's tier unset. Results include `requested_service_tier`, including failed launches. It records the request. Only a host receipt can corroborate which speed ran. Check the subscription login and allowance separately.

Set `--max-concurrency 1` on resource-constrained hosts. Use disjoint workspaces for parallel writers. The helper rejects colliding output paths, enforces the configured sandbox, uses ephemeral Codex sessions and ignores user configuration. It requires Python 3.10+ and a compatible Codex CLI. `CODEX_ORCHESTRATOR_SOL_MODEL` and `CODEX_ORCHESTRATOR_LUNA_MODEL` override the helper's defaults. Inspect the resulting request before claiming a measured model was used.

[Host adapters](hosts.md) · [Offline acceptance checks](acceptance-test.md) · [Codex Standard rate card](https://learn.chatgpt.com/docs/pricing)

## Work out whether a handoff pays

For repeated work with comparable evidence, add the parent's routing cost, the worker's cost, verification and the observed frequency of repairs multiplied by the cost of a fresh repair. Price the direct route with its own failures and review obligation. A warm parent may already have read the files a new worker needs to process. With only one or two examples, use the individual outcomes and avoid a precise forecast.

For a one-off task, choose the simplest route that can prove completion. If a separate reviewer is mandatory, include it on both sides. If a file must change, an untouched starter and a confident completion message do not earn acceptance. A verified no-change review is a different task and can legitimately finish without a diff.
