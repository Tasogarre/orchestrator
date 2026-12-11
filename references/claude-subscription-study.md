# Claude 5.5 subscription study

**Sonnet High was the cheapest route to deliver all 27 tasks and repeats correctly**, including verification and any required finish. It cost $5.08 in estimated usage. The Opus routing parent also passed 27/27 and cost $10.16. Haiku Medium cost $3.12 and passed 26/27. These figures are API-rate equivalents. All calls used the included subscription allowance, with overage disabled.

The local Claude Agent SDK completed all 108 scheduled workflows and 12 separate thinking-effort workflows at Standard speed in 143 minutes from setup to the last delivery. The primary study used nine tasks, three repeats and four routes, with the same finishing obligation for all four in each block.

## What happened when the parent chose the owner

The parent-led route passed 27/27 and direct Opus passed 25/27. The parent-led route used $10.16466 in estimated usage against $9.11527 for direct Opus, or 11.5% more at the observed cache mix. With all input priced cold it cost 4.3% more. These figures measure API-rate equivalents. The live calls drew on the included subscription allowance.

| Route | Owner delivery accepted | After verification and finishing | Estimated usage | All-cold estimate | Workflow seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| Haiku Medium | 23/27 | 26/27 | $3.12322 | $6.41628 | 1914 |
| Sonnet High | 24/27 | 27/27 | $5.07946 | $8.17095 | 1427 |
| Opus High | 24/27 | 25/27 | $9.11527 | $18.45536 | 2003 |
| Opus High routing parent | 24/27 | 27/27 | $10.16466 | $19.24500 | 2164 |

The Opus parent implemented all 27 submissions itself. The nine child briefs all asked another Opus to review an existing implementation. Each of those nine runs already had a compulsory Opus finish scheduled by the harness. The other 18 runs had no child. All nine extra reviews are included in the measured cost. The [subsequent blind test](duplicate-review-study.md) isolated the review-ownership wording and separately tested naming the harness in the task prompt. Each route received the same review obligation within a block. The first nine scheduled blocks require a fresh Opus High finish for every arm. Later blocks permit direct acceptance on a qualified gate and require a fresh Opus High repair when that gate fails. Acceptance requires the release gate, preserved public tests and the blind final checks. The first acceptance column applies that full contract to the owner submission before any separate finish. The parent-led owner submission includes any delegated implementation and subsequent parent work.

| Review obligation | Matched blocks | Routing parent | Direct Opus |
| --- | ---: | ---: | ---: |
| Required fresh finish | 9 | $5.51335 | $3.94848 |
| Conditional repair | 18 | $4.65131 | $5.16679 |

Resampling the nine tasks with all three repeats kept together gave a 95% interval of 0.98 to 1.58 for the routing parent’s cost divided by direct Opus cost. A ratio of 1 means the two routes cost the same.

The Opus parent missed the registered 20% saving at both price bases. It cost more than direct Opus when a fresh finish was required, and the uncertainty interval included equal cost. The study therefore supports choosing a fixed Sonnet owner on comparable work. It gives no basis for promoting the measured Opus routing policy.

## Cost per accepted delivery

Including failed deliveries, the estimated cost per accepted result was $0.12012 for Haiku, $0.18813 for Sonnet, $0.36461 for direct Opus and $0.37647 for the Opus parent. Sonnet delivered all 27 for 50.0% less estimated usage than the parent and 44.3% less than direct Opus. At cold-input rates those differences were 57.5% and 55.7%. These are descriptive comparisons. The registered promotion test concerned the parent versus direct Opus.

Haiku passed all 18 bounded transformations and eight of nine repository deliveries. One ledger submission failed the release vectors after finishing. Direct Opus failed the command-line error checks on two service-tier submissions. Sonnet and the Opus parent passed all nine repository deliveries after finishing. A passing delivery includes the required or triggered Opus finish.

## Matched task results

Each cell gives the final accepted result (✓ or ×), estimated whole-workflow usage and elapsed seconds. The machine-readable results also give the owner grade, cold-cache estimate, request count and actual finishing for each route.

| Task and repeat | Haiku | Sonnet | Opus | Routing parent |
| --- | --- | --- | --- | --- |
| Stable priority queue, repeat 1 | ✓ · $0.09275 · 37s | ✓ · $0.11117 · 40s | ✓ · $0.17473 · 52s | ✓ · $0.42940 · 113s |
| Ranked ballots, repeat 1 | ✓ · $0.08150 · 45s | ✓ · $0.10557 · 38s | ✓ · $0.12524 · 35s | ✓ · $0.27889 · 74s |
| Sensor revisions, repeat 1 | ✓ · $0.06822 · 33s | ✓ · $0.08390 · 33s | ✓ · $0.11763 · 38s | ✓ · $0.22051 · 60s |
| Reservation conflicts, repeat 1 | ✓ · $0.06586 · 37s | ✓ · $0.09724 · 39s | ✓ · $0.15086 · 51s | ✓ · $0.26214 · 76s |
| Runner dependencies, repeat 1 | ✓ · $0.34081 · 189s | ✓ · $0.47813 · 99s | ✓ · $0.90862 · 160s | ✓ · $1.05008 · 181s |
| Billing windows, repeat 1 | ✓ · $0.06515 · 40s | ✓ · $0.10735 · 40s | ✓ · $0.12539 · 45s | ✓ · $0.24972 · 77s |
| Runner service tier, repeat 1 | ✓ · $0.46950 · 140s | ✓ · $0.69271 · 130s | ✓ · $1.50931 · 292s | ✓ · $1.50947 · 237s |
| Four-format ledger, repeat 1 | × · $0.83432 · 381s | ✓ · $0.45806 · 126s | ✓ · $0.70993 · 168s | ✓ · $1.20066 · 264s |
| Parent graph, repeat 1 | ✓ · $0.09821 · 48s | ✓ · $0.11835 · 40s | ✓ · $0.12676 · 37s | ✓ · $0.31247 · 85s |
| Runner service tier, repeat 2 | ✓ · $0.43680 · 173s | ✓ · $0.78328 · 168s | × · $1.30946 · 248s | ✓ · $1.15536 · 207s |
| Billing windows, repeat 2 | ✓ · $0.00238 · 17s | ✓ · $0.02374 · 14s | ✓ · $0.04334 · 19s | ✓ · $0.05105 · 19s |
| Ranked ballots, repeat 2 | ✓ · $0.00283 · 19s | ✓ · $0.03439 · 19s | ✓ · $0.05022 · 17s | ✓ · $0.04873 · 15s |
| Four-format ledger, repeat 2 | ✓ · $0.01785 · 92s | ✓ · $0.21200 · 86s | ✓ · $0.36858 · 93s | ✓ · $0.36370 · 88s |
| Stable priority queue, repeat 2 | ✓ · $0.00235 · 18s | ✓ · $0.02925 · 16s | ✓ · $0.06405 · 21s | ✓ · $0.07570 · 24s |
| Parent graph, repeat 2 | ✓ · $0.00288 · 19s | ✓ · $0.03216 · 18s | ✓ · $0.05670 · 20s | ✓ · $0.06181 · 18s |
| Reservation conflicts, repeat 2 | ✓ · $0.00198 · 14s | ✓ · $0.02775 · 16s | ✓ · $0.05863 · 22s | ✓ · $0.06980 · 23s |
| Sensor revisions, repeat 2 | ✓ · $0.00201 · 16s | ✓ · $0.02578 · 14s | ✓ · $0.04696 · 17s | ✓ · $0.04790 · 17s |
| Runner dependencies, repeat 2 | ✓ · $0.01764 · 84s | ✓ · $0.23747 · 61s | ✓ · $0.58165 · 116s | ✓ · $0.58583 · 119s |
| Stable priority queue, repeat 3 | ✓ · $0.00298 · 20s | ✓ · $0.03511 · 20s | ✓ · $0.07247 · 25s | ✓ · $0.05191 · 15s |
| Runner dependencies, repeat 3 | ✓ · $0.02870 · 115s | ✓ · $0.24735 · 67s | ✓ · $0.50680 · 91s | ✓ · $0.40954 · 76s |
| Billing windows, repeat 3 | ✓ · $0.00149 · 12s | ✓ · $0.02674 · 14s | ✓ · $0.04586 · 17s | ✓ · $0.04705 · 18s |
| Runner service tier, repeat 3 | ✓ · $0.45483 · 183s | ✓ · $0.73108 · 157s | × · $1.33094 · 239s | ✓ · $1.09252 · 194s |
| Sensor revisions, repeat 3 | ✓ · $0.00167 · 12s | ✓ · $0.02854 · 19s | ✓ · $0.04752 · 18s | ✓ · $0.05341 · 17s |
| Reservation conflicts, repeat 3 | ✓ · $0.00168 · 13s | ✓ · $0.03088 · 17s | ✓ · $0.06231 · 22s | ✓ · $0.06976 · 23s |
| Ranked ballots, repeat 3 | ✓ · $0.00312 · 21s | ✓ · $0.02888 · 16s | ✓ · $0.04544 · 15s | ✓ · $0.05510 · 18s |
| Parent graph, repeat 3 | ✓ · $0.00290 · 19s | ✓ · $0.03524 · 19s | ✓ · $0.06449 · 22s | ✓ · $0.06146 · 18s |
| Four-format ledger, repeat 3 | ✓ · $0.02280 · 117s | ✓ · $0.25733 · 102s | ✓ · $0.41139 · 103s | ✓ · $0.35067 · 85s |

## Does thinking effort change the result?

This separately registered comparison gave each model the same two tasks at two effort levels. The bounded task checks stable priority ordering. The repository change adds dependency scheduling to a command-line runner. The first run order was counterbalanced and the second reversed it. Each cell has one fresh owner, with one fresh Opus High repair if the same release gate rejects the work. Both the owner and final submission were scored blind. Reported thinking tokens are already included in output and cost.

![Measured cost and acceptance for each thinking setting on two tasks.](../assets/claude-thinking-effort.svg)

| Task | Model and effort | Owner → final accepted | Fresh repairs | Owner thinking tokens | Owner estimate | Whole workflow | All-cold workflow | Seconds |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Stable priority queue | Haiku Low | 1 → 1 | 0 | 925 | $0.00217 | $0.00217 | $0.00280 | 14 |
| Stable priority queue | Haiku Medium | 1 → 1 | 0 | 889 | $0.00270 | $0.00270 | $0.00311 | 18 |
| Stable priority queue | Sonnet Medium | 1 → 1 | 0 | 392 | $0.03196 | $0.03196 | $0.03778 | 15 |
| Stable priority queue | Sonnet High | 1 → 1 | 0 | 499 | $0.03894 | $0.03894 | $0.04410 | 19 |
| Stable priority queue | Opus Medium | 1 → 1 | 0 | 99 | $0.05787 | $0.05787 | $0.07726 | 16 |
| Stable priority queue | Opus High | 1 → 1 | 0 | 363 | $0.08214 | $0.08214 | $0.09278 | 24 |
| Runner dependencies | Haiku Low | 1 → 1 | 0 | 7,967 | $0.01795 | $0.01795 | $0.03004 | 75 |
| Runner dependencies | Haiku Medium | 1 → 1 | 0 | 9,216 | $0.02439 | $0.02439 | $0.06036 | 98 |
| Runner dependencies | Sonnet Medium | 1 → 1 | 0 | 2,194 | $0.20739 | $0.20739 | $0.22260 | 47 |
| Runner dependencies | Sonnet High | 1 → 1 | 0 | 3,586 | $0.23734 | $0.23734 | $0.29096 | 63 |
| Runner dependencies | Opus Medium | 1 → 1 | 0 | 1,872 | $0.50304 | $0.50304 | $0.97288 | 83 |
| Runner dependencies | Opus High | 1 → 1 | 0 | 2,960 | $0.57838 | $0.57838 | $1.21134 | 102 |

One draw per setting and task can show a trade-off on that delivery. It cannot establish a general benefit from raising or lowering effort. The current effort defaults stay in place.

## Could the release gate spot defects?

Across 130 distinct case and submission trees, the release gate accepted 115 oracle-correct and 0 oracle-defective results. It rejected 14 submissions that also failed final checks and one submission that passed the held-out checks. The release-only failure was a ledger vector mismatch. This diagnostic compares the gate to the independent final checks. The overall workflow must pass both. Identical submitted trees are counted once per case here. These counts describe the frozen tasks and observed submissions.

## Which effort used less?

- **Haiku**. Low passed 2/2 after any repair at $0.02012. Medium passed 2/2 at $0.02709. On the same cases, the higher setting cost 34.6% more at the observed cache mix and 93.3% more when priced cold.
- **Sonnet**. Medium passed 2/2 after any repair at $0.23935. High passed 2/2 at $0.27628. On the same cases, the higher setting cost 15.4% more at the observed cache mix and 28.7% more when priced cold.
- **Opus**. Medium passed 2/2 after any repair at $0.56091. High passed 2/2 at $0.66052. On the same cases, the higher setting cost 17.8% more at the observed cache mix and 24.2% more when priced cold.

For context, 2 of 6 alternate-setting costs fell within the range observed on repeat runs at the configured default effort. This uses only direct runs on the same case with conditional review and the same task prompt. Those repeats are already counted in their original panels. The ranges are descriptive and the alternate setting still has one draw per case.

## Scope and accounting

- The programme used 176 model stages with 1160 distinct request identities and 16,021,842 retained tokens. Its estimated usage was $29.28335 at the observed cache mix and $55.34922 with all input priced cold. The matched table excludes qualification, the effort panel and unmatched blocks. The programme figures include those stages. Check the ledger below for any unreconciled or incomplete stage.
- Solvers received the visible task in a reset, unprivileged Linux workspace. Case commands had no network, host mounts, prior workspaces or oracle access. The sole active model used an explicit ID and effort setting. An SDK tool routed the work into a one-vCPU, 1 GiB guest. The routing parent could wait on a fresh worker and then inspect that worker’s actual files.
- Each case had a correct reference and a faulty starter. All nine references passed both release and final checks. All nine starters failed both. The grader shuffled sealed submissions under opaque identifiers and locked results before joining model, effort, timing or price. The operator knew the schedule. These are reused private task packets. The transport applied the same time limits and each owner saw the cost-first instruction and its review obligation. The prompts omitted the clock deadline, and only the routing parent saw the model price menu.
- Cost estimates use 10 December 2026 Standard rates per request, including the 5-minute or 1-hour cache-write rate, cache reads, reasoning within output and Haiku’s 100,000-input-token boundary. Wall time includes actual verification and finishing. The estimate covers SDK model activity. It excludes deterministic grading, guest operations and the coordinating conversation. Shared allowance percentages cannot be attributed to individual arms. [Provider prices](https://platform.claude.com/docs/en/about-claude/pricing) · [Subscription billing for the SDK](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan)

| Accounting scope | Stages | Requests | Observed estimate | All-cold estimate | Unreconciled stages |
| --- | ---: | ---: | ---: | ---: | ---: |
| Model qualification | 3 | 6 | $0.01648 | $0.01562 | 0 |
| Completed workflows across both panels | 173 | 1154 | $29.26687 | $55.33360 | 0 |
| Stages outside completed workflows | 0 | 0 | $0.00000 | $0.00000 | 0 |
| All metered activity | 176 | 1160 | $29.28335 | $55.34922 | 0 |

One ledger receipt contained Unicode line separators inside a JSON string. A line reader mistook them for record boundaries. Reading literal newline delimiters recovered every receipt and the original submitted files without another model call. That Haiku workflow includes 44 seconds from receipt completion through operator recovery and verification.

The first unscored Haiku qualification returned two request IDs and exact stage totals. Both prompts were below its price boundary. Its per-request final output split was unavailable. The price is determined by the aggregate within that single band.

[Frozen test and decision rule](claude-confirmation.md) · [Machine-readable study aggregates](../docs/results.json)
