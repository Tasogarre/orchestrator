# Model and execution routing

Choose ownership in the current session. A preset selects a worker when the host can support it. The parent still owns acceptance. Consult the [decision rules](../SKILL.md) before starting another context.

## Choosing before the first model call

The [selector](../scripts/first_owner.py) chooses the first model for a new job offline. It does not read a project, call a model or book a review. Supply the confirmations yourself after checking the task.

```bash
python3 -B scripts/first_owner.py --work diagnosis --verified-source \
  --settled --checks --luna-ready --sol-finish-booked

python3 -B scripts/first_owner.py --work independent-build --matches-panel \
  --settled --checks --luna-ready --sol-finish-booked
```

The diagnosis selects GPT-6.2 Sol High. The build selects GPT-6 Luna Low. Each job already has one fresh Sol High reviewer who can correct the submission. Never add a review just to change the first model. Keep an existing owner who already understands the project.

| Host confirmation | What the host has established |
| --- | --- |
| `--work diagnosis --verified-source` | All relevant Python source and reproducible checks are supplied. The request is for a report only. Sol stays in charge by default. |
| `--work independent-build --matches-panel` | Four fresh Python list functions have fixed interfaces, independent outputs and no shared decisions or state. |
| `--settled --checks` | The contract, expected behaviour, executable checks and scope are clear. |
| `--luna-ready` | The host can authorise and isolate a Standard Luna Low session with structured output. |
| `--sol-finish-booked` | The job already requires one fresh, isolated Sol High review with rights to correct the submission. |

The first two rows are alternatives. The remaining rows apply to both. For diagnosis, Luna additionally requires `--triage`. Use it only when the caller explicitly wants a preliminary explanation and the exact location is optional. Missing evidence, a different task, a speed priority or a local objection keeps Sol High in charge. A forecast cannot establish eligibility. The host must also rule out weaker quality, an unmet deadline or a conflict with an explicit model choice.

### What the reviewed commands do

`build` and `diagnose` run the selector before the first model starts, then perform the one booked review. Supply `--review-booked` only when the launcher owns that booking. Both commands refuse to run without it. Keep authority outside the JSON. Verify the prose and all inputs before sending them to a model. Use `--direct` instead of the scope flags to force a reviewed Sol baseline. Omitting scope confirmation also selects Sol. Use `"priority": "speed"` in the job to keep Sol regardless of any delay allowance.

A dry run parses the contract and previews the assignment. It does not run supplied code or check the account. For an authorised live job replace `--dry-run` with `--scratch` and an existing trusted directory for temporary sessions. Both commands require macOS with `sandbox-exec`, the system developer tools Python, a native Codex CLI on PATH, a signed-in ChatGPT Pro profile with file authentication and included allowance. Never authorise a paid fallback implicitly. Balance and usage checks cannot change account billing settings.

The models receive data without shell, network, project or tool access. The host runs checks in separate sandboxed Python processes. It requests a per-turn `outputSchema` for the Luna owner. Sol receives ordinary JSON instructions. Strict local validation applies to both. Use a CLI that supports the schema option. A rejected RPC stops delivery. A malformed answer from a completed turn goes to the booked reviewer as an invalid submission. No automatic retry or extra review is allowed.

Read the exit status and JSON together. Keep the input, reports, files and usage receipts private. Check `owner`, `review`, `owner_schema`, `stages`, the initial and final checks and `elapsed_seconds`. Missing isolation, changed model or allowance, incomplete accounting or failed checks prevent successful delivery. Preserve available receipts and investigate before retrying. The separate `run` and `batch` commands continue to honour explicit roles.

### Running a reviewed diagnosis

Use [the diagnosis example](../docs/examples/diagnosis.json) when the caller can supply the complete relevant source and a reproducible wrong return value. Keep file discovery, live debugging, dependencies outside the supplied files and patching with the current owner.

```bash
python3 -B scripts/run_codex_agent.py diagnose --spec docs/examples/diagnosis.json \
  --review-booked --verified-source --dry-run
```

This starts with Sol High even if a forecast favours Luna. Keep this default if a wrong line would invalidate the result or you are unsure. `--verified-source` only confirms that the supplied files and checks are sufficient.

For an explicitly requested preliminary explanation, the host can enable triage on the command line. The following preview selects Luna Low. Keep this decision outside the JSON.

```bash
python3 -B scripts/run_codex_agent.py diagnose --spec docs/examples/diagnosis.json \
  --review-booked --verified-source --triage --dry-run
```

Both routes request the same precise report, replay the failing example and require one independent Sol review. Treat a triage result as a lead until you verify the cause and location.

Only accept trusted job specifications. Source code runs locally in the sandbox during a live job. Remove credentials, personal data and unrelated material before submission. The JSON has exactly five fields.

| Field | Contract |
| --- | --- |
| `priority` | `cost` or `speed` |
| `symptom` | What happens and what the caller expects |
| `files` | Flat Python filenames mapped to complete source strings. Use ordinary module names starting with a letter. Sibling imports and available standard library modules only. Avoid names that shadow the runtime. |
| `entrypoint` | A public function in a supplied module, such as `captions.send` |
| `checks` | Named examples, each containing an `args` list of positional arguments and an `expected` JSON value. Use JSON values with finite numbers and string keys. Identical arguments must have one expected result. |

Before any model call the host runs each example in a fresh interpreter. At least one must return a different value. Booleans, integers and real numbers are distinct. An exception, timeout, unexpected output or unsupported return type cannot qualify a case. The checks share the sandbox’s eight-second budget and the failing evidence must fit within 1 MiB. These are execution safeguards. They do not determine which model is cheaper.

The owner names the first faulty operation. The reviewer sees the report, host check and observed failures and may confirm, correct or decline the diagnosis. Neither can change the supplied files, inputs or expected outputs. For example, a report for the supplied job could read as follows.

```json
{
  "file": "framing.py",
  "line": 3,
  "cause": "The header counts characters even though the receiver reads bytes.",
  "check": "accent"
}
```

A successful live run returns `status: reproduced`, a reviewed `report` and a `reproduction` with the entry point, arguments, expected and observed values. The accent example returns 4 where the check expects 5. The host checks that the cited one-based line ran when Python imported the supplied modules or called the entry point for the failing example. It then repeats the check in a fresh interpreter and compares the mismatch and executed lines. This proves coverage and reproducibility. Assess the cause separately before acting on it. An empty or invalid review fails the job.

The [60-case study](../docs/final.md) used an injected fault, a model-written reproducer and two reference repairs. The live command has no answer key. The [live comparison](../docs/live.md) used supplied checks and a structured report. The Luna-first route delivered 46 of 48 correct diagnoses. Direct Sol with the same review delivered 48. This is why Sol owns diagnosis by default. The study did not measure triage separately.

### Running a reviewed build

Use the [sample contract](../docs/examples/build.json) for four independent Python list transformations.

```bash
python3 -B scripts/run_codex_agent.py build --spec docs/examples/build.json \
  --review-booked --verified-independent --dry-run
```

Verify the complete scope outside the job data. A description that quietly asks to read a project file still depends on a project, whatever the JSON says. Keep mixed requirements and arbitrary text outside this command.

The JSON accepts only `priority` (`cost` or `speed`) and four `modules`. Each module has a distinct lowercase Python `name`, a `contract` and `examples` containing pairs of input and expected output lists. Include empty and nonempty cases. For positions, show an example where the position differs from the value. Each file must implement `solve(xs)`, preserve the input and return an integer list. Non-integer elements, including Booleans, must raise `ValueError`. The host checks the examples and a bad input before review and again afterwards.

Luna’s schema requires exactly the four named files. The reviewer can submit a correction or keep the originals. A live result of `verified` means the reviewed files passed these checks. Inspect the returned `files` and test other requirements before integrating them. The command never applies them to your checkout. The [live comparison](../docs/live.md) measured the released route on 12 builds. The [earlier comparison](../docs/launch.md) measured six before schema enforcement.

### Debugging an existing repository

Use `python3 scripts/first_owner.py --work repository-repair` for a fault that requires tracing existing code. It keeps Sol High in charge even if a local forecast favours a handoff. The [paired repairs](../docs/repository-repairs.md) found substantial dependence on a reviewer and one disputed requirement. The small-build flags cannot qualify repository work.

Compare the symptom with the supported behaviour. Provide a failing example and a related case that must keep working. Preserve the initial patch, identify any specific defect that warrants a review edit and run the same checks on both versions. If two sources disagree, show the effect of each interpretation and settle the contract with the responsible owner.

### Local comparisons

Use `--forecast SOL_COST LUNA_COST SOL_SECONDS LUNA_SECONDS` on the selector or either reviewed command. Use measurements of comparable full deliveries in the same cost units. Include source preparation specific to a route, failures, corrections and the same review on each side. Equal or higher cost always keeps Sol. Any predicted delay also keeps Sol by default.

Only if the caller explicitly accepts a measured extra wait for this particular job, pass `--max-extra-seconds N` with the comparison. For example, the following **illustrative inputs** allow exactly the additional second in a measured comparison. They are not defaults or a performance target.

```bash
python3 -B scripts/first_owner.py --work diagnosis --verified-source --triage \
  --settled --checks --luna-ready --sol-finish-booked \
  --forecast 4 2 10 11 --max-extra-seconds 1
```

Without the last option Sol wins. With it Luna wins and the result includes `extra_seconds` and `max_extra_seconds`. The allowance requires a comparison, cannot override scope or quality and never overrides speed priority. It constrains the estimate at selection time. It cannot guarantee actual completion time or interrupt a required review. Do not infer consent from a cost priority.

The selector still returns a legacy `--batch-seconds DIRECT_TOTAL RESERVED_EXTRA` reservation as `next_reserved_seconds`. It cannot fund a slower job. A direct total smaller than the direct job estimate invalidates the comparison.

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
