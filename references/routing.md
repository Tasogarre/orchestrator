# Model and execution routing

Choose ownership in the current session. A preset selects a worker when the host can support it. The parent still owns acceptance. Consult the [decision rules](../SKILL.md) before starting another context.

## Choosing before the first model call

Prefer lower total cost at equivalent quality by default. Use speed when the user requests it or the slower route risks a deadline. If a host already knows the job properties, it can ask for a recommendation locally. The selector needs no provider connection. It does not start an agent, inspect the project, book a reviewer or grant permission.

```bash
python3 scripts/first_owner.py --work independent-build \
  --settled --checks --luna-ready --sol-finish-booked \
  --forecast 1.00 0.70 20 33 --batch-seconds 80 4
```

These illustrative forecasts compare 1.00 credit and 20 seconds with 0.70 credits and 33 seconds. A 30% saving and 13 seconds of extra time pass the individual checks. The committed 80-second batch has 20 seconds of headroom. Four seconds were already reserved, so the new total is 17. On its own this job would stay direct because 13 seconds exceeds its standalone allowance of five seconds.

This recommends one `gpt-6-luna` owner at `max` with `review_owner=harness`. To request that owner through the runner, use `--role worker --effort max --review-owner harness`. The caller must already have arranged a fresh GPT-6.2 Sol High reviewer with permission to repair and must still run it. Check actual model identity, isolation, allowance and authority for both stages. The recommendation cannot certify these.

| Job property | Evidence the caller needs |
| --- | --- |
| `--work independent-build` | A bounded implementation of separable behaviours against fixed interfaces. For example, four encoders with one settled input schema. Use `coupled` for shared decisions or state, and `review` for judgement work. |
| Optional `--priority` | Omit for cost or specify `cost`. Choose `speed` for urgent work. This selects an owner and does not change the service tier. |
| `--settled` and `--checks` | Decisions made, writable scope known and tests for normal, compatibility and failure behaviour available. |
| `--luna-ready` | The host supports and authorises isolated Luna Max execution for this job. |
| `--sol-finish-booked` | The harness owns one confirmed, independent Sol High finish with access to the actual work. |

### Forecasts and reservations

- Supply `--forecast SOL_COST LUNA_COST SOL_SECONDS LUNA_SECONDS` with positive decimal estimates in consistent cost units and elapsed seconds. Compare the full delivery on both sides including launch, handoff, checks, failed attempts, repairs and equivalent finishing. Use recent comparable evidence. After repeated overruns, take the higher of the mean routed time and the mean direct time plus the median extra wait across matched pairs. If the evidence is stale or not comparable, stay direct. Never invent estimates or start a model to price a job. Missing forecasts keep the work direct. Malformed numbers stop the command.
- Require at least **20% expected savings**. Allow up to **15 seconds extra** for a direct estimate of at most 30 seconds, otherwise up to **50% extra**. Both tests include equality.
- Keep the planned increase within **25% of the direct serial total**. For one standalone job this tighter limit always applies. For a committed batch, pass `--batch-seconds DIRECT_TOTAL RESERVED_EXTRA` including the current job once in DIRECT_TOTAL. Start at zero reserved. Use the returned `next_reserved_seconds` for the next choice. The host serialises these decisions and owns the ledger. No capacity is created by a forecast speedup. Never pool unrelated work or sum overlapping jobs to inflate the allowance.
- Aim for **15 to 25% aggregate savings** without sacrificing quality. A larger saving is welcome. This is a workload target, not an admission rule for each job. Record actual cost and time against forecasts. Reforecast outstanding work after delays, charge actual overruns against remaining headroom and honour tighter deadlines. Do not cancel a required finish to meet a target.

The helper checks supplied values. It cannot estimate a job, learn from a run, enforce a timer or update a shared budget itself. A missing prerequisite yields a Sol High recommendation. A null review owner means the caller still needs to establish any required review assignment. If Sol is unavailable, resolve that constraint before launching. Always honour explicit user choices. With an existing coordinator, apply the [skill](../SKILL.md) inline and include remaining handoff costs. Installing the skill does not install a pre-launch hook.

## Execution roles

| Codex helper role | Model | Effort | Access |
| --- | --- | --- | --- |
| explorer / probe | GPT-6 Luna | Low / Medium | Read-only |
| worker / worker-high | GPT-6 Luna | High / XHigh | Write |
| worker with explicit Max override | GPT-6 Luna | Max | Write |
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

From the installed skill directory, these commands show exactly what the helper would send. They make no model calls.

```bash
python3 scripts/run_codex_agent.py run --role worker --effort max \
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
