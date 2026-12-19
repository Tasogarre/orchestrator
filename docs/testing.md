# How we tested Orchestrator

[README](../README.md) · [Study totals](results.json) · [Research](../references/research.md)

## Which result answers my question?

| Question | Where to look |
| --- | --- |
| What happened when the released commands ran live? | [48 diagnoses and 12 builds](live.md), including first-pass results, review corrections and one interrupted attempt |
| How did the earlier build launcher perform? | [Six launcher pairs, three repeats and two checks on when the result applies](launch.md) |
| Can a cheaper model write its own reproducer and diagnose a fault? | [60 matched diagnoses](final.md#where-the-savings-came-from), with first attempts, review outcomes and disputed line numbers |
| Does a required file format make the code more reliable? | [12 jobs on both models, with and without a schema](final.md#does-enforcing-the-submission-format-help) |
| Would the same approach help with other tasks? | [Thirty coding jobs and five reversed repeats](expanded.md), including diagnosis, test generation, adapters, features and direct controls |
| Can another model repair a bug in an existing repository? | [Six repairs in Django, SymPy and youtube-dl](repository-repairs.md) |
| What if the host has already chosen the implementer? | [Six independent builds](#who-should-implement-a-small-build) with their [workflow](build-workflows.csv) and [stage](build-stages.csv) records |
| How much usage did the studies record? | [Retained token ledger](#how-many-tokens-went-into-testing) |

## How the current commands are checked

The [live study](live.md) ran both Orchestrator 1.9.0 commands with the same review obligation. It measured **12/12** accepted builds for both routes, and **46/48** diagnoses with Luna first versus **48/48** with Sol first. See the [workflow records](live-workflows.csv), [stage records](live-stages.csv) and [audit tests](../tests/test_live.py). The sections below distinguish live measurements from offline software checks.

The [current policy](../references/routing.md#choosing-before-the-first-model-call) uses the following offline checks. No new model calls enter the study.

| Test input | Expected result |
| --- | --- |
| Verified diagnosis with a booked review, including a forecast favourable to Luna | Sol High owns the report and a separate Sol High reviewer checks it once |
| Same diagnosis with host flag `--triage` | Luna Low submits a structured report with the same evidence and review requirements |
| Triage without verified source, a speed priority, or no local cost advantage | Sol High owns the report |
| A booking or triage flag inside the job JSON | Reject the job before launch |
| No booked review | The selector leaves review unassigned and both reviewed commands refuse the job |
| Four verified independent list functions with a booked review | Luna Low owns all four modules |
| Repository investigation or repair | Keep Sol High even with a favourable forecast |

Run the [offline examples](../references/acceptance-test.md#first-owner) without account access. The [selector tests](../tests/test_first_owner.py) remove each confirmation in turn and check that a local forecast cannot qualify an unsupported task. They also cover exact decimal delay limits, urgent work and equal-cost comparisons. The [build tests](../tests/test_build.py) check the four required filenames and the schema sent on the first turn.

The [diagnosis tests](../tests/test_diagnosis.py) use a text framing error. The “café” example returns a four-byte length where the receiver needs five. An ordinary ASCII example still works. Separate examples check what Python runs during import when it assigns a constant, evaluates a default argument or applies a decorator.

On supported macOS hosts the tests run the framing example in the sandbox with simulated model replies, reject a repaired starter and reject import failures. They check that an unused function’s body stays out of the trace. Other hosts skip the macOS runtime test. The suite also checks line numbering, result types, review correction, failure to reproduce and a changed result on replay.

These are functional tests. They add no live trials or token receipts to the studies below. The [diagnosis command](../references/routing.md#running-a-reviewed-diagnosis) selects a supplied check and verifies the named line ran. The live benchmark adds a hidden answer key and independent causal assessment. The earlier research exercise asked each model to write a test and name the injected line.

## Diagnosis and structured submissions

We ran [ten fixed rounds](final.md) with two separate questions. For 60 supplied faults, GPT-6 Luna Low followed by independent GPT-6.2 Sol High review used 43.0% fewer estimated credits and took 16.8% less time than starting with Sol High under the same review. The routes passed 59 and 57 cases after review. Direct Sol gave two useful diagnoses on different lines from the injected faults. The result supports a saving under the tested conditions. It does not establish superior quality.

On 12 different jobs, requiring a precise JSON file map eliminated six invalid Luna submissions. Both models passed every job after review with or without enforcement. The format change alone did not consistently reduce costs or time. See [all 72 cases](final.md#what-each-case-tested), [168 deliveries](final-workflows.csv), [336 model stages](final-stages.csv) and [offline checks](../tests/test_final_evidence.py). No study results are pooled across the two questions.

## Testing a broader selection rule

The [expanded comparison](expanded.md) covers 70 complete deliveries on 30 distinct tasks. Each approach got the same starting files and the same review obligation. Both passed 30/30 after verification. Selection used 26.3% fewer estimated credits and took 8.1% longer. The wider rule was experimental. Only reviewed builds and diagnoses that meet the [current requirements](../references/routing.md#choosing-before-the-first-model-call) can select Luna automatically.

The [workflow rows](expanded-workflows.csv) include all completed attempts and grades. Join them to the [stage rows](expanded-stages.csv) on `workflow` to include every implementation and booked review. The [offline checks](../tests/test_expanded.py) reconstruct the totals and verify repeat order, task coverage, model choice and review parity.

## Finding a fault in a repository

[Six paired repairs](repository-repairs.md) cover Django queries and forms, SymPy matrix operations and youtube-dl parsing and filename handling. Both implementers searched production source. We graded each patch before and after review against upstream regressions and new inputs. We keep these results separate from the small builds below because the work, tools and effort differ.

## Launching a reviewed build

[The launcher comparison](launch.md) measures both model calls, independent review, example checks and process startup for six matched pairs and three reversed repeats.

## Who should implement a small build?

We gave the same six jobs to **GPT-6.2 Sol High** and **GPT-6 Luna Low**. Each implementer worked alone. A fresh GPT-6.2 Sol High reviewer then checked the actual files, saw the visible test result and could repair the submission. We counted that step on both sides, including when Sol had written the code.

The question was whether switching the implementer could reduce the cost of a correct delivery without increasing total elapsed time. We chose the effort setting before using any of these six cases. We kept failed checks, repairs and slow runs in the totals.

| Task | Sol credits | Luna credits | Sol seconds | Luna seconds |
| --- | ---: | ---: | ---: | ---: |
| Stock records | 0.690 | 0.196 | 30.9 | 17.7 |
| Repeat orders | 1.138 | 0.177 | 80.8 | 15.5 |
| Sensor windows | 0.621 | 0.157 | 38.8 | 14.0 |
| Paired readings | 0.548 | 0.139 | 18.5 | 13.6 |
| Balance checks | 0.505 | 0.158 | 29.4 | 14.0 |
| Circular queues | 0.336 | 0.176 | 16.5 | 15.8 |
| **Total from unrounded data** | **3.838** | **1.003** | **215.1** | **90.6** |

Luna used fewer estimated credits and finished sooner in all six pairs. The totals fell by **73.9% in credits** and **57.9% in elapsed time**. Pricing every input token as uncached gives 5.723 credits for Sol and 2.184 for Luna, a **61.8%** reduction. The 24 stages recorded 149,181 tokens, including 77,975 on the direct route and 71,206 on the Luna route.

**Review changed one result.** Direct Sol passed 6/6 before review. Luna passed 5/6. On Balance checks, Luna returned values where the contract required indices. The visible example had no balance point, so both answers looked the same. The independent reviewer corrected the implementation and both routes finished at 6/6. For a discriminating example, `[2, 9, 2]` should return `[1]`, not `[9]`.

**How sensitive is the result?** The direct Repeat orders review spent 60.8 seconds revising an already passing submission. Dropping that entire pair leaves a 69.4% credit reduction and 44.1% less time. Dropping any one pair leaves savings of 69.4–76.4% and a time reduction of 44.1–62.3%.

We resampled six whole pairs with replacement 10,000 times using seed 20261218. The middle 95% of ratios of Luna totals to Sol totals spanned 0.198–0.358 for credits and 0.276–0.694 for time. These intervals describe variation across these tasks. They cannot capture variation from repeating a task or establish equal quality beyond the checks.

The [selector](../scripts/first_owner.py) uses this result only for a comparable fresh build with an existing independent finish. The six jobs share one task shape and each route ran once per job. The findings do not establish a benefit for repository changes, concurrent work, other models, a warm session or an unreviewed implementation.

## Catching an index error

A balance point has the same sum on its left and right. The caller wants every zero-based position in order. The [worked example](examples/balance_indices.py) keeps the position and value separate. It uses the value for the two running sums and appends the position to the result.

| Input | Expected indices | What this catches |
| --- | --- | --- |
| `[2, 9, 2]` | `[1]` | Returning the middle value `9` or the one-based position `2`. |
| `[7]` | `[0]` | Skipping a valid match at the first position. |
| `[0, 0, 0]` | `[0, 1, 2]` | Returning only the first match or collapsing duplicates. |
| `[3, 1, 3, 2]` | `[]` | Inventing a match when none exists. This case alone missed the bug. |

Give the implementer the examples before work begins. In the isolated grader, pass the submitted function to `check_balance_indices`. The check rejects the original submission and accepts the repaired one. The [offline regression tests](../tests/test_balance_indices.py) also compare the example implementation with independent slice sums.

**Additional verification after scoring.** We replayed each of the 12 submissions before and after review on all 19,531 lists of length zero through six with values from −2 to 2. Four functions per submission gave 937,488 checks at each stage. Before review, 9,364 inputs exposed the same balance-index bug. After review, all 937,488 checks passed. This replay added no new model runs and left the blind scores unchanged.

## The six jobs

Each job supplied four separate Python 3.9 modules with an empty `solve(xs)` function. Every function had to return a list, leave its input intact, handle an empty list and reject non-integers, including booleans, with `ValueError`. The specification fixed the interface, module boundaries and output order.

| Job | The four behaviours we checked |
| --- | --- |
| Stock records | Indices of strict new highs and lows, running range, distance above the running minimum. Ties must never set records. |
| Repeat orders | Earlier and later counts of the same value, indices of last occurrences in order, first index for each value. |
| Sensor windows | Sum and median of every complete sliding triple, then strict interior peaks and troughs. Endpoints and plateaux cannot qualify. |
| Paired readings | Sums and maxima of non-overlapping pairs, then even and odd positions. Drop an unmatched tail only for the pair operations. |
| Balance checks | Exclusive prefix and suffix sums, indices with equal sums on both sides, sum of all other positions. |
| Circular queues | One-step left and right rotations, next minus current, matches with the previous value. Wrap at both ends, including a singleton. |

For example, the visible input `[3, 1, 3, 2]` in **Paired readings** must produce `[4, 5]`, `[3, 3]`, `[3, 3]` and `[1, 2]` respectively. An implementation that silently discards the last item of every odd-length list can pass this example. The hidden suite also checks odd lengths.

### How the checks earn trust

1. Run each visible example against the empty starter and require it to fail. Run the reference implementation against both visible and hidden checks and require it to pass.
2. Introduce two faults separately in each module. Accept booleans as integers, or return an empty result whenever a negative number appears. All **48 faulty submissions** passed the visible example and failed the hidden checks. These controls test input handling. They cannot guarantee coverage of every algorithmic mistake.
3. Check ten withheld integer lists and four invalid lists per module. Include negatives, repeated values, empty and singleton lists. Check output type, elements, order and input preservation. Expected values come from the reference implementations.
4. Grade both the original and reviewed snapshots in random order on clean copies without route labels. Lock the verdicts before joining them to timings and usage. A delivery passes only if all four modules pass every check.

### What a run includes

The host assigned the implementer directly. Each fresh Standard session received the same brief, starter files, public example, JSON submission format and notice that the harness owned review. Models had no shell, project access or access to hidden checks. The isolated grader denied network access. We alternated which implementer went first and ran one workflow at a time.

The clock covers both model calls, startup, transfer and visible checks. Credits cover all model work on each route. Shared preparation, qualification, blind grading and the coordinating conversation sit outside the comparison. There was no paid routing call. This measures a host assigning work before launch. It cannot show how often an existing chat will follow the skill.

For each stage we used the [17 December 2026 Standard rate table](../references/owner-study.md#question-and-controls). Per million uncached input, cached input and output tokens, Sol cost 50, 2.5 and 250 estimated credits. Luna cost 2.5, 0.25 and 12.5. We subtract cached tokens from input before pricing uncached input. The cold calculation prices all input as uncached. These subscription runs establish no cash saving.

## What else did we test?

| Question | Finding and evidence |
| --- | --- |
| Does splitting a build four ways help? | [Single owner and four-worker comparison](../references/owner-study.md) tested simultaneous workers, a single implementer and a coordinator. The four-worker route needed integration and did not consistently beat direct work. |
| Can a forecast prove savings? | [Nine matched jobs](../references/guardrail-study.md) kept Sol on both sides. This tests the fallback. It cannot measure a benefit from Luna. |
| When does review help? | [Repository, coding and screenshot tests](../references/subscription-study.md) include a CLI failure missed by the ordinary suite and the cost of repairs. |
| Who should request review? | [Claude 5.5 coding study](../references/claude-subscription-study.md) and [review ownership test](../references/duplicate-review-study.md) showed why the task itself must say when the harness has booked a review. |
| Which results are historical? | [September diagnostics](../references/evaluation.md) studied GPT-6 on two selected tasks. They were **not executions of the published automatic-routing skill**. [External research](../references/research.md) is separate from our measurements. |

## How many tokens went into testing?

**401,609,769 retained tokens** through 19 December 2026. Each row covers a distinct group of records. The six small builds and six repository repairs are included in their respective rows.

| Records | Tokens |
| --- | ---: |
| September GPT research and testing | 345,097,261 |
| December Codex coding, repository and visual studies | 21,776,993 |
| Claude 5.5 coding and effort study | 16,021,842 |
| Claude review ownership | 4,925,194 |
| Single-owner and team comparisons | 2,027,082 |
| Routing and matched-build evaluations | 744,123 |
| Repository repair evaluation | 2,967,105 |
| Launch and confirmation studies | 3,539,130 |
| Installed launcher check | 11,026 |
| Expanded workload study | 892,274 |
| Diagnosis and structured submissions | 2,127,540 |
| [Released commands](live.md) | 1,480,199 |
| **Retained subtotal** | **401,609,769** |

The [released commands](live-stages.csv) contribute only their 238 metered stages. The missing turn has no assigned usage.

The December Codex row combines three separate sets of receipts (9,837,945 + 6,727,498 + 5,211,550). The public [owner stages](owner-stages.csv) account for 1,986,919 tokens, plus 40,163 in separately metered qualification and other unscored activity. The [forecast stages](guardrail-stages.csv) and [matched builds](build-stages.csv) account for 359,233 tokens together. The remaining 384,890 in the routing subtotal come from privately retained optimisation and qualification records. The public CSV files alone cannot verify these additional amounts.

The [launch stages](launch-stages.csv) account for 218,154 tokens. A further 3,320,976 metered tokens cover related comparisons, confirmation and qualification outside the paired launcher results.

The separate installed launcher check verified one implementation and review after installation. Its 11,026 tokens add no benchmark pair. The [expanded stages](expanded-stages.csv) account for all 892,274 tokens in that study, including repeats. The two additional selector comparisons described in the [launcher report](launch.md#where-the-launcher-result-applies) are already included in the launch and confirmation row.

The [final study stages](final-stages.csv) cover 1,512,103 tokens for diagnosis and 615,437 for the submission comparison. The row includes each owner and reviewer once. Offline replay and the separate reading of explanations add no model tokens to that row.

The [repository repair stages](repair-stages.csv) account for 1,925,386 tokens. A further 1,041,719 metered tokens cover qualification and optimisation outside the six-pair comparison.

We counted reported usage on failed attempts and qualification work where recorded. For repeated cumulative usage events we counted the increase only. Cached input is part of input, and reasoning is part of output. We didn't add either twice.

This is a lower bound on recorded research and optimisation work, not a lifetime total. Coordinating conversations, design, missing archives and unmetered work are excluded. Some early attempts had no final usage record. Unknown usage remains unknown.

## Check the arithmetic

From the repository root, run the offline suite.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

For the small builds, join [workflow rows](build-workflows.csv) to [stage rows](build-stages.csv) on `workflow`. Each has one implementer and one reviewer. `first` and `accepted` record the two grades. `wall` covers the whole delivery in seconds. The [offline tests](../tests/test_paired_builds.py) reconstruct credits, timing and acceptance from the rows. [Results](results.json) also contains the wider study totals. Raw sessions and withheld fixtures stay private, so the published data supports an arithmetic audit, not a full benchmark rerun.
