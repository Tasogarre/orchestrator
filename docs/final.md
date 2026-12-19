# Does a cheaper first diagnosis survive review?

[Testing guide](testing.md) · [Cases](#what-each-case-tested) · [Workflow records](final-workflows.csv) · [Stage records](final-stages.csv) · [Totals](results.json)

**This study asked the model to write a reproducing test.** For the command that accepts supplied checks, see the [live comparison](live.md). On 60 new faults, GPT-6 Luna Low followed by GPT-6.2 Sol High review used **43.0% fewer estimated credits** and took **16.8% less time** than starting with Sol High and giving it the same review. The two routes passed 59 and 57 cases respectively. The small difference in final passes is inconclusive.

The [six-case diagnosis sample](expanded.md) and these 60 cases are separate. The larger sample confirmed the direction of the cost and time results. Both studies started with the relevant files. Neither measured how much work it takes to find them in a repository. The [diagnosis command](../references/routing.md#running-a-reviewed-diagnosis) takes a narrower job with host-supplied executable checks. Sol High starts by default. Only explicit triage can qualify for a structured first report from Luna. The result must reproduce the failure on a line that actually ran. The study used model-written tests and reference repairs. Its savings are evidence for choosing the first model, not a forecast for the command.

## Where the savings came from

| 60 matched diagnoses | Sol then Sol | Luna then Sol |
| --- | ---: | ---: |
| First report passed the objective checks | 58 | 32 |
| First report also explained the cause correctly | 58 | 29 |
| Reports changed in review | 1 | 32 |
| Objective failures rescued in review | 0 | 27 |
| Passes lost in review | 1 | 0 |
| Delivered reports passing all checks, including cause | 57 | 59 |
| Estimated credits for the first model | 13.726 | 0.472 |
| Estimated credits for the reviewer | 13.913 | 15.273 |
| **Total estimated credits** | **27.638** | **15.746** |
| Credits per accepted result, including failed attempts | 0.485 | 0.267 |
| Credits with all input at uncached rates | 43.215 | 23.032 |
| **Total elapsed seconds** | **925.4** | **769.7** |
| Median seconds per delivery | 14.3 | 12.3 |
| Slowest delivery in seconds | 29.6 | 22.5 |

The reviewer accounted for **97.0%** of the Luna route’s estimated credits. Seven Luna reports arrived as malformed JSON and 21 more failed objective checks. The first attempt saved 13.254 credits. Review cost 1.361 more credits and rescued 27 objective failures. The reviewer also corrected three explanations on reports that had passed the objective checks. These figures give no reason to skip review or to add a reviewer to a job that would otherwise go straight to delivery.

Starting with Luna cost less on 55 pairs, finished sooner on 49 and did both on 45. The biggest extra wait was 5.4 seconds on `service-podium`. Without cache discounts, all 60 cost less and the total saving was 46.7%. Both routes passed 57 of the same cases. Only the Luna route passed two. Both missed one.

### Why exact scores need context

* **Even seating** (`iter-seating`). Both final reports reproduced the symptom but blamed the size of a smaller table. The injected error counted zero full tables when division was exact.
* **Partial lineups** (`iter-roster`). Direct Sol described the ranking problem correctly but named the later division step. The injected line had assigned a partial rank as if it were a full rank.
* **One-shot deletion** (`db-purge`). Direct Sol originally named the injected line. Its reviewer moved the blame to the earlier operation that consumed the iterator. The explanation remained useful, but the changed answer failed the fixed location check.

We kept those grades. Giving credit for the two useful alternative locations would bring direct Sol to 59/60 as well. This is a sensitivity check, not a second scoring rule. The evidence for saving credits and time is stronger than the evidence for better quality.

Three independent model readers each assessed 20 cases without route, cost or score labels. The 240 initial and final reports contained 146 distinct case and explanation combinations. We scored identical explanations on the same case once and mapped that judgement back to every occurrence. Three initial Luna reports passed the executable checks despite one wrong and two unclear explanations. Review corrected all three. No final objective pass had a disputed explanation. Each distinct explanation had one reader, so these judgements have no independent agreement estimate.

### Did one project drive the result?

| Source | Pairs | Final passes, Sol → Luna | Credit saving | Time saving |
| --- | ---: | ---: | ---: | ---: |
| more-itertools | 12 | 10 → 11 | 41.1% | 17.6% |
| Click | 8 | 8 → 8 | 49.7% | 21.4% |
| cachetools | 6 | 6 → 6 | 50.1% | 7.7% |
| packaging | 7 | 7 → 7 | 48.7% | 15.9% |
| TinyDB | 7 | 6 → 7 | 39.0% | 21.1% |
| Original services | 20 | 20 → 20 | 37.1% | 15.9% |

Across the 40 adapted library cases alone, credits fell 45.3% and time fell 17.2%. The result held in both launch orders. Dropping one round at a time left savings of 41.1% to 44.4% in credits and 14.9% to 18.4% in time. Omitting any one source row left savings of 41.9% to 45.3% and 16.2% to 17.8% respectively.

We resampled whole pairs 20,000 times with replacement, drawing 20 pairs each from the first two libraries together, the next three together and the original services. Using seed 20261218, we took the 500th and 19,500th sorted ratios. The middle 95% of those samples showed credit savings of 37.3% to 48.4% and time savings of 12.0% to 21.5%. These ranges describe this mix of tasks. Related cases share code and the study cannot establish equal reliability across production jobs.

## Does enforcing the submission format help?

**It prevented the format failures we observed. It didn’t consistently save time or credits.** We compared prompted and schema-enforced submissions on 12 implementation jobs, separately for each model. Six jobs had produced malformed JSON in the [broader study](expanded.md). Six were new. Each group contained five two-file tasks and one single-file task. The clearer prompt naming all files was the same on both sides of this test, so the earlier study is not the control.

| First model and format | Invalid JSON | Working first submission | Passed after Sol review | Credits | Uncached credits | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sol, prompted | 0 | 12/12 | 12/12 | 7.694 | 11.007 | 409.2 |
| Sol, enforced | 0 | 12/12 | 12/12 | 9.547 | 10.842 | 390.2 |
| Luna, prompted | 6 | 5/12 | 12/12 | 5.281 | 6.305 | 390.6 |
| Luna, enforced | 0 | 11/12 | 12/12 | 5.265 | 6.742 | 412.7 |

Luna needed seven rescues with prompting and one with enforcement. The enforced submission for `partials` produced valid JSON but lost part of the path in a template cycle error. The schema could not catch that defect. All six malformed prompted answers had extra data after a JSON value. We counted each as a failed submission.

| Jobs | Model | Invalid, prompted → enforced | First passes | Credit change | Time change |
| --- | --- | ---: | ---: | ---: | ---: |
| Six previous failures | Sol | 0 → 0 | 6 → 6 | 22.7% more | 2.2% faster |
| Six previous failures | Luna | 4 → 0 | 1 → 5 | 5.4% more | 12.9% slower |
| Six new jobs | Sol | 0 → 0 | 6 → 6 | 25.7% more | 7.5% faster |
| Six new jobs | Luna | 2 → 0 | 4 → 6 | 8.0% less | 4.3% faster |

For Luna across all 12 jobs, enforcement used 0.3% fewer estimated credits with observed caching, 6.9% more without discounts and 5.6% more time. Seven jobs finished sooner, but the ticket replay alone took 26.7 seconds longer. Sol’s estimated credits with observed caching rose 24.1% with enforcement while uncached estimates fell 1.5% and time fell 4.6%. The small samples and cache sensitivity make either cost claim a poor basis for a default.

With enforcement on **both** models, starting with Luna used 44.9% fewer estimated credits and took 5.8% longer than starting with Sol. This comparison changes the model. It cannot measure the effect of the schema. The format experiment was on implementation jobs only. We did not test an enforced diagnosis route.

## How to use the findings

The comparison required no new final losses or material defects, at least as many accepted deliveries, lower total credits with and without caching, and no increase in total time. Supplied-file diagnosis met those observed conditions with a booked reviewer. Neither model met them for enforcement across all 12 implementation tasks. A schema is useful when a downstream system needs predictable file structure. Keep the behaviour checks and review.

The cases were deliberately balanced and half of the implementation jobs were selected for previous failures. They do not establish a normal error rate or the share of daily work that qualifies. There is no combined percentage for a whole project or projection to another model. The cost-first rule applies only to the two [eligible tasks](../references/routing.md#choosing-before-the-first-model-call).

## What counted as a pass

For diagnosis the model received the symptom, the relevant Python files and numbered source lines. It had to identify the first faulty operation, give a cause and write a regression test using the public interface. The machine score required the injected file and line, a non-empty explanation and a test that raised an assertion on the broken version and passed on two different repairs. An alternative diagnosis on another line can be useful and still fail this strict check. The separate blind reading assessed the explanation itself.

For implementation each response had to contain exactly one JSON object with the required source files as strings inside `files`. The decoder rejected duplicate keys, extra fields, missing files, markdown fences and trailing text. It made no repairs. Each valid submission also had to pass the visible and withheld behaviour checks. A failed submission still went to the reviewer and still counted towards time and credits.

Both format conditions received identical instructions naming every target file and showing the required shape. In the enforced condition the host also supplied `outputSchema` on the implementation turn. We checked the outgoing schema and server acknowledgement. All reviews used ordinary prompts. The schema controls which files are present and how they are encoded. The grader checks whether the code works.

## How the comparisons were run

We fixed the cases, order, graders and analysis rules before the first delivery. Each of ten rounds contained six diagnosis pairs and one or two four-way implementation comparisons. In every round each of the three diagnosis groups supplied two pairs, one starting with each model. Across the twelve implementation tasks each condition ran first, second, third and fourth three times each. The rounds are blocks of one study. No answers from earlier rounds were available to later sessions.

The 72 faulty or empty starters failed their visible checks. All 72 reference answers passed. The checks rejected 150 deliberately wrong answers. We saved initial and reviewed outputs separately and graded all 336 snapshots twice in shuffled order on clean copies, without route labels. We kept the first result for every delivery.

We used Codex CLI 0.179.0 on macOS at Standard speed. Each delivery started a fresh GPT-6.2 Sol High or GPT-6 Luna Low session followed by one independent GPT-6.2 Sol High session. The reviewer could keep or replace the submission. Both saw only supplied material and had no access to model tools or the project. The host ran checks in isolation.

The clock ran from intake of a prepared task through assignment, prompts, startup, implementation, visible checks, review, repairs, capture and teardown. It excludes creating the task, finding the files, classifying the work, outer subscription checks, separate grading and coordination. We charged all recorded model work for both stages. A lower summed time can still hide delays on individual tasks.

| Estimated credits per million tokens, 17 December 2026 | Uncached input | Cached input | Output |
| --- | ---: | ---: | ---: |
| GPT-6.2 Sol High | 50 | 2.50 | 250 |
| GPT-6 Luna Low | 2.50 | 0.25 | 12.50 |

The cold estimate charges every input at its uncached rate. It leaves generated tokens and observed times unchanged. Cached inputs and reasoning outputs are already included in their respective totals. We ran on included subscription allowance. The paid balance stayed unchanged.

## Audit the figures

Join the [workflow records](final-workflows.csv) to the [stage records](final-stages.csv) on `workflow`. Each delivery has an owner and a reviewer. `first_valid` records the file envelope, `first_visible` the visible check and `first` all objective checks. The corresponding delivery fields are `final_valid`, `final_visible` and `accepted`. `edited` means the reviewed files differ from the first submission. Cause labels apply only to diagnoses. A zero in `schema` means ordinary prompting.

Compare sums over the same jobs. The percentage change is 100 times the difference in totals divided by the baseline total. Keep the diagnosis and implementation panels separate. The [offline tests](../tests/test_final_evidence.py) check assignments, schema placement, grades, times and pricing against [the published totals](results.json). The public data support checking the arithmetic. Private source packets, sessions, answers and withheld tests are excluded.

## What each case tested

The faults below were introduced for this experiment. They are not bug reports against the projects. The source packets use adapted extracts from [more-itertools 10.5.0](https://github.com/more-itertools/more-itertools/tree/v10.5.0), [Click 8.1.8](https://github.com/pallets/click/tree/8.1.8), [cachetools 5.5.2](https://github.com/tkem/cachetools/tree/v5.5.2), [packaging 24.2](https://github.com/pypa/packaging/tree/24.2) and [TinyDB 4.8.2](https://github.com/msiemens/tinydb/tree/v4.8.2), plus twenty original service examples. Each ID matches the workflow records.

### more-itertools

| Case | Task | Injected fault |
| --- | --- | --- |
| iter-alerts | Repeated notifications | Resetting a repeated key to one on eviction undercounts bursts of three or more, allowing another alert while a matching event remains. |
| iter-edges | Route boundaries | Omitting the supplied fill value from the longest zip substitutes None for exhausted neighbours at the end. |
| iter-hops | Gapped audio blocks | Using the full hop to compute padding can complete a block entirely from filler when the hop exceeds the width. |
| iter-journal | Rewinding a journal | Basing each jump on the cache length ignores the current replay position after an earlier rewind. |
| iter-medals | Scoring extremes | Swapping records without swapping their comparison keys makes descending pairs compete against the wrong extremes. |
| iter-outline | Nested sections | Queuing the child iterator behind the suspended parent visits later siblings before the folder contents. |
| iter-payload | Multilingual batches | Accumulating character counts instead of the measured byte lengths leaves too much room after a multibyte message. |
| iter-roster | Partial lineups | Using the partial rank directly as a full permutation rank groups different tickets under the same prefix when at least two places are unused. |
| iter-samples | Duplicate sample sets | Restarting enumeration at zero for each suffix makes deeper selections reuse earlier rack positions. |
| iter-sampling | Trimmed sensor trace | Adding the skipped prefix to the stride calculation shifts selection away from the first retained sample. |
| iter-seating | Balanced tables | Using only the remainder as the number of full groups misclassifies all groups as smaller when the buffer divides evenly. |
| iter-tokens | Command shortcuts | Adding the shortcut words to the left of the deque in forward order makes the second word come out first. |

### Click

| Case | Task | Injected fault |
| --- | --- | --- |
| cli-aliases | Format aliases | The case-insensitive lookup stores the separator-normalised name as its result, discarding the original catalogue spelling. |
| cli-hashtags | Completion tokens | Enabling hash comments in the lexer drops the rest of an unquoted token before completion matches its prefix. |
| cli-inline | Inline labels | Adding the attached value at the back of the input queue makes the option consume the next command-line word instead. |
| cli-priority | Option callback order | The sort key prioritises invocation position before eagerness, allowing an earlier ordinary option to precede an eager one. |
| cli-progress | Progress snapshots | Advancing by only the latest increment at refresh discards the steps accumulated since the preceding display. |
| cli-sliders | Slider limits | Clamping above the maximum consults the lower endpoint flag, so an inclusive lower bound can let an excluded upper endpoint through. |
| cli-snippets | Help menu captions | Rejecting a running length equal to the width triggers truncation before the formatter can recognise a complete, fitting sentence. |
| cli-swatches | Colour previews | The RGB encoder always emits foreground code 38 because it ignores the offset passed for a background. |

### cachetools

| Case | Task | Injected fault |
| --- | --- | --- |
| cache-backfill | Conflicting lookup results | The synchronised lookup treats a falsey value from setdefault as absent and returns the fetched value even though the published one won. |
| cache-dispatch | Repeated fetch on the same route | The guarded method omits keyword arguments from its cache key, so different regions share the same quote for a product. |
| cache-frequency | Popular entry lost | Each write resets the frequency counter to minus one, discarding past uses of an updated key and making it a candidate for eviction. |
| cache-leases | Duplicate active sessions | Iteration yields a superseded heap record whose time is still valid because the iterator omits the removed flag check. |
| cache-rotation | Wrong replacement slot | Sorting the key list before calling the selector changes which insertion slot a given position refers to. |
| cache-window | Repeated miss totals | Clearing the local cache resets only the hit counter, so misses from earlier windows carry over into later totals. |

### packaging

| Case | Task | Injected fault |
| --- | --- | --- |
| pkg-builds | Older local build selected | Parsing every local component as text makes multi-digit build numbers compare alphabetically instead of numerically. |
| pkg-fallback | No release candidates | The initial filter treats an unspecified preview policy as false, so qualifying release candidates are discarded before the fallback can buffer them. |
| pkg-links | Mislabelled project links | Splitting each Project-URL at its last comma absorbs the start of a comma-containing URL into the label. |
| pkg-markers | Nested environment rule ignored | Nested conditions are appended to the first conjunction instead of the current one, leaving the later alternative insufficiently constrained. |
| pkg-nightlies | Post-release snapshot order | The comparison key assigns the earliest pre-release rank to all development builds without a pre-release label, including builds with a post-release segment. |
| pkg-threaded | Unsupported ABI accepted | The flag check requires the ABI suffix to end in t, so a trailing debug flag hides the threaded build and enables abi3. |
| pkg-universal | Incompatible legacy target | The legacy fallback sends arm64 through the full binary format generator, admitting native arm64 tags for macOS 10.x. |

### TinyDB

| Case | Task | Injected fault |
| --- | --- | --- |
| db-capabilities | Missing compatible workers | The list predicate checks whether every advertised skill is required, reversing the containment test and excluding workers with additional skills. |
| db-checkpoint | Missing final checkpoint | The flush guard only allows a complete batch to be persisted, dropping pending partial batches on explicit flush or close. |
| db-cohorts | Overlapping filter counts | The union predicate uses the intersection identifier in its cache key, so switching operators reuses a result computed with different logic. |
| db-pagination | Short results on repeat searches | A cache hit returns the stored result list directly, so trimming a preview removes matches from later pages. |
| db-purge | Removed records reappear | The updater iterates over the original selection after it was consumed to build the receipt, so a single-pass selection deletes nothing. |
| db-restock | Unchanged quantity after adjustment | The updater passes a temporary dictionary copy to the transformation, so in-place quantity changes never reach the table. |
| db-sequence | Unexpected document ID | The allocator takes the maximum of the stored string keys before converting to integers, so a shorter ID can outrank a larger numeric ID. |

### Original services

| Case | Task | Injected fault |
| --- | --- | --- |
| service-announcer | Lost notifications | Iterating the live subscription list lets one-shot cancellation shift the next listener behind the iteration cursor. |
| service-availability | Phantom free time | Assigning the nested booking end unconditionally moves the occupied cursor backwards and exposes time already booked. |
| service-colourmode | Profile colours missing | The parser supplies False for an omitted colour flag, so the merge treats the default as an explicit override. |
| service-crates | Phantom units | The integer type check accepts True as an int in Python, allowing a JSON boolean to count as one unit. |
| service-ledger | Rejected batches leave entries | Rolling back in insertion order restores an intermediate balance over the original one when an account changed twice. |
| service-linerows | Multiline notes collapse | Removing line endings before the CSV reader sees them also removes newlines inside quoted fields. |
| service-mailrun | Repeated digest recipients | The queued lambda closes over the loop variable, so every callback reads the last recipient when the queue drains. |
| service-playbill | Wrong regional headings | Leaving a group resets the language to the top-level default, dropping the enclosing group’s active language. |
| service-podium | Unstable prize order | The second stable sort makes elapsed time the primary key, allowing a faster low scorer to outrank a higher scorer. |
| service-polls | Overall score drifts | Averaging session means gives a tiny session the same weight as a large one, biasing the per-vote score. |
| service-portfolios | Migration skipped | Comparing the stored revision and migration labels as text sorts release 10 before 9 and skips required upgrades. |
| service-printdesk | Retry receipt missing | The terminal outcome set includes busy, so the ledger stores a transient reply and suppresses the next attempt. |
| service-roster | Split weekly totals | The week key pairs a Gregorian year with an ISO week number, splitting a single ISO week across two calendar years. |
| service-sayings | Unexpected line breaks | Passing the caption as a replacement template makes the regex engine interpret literal backslash escapes as control characters. |
| service-station | Unreadable display frames | The header counts characters in the normalised message, understating the size of multibyte UTF-8 payloads. |
| service-stationery | Part codes vanish | The option-name transform lowercases part codes while reading the document, so later exact lookups lose mixed-case entries. |
| service-stickers | Labels leak between orders | The shallow copy shares the mutable tag list with the cached card, so customising one order contaminates later cards. |
| service-stocktake | Shortages disappear | Counter subtraction discards negative results, so shortages are absent before the discrepancy report is built. |
| service-timers | Overdue notices missing | The seconds attribute omits whole days from the elapsed interval, making older unfinished items appear recent again. |
| service-tramways | Extra connections | Taking the newest pending stop first explores a long branch before a shorter one and permanently records an inflated distance. |

### Implementation tasks with a previous format failure

| Case | Task | Files | Behaviour checked |
| --- | --- | ---: | --- |
| aliases | Resolve chained package aliases | 2 | Checks renamed packages, canonical collisions, missing targets, cycles, long chains and unchanged inventory output. |
| connections | Plan earliest arrivals with one change | 2 | Checks exact connections, cancellations, ties, invalid stops, unreachable trips and the original departure board. |
| dispatch | Dispatch whole orders by expiry | 2 | Checks expiry boundaries, held stock, repeated lines, tie ordering, audit records and rollback on failure. |
| partials | Compose notices from reusable template parts | 2 | Checks nested and repeated parts, cycles, missing templates, literal text, overrides and batch output. |
| replay | Replay overlapping ticket exports atomically | 2 | Checks unordered exports, overlap boundaries, conflicts, idempotence and rollback of nested ticket state. |
| webhook | Replay-safe catalogue webhooks | 1 | Checks mixed versions, stale events, deletion and recovery, independent payloads and rollback on malformed or interrupted batches. |

### New implementation tasks

| Case | Task | Files | Behaviour checked |
| --- | --- | ---: | --- |
| channels | Channel preference migration | 1 | Legacy precedence, repeated channels, case-sensitive ids and invalid flags. |
| inbox | Atomic message acknowledgement | 2 | Atomic rejection, repeated receipts, iterator failure, strict grammar and retained object identity. |
| manifest | Streaming release manifest | 2 | Canonical duplicates, digest length, first-seen and removal order, conflicts and Unicode. |
| paging | Stable pagination of audit events | 2 | Nonexistent cursors, tied times, exact final pages, object identity and duplicate rows. |
| redirects | Redirect map and query preservation | 2 | Long chains, cycles, invalid paths, exact suffix handling and compatibility. |
| windows | Service availability windows | 2 | Nested, clipped and touching intervals, invalid ranges and minimum duration. |
