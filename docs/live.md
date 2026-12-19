# Does the released workflow save credits?

[Testing guide](testing.md) · [120 attempts](live-workflows.csv) · [239 stage records](live-stages.csv) · [Totals](results.json)

**Reviewed builds passed the cost, time and quality checks. Diagnosis saved credits and time on the metered pairs but missed the quality requirement.** We ran both commands from Orchestrator 1.9.0 on 19 December 2026. The baseline started with GPT-6.2 Sol High. The alternative started with GPT-6 Luna Low. Both required a separate GPT-6.2 Sol High review.

| Workload | Accepted starting with Sol | Accepted starting with Luna | Decision |
| --- | ---: | ---: | --- |
| Four-module Python builds | 12/12 | 12/12 | All 12 cost less with Luna. Eleven finished sooner. |
| Supplied Python diagnoses | 48/48 | 46/48 | One report named the wrong line. One attempt stopped before review. |

Across the 59 fully metered pairs, the commands used **52.9% fewer estimated credits and 14.8% less elapsed time** with Luna first. Total tokens fell only 0.9%. Most of the saving came from moving the first pass to a cheaper model. Even without cache discounts, the estimated credit saving was 47.4%.

**How this informs routing.** The [current selector](../references/routing.md#choosing-before-the-first-model-call) keeps Luna first for eligible builds and starts diagnosis with Sol by default. A host can opt into Luna for preliminary triage. All diagnoses here required exact lines, so these figures cannot predict savings for a separate triage workload.

## Why two diagnoses missed the mark

- **Lineup ranking.** The code assigned a partial permutation rank directly to a full permutation counter on line 23. The reviewed explanation traced the resulting error to division on line 25. A blind reader accepted its reasoning. The benchmark required the first faulty operation and kept the location failure. The runner's replay succeeded because line 25 really did run. A successful replay alone cannot establish the cause.
- **Package dimensions.** Attempt 66 stopped during the first turn. The launcher reported an error or a model change without enough detail to distinguish them. No report or usage receipt arrived and no review ran. We stopped, rechecked the host, model identities, allowance and previous receipts, then ran only the untouched pairs. We counted the failed attempt and never retried it.

Across all 48 diagnoses the direct route took 638.3 seconds and the alternative took 559.2 seconds to return or stop. The timing comparison below uses the 47 fully measured pairs so an early stop cannot improve the result. Across those pairs the cost per accepted diagnosis was 0.425 estimated credits with Sol first and 0.210 with Luna first, including the cost of the wrong-line answer.

The 48 direct attempts used 20.444 estimated credits. The 47 measured Luna-first attempts used 9.645. The missing turn would need to consume about 10.799 credits to erase that difference. Its actual usage is unknown. We cannot state an exact saving for all 48 pairs.

## What if the work usually gets no independent review?

The first Sol answer gives a useful comparison when review is optional. On the 47 metered diagnoses, Sol’s first stage cost 8.938 credits and passed 46 times. The full Luna and Sol route cost 9.645 credits and passed 46 times. That is **7.9% more** than Sol’s first stage alone. Across 12 builds the full route cost 2.383 credits versus 3.250 for the first Sol pass, or **26.7% less**, with all 12 passing either way.

The launcher recorded 290.9 seconds through the first Sol diagnosis submissions and 544.9 seconds for both stages with Luna first. For builds the corresponding totals were 179.2 and 200.2 seconds. These internal timings exclude launching the command itself.

These first stages were recorded inside reviewed jobs. They do not measure a separate unreviewed workflow. In particular, the first submission had no chance to benefit from review or correction. Never add a review solely to qualify for a cheaper model.

## Where the savings came from

The cost and time tables use only the pairs with complete receipts on both sides. A positive percentage means Luna followed by Sol used less. A negative percentage means it used more. The combined row describes the mix in this study.

| Jobs | Pairs | Credits, Sol first → Luna first | Saving | Saving without cache discounts | Seconds, Sol → Luna first | Time saved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All diagnoses | 47 | 19.972 → 9.645 | 51.7% | 46.0% | 625.8 → 554.0 | 11.5% |
| Library extracts | 24 | 10.858 → 5.171 | 52.4% | 45.7% | 331.8 → 294.9 | 11.1% |
| New incidents | 23 | 9.114 → 4.474 | 50.9% | 46.3% | 294.0 → 259.1 | 11.9% |
| Builds | 12 | 5.542 → 2.383 | 57.0% | 52.2% | 261.7 → 202.5 | 22.6% |
| Combined | 59 | 25.515 → 12.028 | 52.9% | 47.4% | 887.5 → 756.4 | 14.8% |

| Jobs | 95% interval for credit saving | 95% interval for time saved | Cheaper pairs | Slower pairs | Biggest delay |
| --- | ---: | ---: | ---: | ---: | ---: |
| All diagnoses | 46.1% to 56.8% | 8.7% to 14.4% | 46/47 | 4/47 | 1.2 s |
| Library extracts | 45.4% to 58.7% | 7.5% to 14.9% | 24/24 | 1/24 | 1.2 s |
| New incidents | 41.5% to 58.7% | 7.8% to 16.3% | 22/23 | 3/23 | 0.5 s |
| Builds | 46.0% to 65.7% | 15.4% to 29.8% | 12/12 | 1/12 | 0.7 s |
| Combined | 47.9% to 57.4% | 11.8% to 17.7% | 58/59 | 5/59 | 1.2 s |

### First submission and delivery

These counts include every scheduled attempt. The arrows show correct answers before and after review. A rescue is a failed first answer that passed after review. A regression is the reverse.

| Jobs | Pairs | Sol first | Luna first | Rescues, Sol / Luna | Regressions, Sol / Luna |
| --- | ---: | ---: | ---: | ---: | ---: |
| All diagnoses | 48 | 47 → 48 | 34 → 46 | 1 / 12 | 0 / 0 |
| Library extracts | 24 | 24 → 24 | 14 → 23 | 0 / 9 | 0 / 0 |
| New incidents | 24 | 23 → 24 | 20 → 23 | 1 / 3 | 0 / 0 |
| Builds | 12 | 12 → 12 | 12 → 12 | 0 / 0 | 0 / 0 |
| Combined | 60 | 59 → 60 | 46 → 58 | 1 / 12 | 0 / 0 |

### Model consumption

The table includes every stage with a reconciled receipt, including the metered side of the interrupted pair. Cached input and reasoning output are subsets.

| Model | Stages | Input | Cached | Output | Reasoning | Total | Estimated credits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sol High | 179 | 1,088,338 | 549,120 | 34,838 | 14,605 | 1,123,176 | 37.043 |
| Luna Low | 59 | 349,227 | 0 | 7,796 | 0 | 357,023 | 0.971 |

The 238 recorded requests account for **1,480,199 tokens**. The unmetered turn is excluded. The paid balance was unchanged at every recorded check.

### How sensitive was the result?

| Matched pairs | Credits saved leaving one block out | Time saved leaving one block out | Credits saved with Sol first / Luna first in the pair | Time saved with Sol first / Luna first in the pair |
| --- | ---: | ---: | ---: | ---: |
| All diagnoses | 49.4% to 52.9% | 9.8% to 12.9% | 48.5% / 54.3% | 12.5% / 10.5% |
| Library extracts | 49.2% to 54.4% | 9.6% to 13.2% | 50.6% / 54.0% | 12.7% / 9.6% |
| New incidents | 48.4% to 53.7% | 10.0% to 12.7% | 45.6% / 54.6% | 12.3% / 11.6% |
| Builds | 53.7% to 61.6% | 20.1% to 23.7% | 44.2% / 66.2% | 20.3% / 24.7% |
| Combined | 51.2% to 54.6% | 12.8% to 15.8% | 47.6% / 57.0% | 14.8% / 14.7% |

For diagnoses, the first three blocks saved 51.6% of estimated credits and 14.1% of time. The 21 metered diagnosis pairs after the interruption saved 50.7% and 8.9% respectively. The two completed diagnosis pairs early in block four remain in the main comparison.

Identical observed build scores are encouraging, but 12 pairs leave considerable uncertainty. Even treating them as independent, zero new losses in 12 trials gives a one-sided 95% upper bound of 22.1% on the chance of a new loss. The cases share a narrow contract. No claim of general quality equivalence follows.

## Reading the records

The [workflow records](live-workflows.csv) identify the case, order, host checks, independent grades and wall time for each attempt. A host pass means the supplied checks succeeded. Diagnosis requires both the exact location and a correct explanation. Builds must also pass hidden tests. The [stage records](live-stages.csv) give the model, effort, schema request, duration and usage of each stage. Blank accounting fields mean unavailable. For workflow 66 the model, effort and schema describe the requested turn. The initial session settings matched, but the model that handled the incomplete turn cannot be confirmed. The [results](results.json) include all-attempt counts under `installed_routes.panels.*.attempts`. Pair statistics alongside them use only matching complete records.

To check the figures offline, run `python3 -B -m unittest discover -s tests -p test_live.py -v` from the repository root. The tests reconcile the scheduled pairs and model assignments, reprice the stage records, reconstruct the grades and repeat the interval calculation.

## What counted as a correct result?

**Diagnosis.** Each job supplied a symptom, Python modules, a public entry point and named checks. Before the trial we ran the faulty version and two repairs, each changing the injected line. Each job had at least one wrong result and one passing control. All 125 checks passed on both repairs. The live host replays the mismatch and confirms the reported line executed, including during import. That is weaker than knowing the cause.

To score the benchmark we also required the exact file and injected line, a failing check and a correct explanation of the mechanism and its effect. Independent readers saw shuffled explanations without model, stage, cost or time labels. They could consult the code and reference fixes. Identical explanations on the same job received the same label. A vague, incorrect or unsupported account failed. An explanation pointing to a different line could be useful in practice and still fail this test.

**Build.** Each job requested four independent list functions. The command checked the supplied examples, result types, input preservation and rejection of a Boolean. We also tested each returned module on 80 unseen lists covering boundaries, negative values, repetitions, large integers and seeded random inputs. Additional probes required an unchanged input and a `ValueError` for a later Boolean, a string, a float and a missing value. All four modules had to pass. Every implementation that merely replayed its visible examples failed the hidden checks in a preflight control.

## How the comparison worked

We froze the cases, grading rules, executable versions, rates and running order before the first turn. Six blocks each contained four fresh diagnoses, four adapted diagnoses and two builds. Each job ran twice in succession. Within each block we split the jobs into five groups of two and reversed who went first within each group. There was no tuning between blocks. The first pair counts in the results.

Both arms ran the same [released commands](https://github.com/Tasogarre/orchestrator/tree/v1.9.0) through a host that checked the installed revision. Both started from identical prepared inputs. The direct arm used `--direct`. The selected arm used the verified scope flag. Luna received an enforced schema. Sol received JSON instructions. The comparison measures that whole choice. It cannot isolate the effect of the schema alone.

We used macOS and Codex CLI 0.179.0. Each owner and reviewer worked in a fresh Standard session without project access or tools. The independent Sol High reviewer could correct a report or repair the returned files. The host executed checks in isolated Python processes. We kept failures in the totals. No failed answer earned a replacement attempt.

The clock started before launching the command and ended when it exited. It includes validating the input, selecting the route, model startup, local checks, review, correction, replay and shutdown. Both arms exclude shared preparation, finding the relevant files, classifying the work, outer subscription monitoring, independent grading and coordination.

| Estimated credits per million tokens, 17 December 2026 | Uncached input | Cached input | Output |
| --- | ---: | ---: | ---: |
| GPT-6.2 Sol High | 50 | 2.5 | 250 |
| GPT-6 Luna Low | 2.5 | 0.25 | 12.5 |

We priced the recorded requests for both stages using the same frozen rates as the earlier study. Cached input is part of input. Reasoning tokens are part of output. The cold estimate prices all input at the uncached rate. A reduction in estimated credits can leave a subscription bill unchanged.

An incomplete pair prevents a full cost verdict for its panel. The matching rule excludes both sides of that pair only from the comparisons that require complete costs. The decision rule required no new failed delivery relative to direct Sol, lower total estimated credits at both prices and no increase in total elapsed time. We calculated savings as one minus the ratio of the two totals. For each comparison, we resampled complete pairs with replacement within each group 20,000 times using seed 19122026. The intervals give the 2.5th and 97.5th percentiles of those savings. They describe variation within these cases. Related code, repeated task types and changing service conditions limit what the intervals say about other projects.

The linked records let readers check the arithmetic. Raw sessions and private inputs are excluded. The study covers prepared inputs with an existing review obligation. Repository search, patching, interactive work, other model versions and the cost of adding a review to a previously unreviewed job fall outside this comparison.

## Cases and outcomes

These tables list both accepted and failed attempts. The 24 adapted diagnosis cases use selected Click, more-itertools, cachetools, packaging and TinyDB faults from the earlier [diagnosis study](final.md). A small adapter converted the public results to JSON. The other 24 are new, constructed incidents. Six contain faults in code that runs during import. The builds combine familiar transformations into new jobs with fresh hidden inputs.

### Library extracts

| Case | What the check covers | Sol first | Luna first |
| --- | --- | --- | --- |
| `library-b-fallback` | The initial filter treats an unspecified preview policy as false, so qualifying release candidates are discarded before the fallback can buffer them. | Passed | Passed |
| `library-a-samples` | Restarting enumeration at zero for each suffix makes deeper selections reuse earlier rack positions. | Passed | Rescued |
| `library-b-builds` | Parsing every local component as text makes multi-digit build numbers compare alphabetically instead of numerically. | Passed | Passed |
| `library-a-journal` | Basing each jump on the cache length ignores the current replay position after an earlier rewind. | Passed | Passed |
| `library-a-priority` | The sort key prioritises invocation position before eagerness, allowing an earlier ordinary option to precede an eager one. | Passed | Passed |
| `library-a-edges` | Omitting the supplied fill value from the longest zip substitutes None for exhausted neighbours at the end. | Passed | Passed |
| `library-b-cohorts` | The union predicate uses the intersection identifier in its cache key, so switching operators reuses a result computed with different logic. | Passed | Passed |
| `library-b-pagination` | A cache hit returns the stored result list directly, so trimming a preview removes matches from later pages. | Passed | Rescued |
| `library-b-nightlies` | The comparison key assigns the earliest pre-release rank to all development builds without a pre-release label, including builds with a post-release segment. | Passed | Rescued |
| `library-a-payload` | Accumulating character counts instead of the measured byte lengths leaves too much room after a multibyte message. | Passed | Rescued |
| `library-b-frequency` | Each write resets the frequency counter to minus one, discarding past uses of an updated key and making it a candidate for eviction. | Passed | Passed |
| `library-a-roster` | Using the partial rank directly as a full permutation rank groups different tickets under the same prefix when at least two places are unused. | Passed | Location |
| `library-b-leases` | Iteration yields a superseded heap record whose time is still valid because the iterator omits the removed flag check. | Passed | Rescued |
| `library-b-rotation` | Sorting the key list before calling the selector changes which insertion slot a given position refers to. | Passed | Passed |
| `library-a-sliders` | Clamping above the maximum consults the lower endpoint flag, so an inclusive lower bound can let an excluded upper endpoint through. | Passed | Passed |
| `library-a-alerts` | Resetting a repeated key to one on eviction undercounts bursts of three or more, allowing another alert while a matching event remains. | Passed | Rescued |
| `library-b-restock` | The updater passes a temporary dictionary copy to the transformation, so in-place quantity changes never reach the table. | Passed | Passed |
| `library-a-hops` | Using the full hop to compute padding can complete a block entirely from filler when the hop exceeds the width. | Passed | Rescued |
| `library-b-checkpoint` | The flush guard only allows a complete batch to be persisted, dropping pending partial batches on explicit flush or close. | Passed | Passed |
| `library-a-inline` | Adding the attached value at the back of the input queue makes the option consume the next command-line word instead. | Passed | Rescued |
| `library-b-dispatch` | The guarded method omits keyword arguments from its cache key, so different regions share the same quote for a product. | Passed | Passed |
| `library-b-window` | Clearing the local cache resets only the hit counter, so misses from earlier windows carry over into later totals. | Passed | Passed |
| `library-a-progress` | Advancing by only the latest increment at refresh discards the steps accumulated since the preceding display. | Passed | Passed |
| `library-a-snippets` | Rejecting a running length equal to the width triggers truncation before the formatter can recognise a complete, fitting sentence. | Passed | Rescued |

### New service incidents

| Case | What the check covers | Sol first | Luna first |
| --- | --- | --- | --- |
| `fulfilment-dockside` | The unloading handler registers under the outbound code OUT, so valid UNLOAD scans fall through to manual triage. | Passed | Passed |
| `processing-reelpack` | The reader resumes at the payload end without skipping an odd-length record’s pad byte, misaligning the next header. | Passed | Passed |
| `fulfilment-deeprefs` | Decoding a path component as a form field changes literal plus signs into spaces and can select a different catalogue item. | Passed | Passed |
| `processing-latency` | The histogram merger treats each cumulative count as an independent bin, counting fast requests again at every larger threshold. | Passed | Passed |
| `processing-matte` | The blend operation multiplies already premultiplied foreground channels by opacity a second time, darkening translucent edges. | Passed | Rescued |
| `fulfilment-workwaves` | The eligibility snapshot includes jobs selected for the current wave, so later jobs can run alongside their prerequisites. | Passed | Passed |
| `processing-collection` | Passing a copy of the visited set to each child loses sibling visits, so shared assets are counted once per branch. | Passed | Passed |
| `fulfilment-loyalty` | The redemption function defaults to rounding points up to whole vouchers, which lets incomplete blocks qualify. | Rescued | Rescued |
| `processing-previewwall` | The fit calculation uses the encoded pixel dimensions for a quarter-turn, assigning the display area with width and height reversed. | Passed | Passed |
| `fulfilment-upright` | Sorting all three parcel dimensions reassigns height to the longest side even though only horizontal rotation is permitted. | Passed | Passed |
| `fulfilment-hampers` | The kit expansion replaces the incoming quantity with the count at the current level, losing the multiplier of its enclosing order. | Passed | Passed |
| `processing-programmes` | Stripping all leading whitespace from continuation lines deletes intentional spaces after the single fold marker. | Passed | Passed |
| `fulfilment-cutoffs` | Replacing the order timestamp’s offset with the depot offset preserves the wall clock instead of the instant, shifting the cut-off decision. | Passed | Passed |
| `fulfilment-sleeves` | The usable length table deducts the plug depth just once even though each tube has two end plugs. | Passed | Stopped |
| `processing-songbook` | The parser reads fractional second digits as whole milliseconds, scheduling short decimal timestamps too early. | Passed | Passed |
| `processing-stagebook` | The default annotation pattern is greedy, consuming spoken words between the first opening bracket and the last closing bracket. | Passed | Passed |
| `processing-soundstage` | The side meter is registered with positive right-channel polarity, so opposing samples cancel and common signals trigger cues. | Passed | Rescued |
| `fulfilment-returnsrun` | The load check tests pickup weight before deducting deliveries at the same stop, producing an impossible temporary overload. | Passed | Passed |
| `fulfilment-ticketwheel` | Advancing the cursor after removing an exhausted lane skips the lane that shifted into its position. | Passed | Passed |
| `processing-windrose` | The dashboard takes the arithmetic mean of bearing numbers, so directions either side of north can produce a southerly reading. | Passed | Passed |
| `fulfilment-repayments` | Calculating the refund on each return in isolation discards fractional pence carried forward from earlier returns. | Passed | Passed |
| `processing-flowmeter` | The wrap correction adds the largest counter value rather than the size of its range, losing one pulse at each rollover. | Passed | Passed |
| `fulfilment-cooldown` | Clipping the combined wait to the local ceiling discards part of a longer delay requested by the destination. | Passed | Passed |
| `processing-thermogram` | The packet layout decodes the signed probe reading as an unsigned word, turning subzero temperatures into extreme heat. | Passed | Passed |

### Independent builds

| Case | What the check covers | Sol first | Luna first |
| --- | --- | --- | --- |
| `builds-polling` | For each element emit distance from previous occurrence of same value or zero on first appearance. Indices of values strictly larger than every element to their right. Include last index, in ascending index order. Within each maximal run of equal values, emit the value once for each complete pair. Do not pair across runs. For each adjacent pair emit -1, 0, or 1 indicating whether the second is smaller, equal or greater. | Passed | Passed |
| `builds-inventory` | Values appearing an odd number of times in the whole list, once each in first-seen order. Indices where the inclusive prefix sum drops strictly below zero from a nonnegative sum. Start at zero. Sum each segment separated by zeros. Include empty segments as zero including at the ends. Empty input gives []. Maximum of each complete sliding window of size four, minus its minimum. | Passed | Passed |
| `builds-counting` | Running count of distinct absolute values, inclusive. Return index of each sign change among nonzero readings, ignoring all zeros. Use original index of the second reading. Return sums by remainder modulo 3 in bucket order 0,1,2. Empty buckets give zero. Empty input alone gives []. Indices i where x[i] equals x[i+2] but differs from x[i+1]. Overlap allowed. | Passed | Passed |
| `builds-sensors` | Median of each complete sliding triple. For each position, length of strictly increasing contiguous run ending there, including itself. Indices whose strictly earlier sum equals the strictly later sum. Exclude the current value. Divide each signed value by two rounding towards zero, using exact integer arithmetic. | Passed | Passed |
| `builds-trains` | Indices of positive elements followed immediately by a strictly larger positive. For each position return how many strictly earlier elements are the negative of its value. Zero pairs with zero. Distances between consecutive occurrences of zero. No sentinel. Absolute difference between first and last of each consecutive non-overlapping block of three. Include a short final block. | Passed | Passed |
| `builds-returns` | Indices of each value's second occurrence only. Swap adjacent pairs except pairs containing any zero. Leave odd last element in place. Pair from index zero. Remove every strictly negative element that has its positive counterpart strictly later. Prefix sums resetting to zero at each negative value. Emit zero there. | Passed | Passed |
| `builds-ledger` | Retain only the last occurrence of each value ordered by its last position. Start at zero. Add each value, immediately clamping negative balances to zero. Emit each resulting balance. Emit one zero-based index per adjacent opposite pair, using the left index. Allow overlap and zero pairs. Emit suffix minima, including the current element, in original index order. | Passed | Passed |
| `builds-packets` | Return each negative element followed by its original index, flattened. Sort values by increasing absolute value. For ties preserve input order. For each distinct value in order of first appearance return last index minus first index. Indices where parity differs from the previous element. Never include index 0. | Passed | Passed |
| `builds-events` | Keep an event only when the same value has not appeared in the previous three input positions. Count suppressed events too. Return lengths of maximal non-decreasing runs partitioning input at every strict drop. Return for each position the number of strictly later elements smaller than its value. Emit each value that sets a strict new maximum or strict new minimum, including the first once. | Passed | Passed |
| `builds-traffic` | For each value, how many distinct values occur among itself and the previous two elements that exist? Sum pairwise products within each block of four, in pairs (0,1) and (2,3). Ignore incomplete blocks. Keep the first and last elements of every maximal constant run. Keep singletons only once. Indices of the last zero in each maximal run of zeros. | Passed | Passed |
| `builds-signals` | Lengths of maximal runs of equal signed integers. Indices strictly below both immediate neighbours. Exclude endpoints. For each value, distance to the next strictly later zero, or -1 if none. Keep only nonzero even values whose absolute value occurs exactly once among all magnitudes. Keep signs. | Passed | Passed |
| `builds-sorting` | For each position return smallest non-negative integer absent from the inclusive prefix. Group negatives, then zeros, then positives. Preserve order in each group. Distinct values ordered by ascending total count then by first occurrence. Dense ranks in input order. Smallest distinct value has rank 1, ties share ranks with no skipped rank. | Passed | Passed |
