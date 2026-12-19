# Can a cheaper model handle more of a coding job?

[Testing guide](testing.md) · [Cases](#what-the-30-cases-tested) · [Workflow rows](expanded-workflows.csv) · [Stage rows](expanded-stages.csv) · [Totals](results.json)

**Diagnosis was the only new workload that cost less and finished sooner.** Given the relevant source files, GPT-6 Luna Low with a fresh GPT-6.2 Sol High reviewer used 43.4% fewer estimated credits and finished 14.1% sooner across six diagnoses. The reviewer had to correct two of the six. A [separate study of 60 new faults](final.md) also found savings with the files supplied. Neither study measured the work of finding those files.

The [current selector](../references/routing.md#choosing-before-the-first-model-call) allows Luna for eligible independent builds and explicit triage of supplied files with a booked review. Diagnosis otherwise starts with Sol. Regression tests, adapters, features and repository repairs remain outside those routes. The results below describe a broader experimental rule.

## What the complete deliveries cost

Each cell shows **direct Sol High → experimental selection**. Times are total seconds through verification. Credits use observed caching. Both routes passed all six final checks in every group. The first-pass column shows how many were correct before any review.

| Workload | First passes | Estimated credits | Seconds | Credit change | Time change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Diagnosis | 6 → 4 | 2.196 → 1.244 | 85.5 → 73.4 | 43.4% less | 14.1% faster |
| Regression tests | 6 → 6 | 2.748 → 2.082 | 111.2 → 128.7 | 24.2% less | 15.7% slower |
| Data adapters | 6 → 3 | 3.929 → 2.375 | 199.8 → 243.3 | 39.6% less | 21.8% slower |
| Features | 6 → 1 | 4.118 → 3.130 | 240.4 → 257.6 | 24.0% less | 7.2% slower |
| Controls, Sol on both sides | 6 → 6 | 1.736 → 2.021 | 81.9 → 73.7 | 16.4% more | 10.0% faster |
| **All 30 jobs** | **30 → 20** | **14.727 → 10.852** | **718.8 → 776.8** | **26.3% less** | **8.1% slower** |

On the 24 jobs where the implementer actually changed, estimated credits fell from 12.991 to 8.831 and elapsed time rose from 636.9 to 703.0 seconds. That is **32.0% cheaper and 10.4% slower**. With no cache discounts the estimated saving was 38.8%. The six controls show how much two runs of Sol can differ even when the policy keeps the same owner.

Across all 30, estimated credits per accepted result fell from 0.491 to 0.362. Estimated credits fell on 23 pairs and elapsed time fell on 14. The median delivery took 21.2 seconds for direct Sol and 21.1 for selection. The slowest took 58.4 and 51.3 seconds respectively. The largest extra wait on an individual job was 15.1 seconds for the indentation test. Total token use changed little, from 383,036 to 381,357.

### Why the reviewer mattered

On the 24 switches, implementation fell from 8.089 to 0.275 estimated credits, but review rose from 4.902 to 8.555. The reviewer accounted for about 97% of the selected route’s estimated cost. Removing that step would change the quality of the comparison.

Direct Sol passed 24/24 at first submission. Luna passed 14/24. Sol edited 18 Luna submissions and rescued ten. No accepted submission became a failure. Three of the ten misses passed the visible checks, including a diagnosis that blamed the counter update instead of the earlier calculation that discarded a decrease.

Six first submissions in the primary sample contained invalid JSON. In five, the second file sat outside the required file map. One had stray punctuation. The reviewer received an empty submission in those cases and had to supply the files. In a separate **post-hoc check**, correcting only the response structure made five of the six pass without changing any Python. The package alias case still failed. The [recorded grades and costs](expanded-workflows.csv) retain all six failures and their actual reviews. The repeated ticket export also failed on the response structure and passed after the same offline correction. The [controlled format comparison](final.md#does-enforcing-the-submission-format-help) tested enforcement on both routes using those six tasks and six new ones.

### How stable was the result?

Removing any one of the 30 jobs left a saving of 24.4% to 28.2% and a slowdown of 6.2% to 10.5%. Repricing all input without cache discounts saved 33.7% across the full sample.

Diagnosis cost less on five pairs and took less time on all six. With one pair omitted the savings ranged from 37.3% to 53.1% in credits and 11.8% to 15.2% in time. These are sensitivity checks. They do not give a confidence interval.

The five reversed repeats used 25.9% fewer estimated credits and took 13.3% longer in total. Both routes finished 5/5. The selected route needed two rescues. The repeated diagnosis was again cheaper and faster. A single repeat per group cannot establish reliability.

## How the comparison worked

We froze the 30 requests, starting files, permitted changes, model settings, checks and run order before launch. The first ten deliveries covered one pair per group and counted towards the sample. All ran serially. Each route went first on three of six tasks per group. We then repeated one predetermined task per group with the order reversed. Repeats measure consistency and do not increase the number of independent cases.

* **Direct** gave the job to GPT-6.2 Sol High.
* **Selected** used an experimental local rule. It accepted four kinds of bounded deliverable with confirmed checks, isolated inputs and an existing review. It assigned GPT-6 Luna Low when the job was fresh, non-urgent, settled and outside ordinary repository repair. The six control jobs kept GPT-6.2 Sol High.
* **Review** used one fresh GPT-6.2 Sol High session with the same instructions, original brief, submitted files, visible verdict and permission to repair on both sides. The filename task had no review on either side. There was no routing model.

The host supplied task attributes separately from the natural-language request. We timed packaging the inputs, local selection, isolated sessions, visible checks, repairs, result capture and cleanup. The models received the relevant Python files as data and returned source text. They had no shell, repository search, network or access to hidden tests. We excluded shared fixture preparation, manual identification of the task attributes, independent grading, coordination and allowance checks between jobs. This experiment cannot show how often a running chat would recognise these opportunities or what it would cost to extract the right context from a large repository.

### Quality checks

The empty or faulty starters failed the visible checks. All 30 references passed. The graders rejected 75 deliberately wrong submissions, including incomplete fixes and tests that pass for the wrong reason. The case list below describes the behaviour checked on each job.

We saved the first and final submissions separately. Isolated Python processes ran the visible and withheld checks on clean copies without model labels. We locked the anonymous results, shuffled and replayed all 140 snapshots, then joined the outcomes to usage. A delivery needed to pass every applicable check. A reviewer can rescue a failure or introduce a new one. Both outcomes count.

We followed [SWT-Bench](https://swtbench.com/) for the idea of a test that distinguishes faulty from repaired code and [FeatureBench](https://libercoders.github.io/FeatureBench/) for checking new features alongside existing behaviour. The tasks are local adaptations and original exercises. No official benchmark score is claimed.

The diagnosis and test tasks use adapted extracts from [cachetools 5.5.2](https://github.com/tkem/cachetools/tree/v5.5.2), [Click 8.1.8](https://github.com/pallets/click/tree/8.1.8), [more-itertools 10.5.0](https://github.com/more-itertools/more-itertools/tree/v10.5.0), [packaging 24.2](https://github.com/pypa/packaging/tree/24.2) and [TinyDB 4.8.2](https://github.com/msiemens/tinydb/tree/v4.8.2). The feature tasks include two services adapted from library code. The adapters and routing controls use synthetic examples.

### What the figures mean

On 18 December 2026 the trial used Codex CLI 0.179.0 on macOS, Standard service and included subscription allowance. The observed paid balance stayed unchanged. Estimated credits use the 17 December rates per million uncached input, cached input and output tokens. Sol cost 50, 2.5 and 250. Luna cost 2.5, 0.25 and 12.5. Uncached estimates charge every input token at the uncached rate. Cached input and reasoning output are subsets of the reported totals.

We compare the sum of each route’s costs and times across matched jobs. Credits per accepted result include every attempt in the numerator. The decision rule requires no new final losses or material failures, at least equal acceptance, lower total credits under both cache treatments and no increase in total time. We also check individual delays, how much one job affects the result and whether the repeat changes the conclusion. A group of six can justify further testing. It cannot establish equal reliability.

The five groups have equal numbers of jobs by design. Projects recur and two groups share related concepts. Treat the mix as a stress test. It does not estimate a production workload, monthly bill or performance on another model. [Offline arithmetic checks](../tests/test_expanded.py) reconstruct the comparison from the published rows. The raw sessions, submissions and withheld checks stay private.

## What the 30 cases tested

Case IDs match the [workflow rows](expanded-workflows.csv). Each row below describes a separate job. The projects supplied Python source extracts or inspired local applications. All injected defects belong to these fixtures. No result identifies a bug in an upstream release.

### Diagnose a failure

Each answer had to identify a file and the exact line of the first incorrect operation, explain the cause and reproduce the failure through a public caller. We ran the reproduction on the faulty code and two correct implementations. We also checked the explanations separately, without model labels.

| Case | Reported symptom | What distinguished a correct diagnosis |
| --- | --- | --- |
| budget | A smaller replacement leaves a cache overweight | A negative size change must reduce the total. |
| frames | Limiting a stream split drops part of a message | Preserve the first character after the final processed delimiter. |
| memo | Equivalent requests miss the cache | Parameter order must not affect a typed key. |
| recent | A lookup fails to protect a cached zero from eviction | A zero is a hit and must update recency. |
| registry | Equivalent package names create duplicate rows | Collapse adjacent separators even when their types differ. |
| trailer | Descending CLI arguments arrive reversed | Restore the original argument order after reading from the end. |

### Write a regression test

The submitted test had to fail by assertion on the defect and pass a repair, an alternative implementation and a version with an unrelated change. A test that always fails or asserts the exact shape of an internal data structure can therefore lose credit.

| Case | What the test had to catch |
| --- | --- |
| compressed | Losing combinations when expanding a compressed wheel compatibility tag |
| expiry | Omitting entries due exactly at the clock boundary, while keeping newer entries |
| indent | Carrying indentation from a literal block into the next help paragraph |
| peek | Changing the order of queued items when testing group membership |
| recency | Evicting a recently read entry because its value evaluated to false |
| splice | Losing the token after a multi-item deletion or replacing past a limit |

### Implement a data adapter

| Case | Requested change | Withheld checks included |
| --- | --- | --- |
| beacons | Map incoming points to a viewport | Antimeridian crossings, duplicates, invalid points outside the viewport and legacy coordinates |
| digest | Import an Atom feed | Namespaces, relative links, nested content, duplicate entries and malformed XML |
| jobconfig | Migrate scheduler settings | Precedence, name collisions, invalid types and shared mutable state |
| settlement | Import a settlement file | Quoted CSV, currency precision, duplicates and rejection without partial output |
| telemetry | Replay compressed meter readings | Out-of-order groups, missing sequences, conflicts, corrupt payloads and cursor rollback |
| webhook | Apply catalogue events across schema versions | Stale updates, deletions, recovery, mutation and interrupted batches |

### Add a feature

Each request affected more than one module. Checks covered the new behaviour and existing callers.

| Case | Requested change | Withheld checks included |
| --- | --- | --- |
| aliases | Resolve package aliases through a chain | Canonical name collisions, missing targets, cycles, long chains and unchanged inventory |
| connections | Find the earliest arrival with one transfer | Exact connections, cancellations, ties, invalid stops and unreachable journeys |
| dispatch | Allocate complete orders by expiry date | Held stock, repeated items, ordering, audit records and atomic failure |
| partials | Compose notices from reusable templates | Nested includes, cycles, missing parts, literal text and batch rendering |
| replay | Merge overlapping ticket exports | Ordering, conflicts, idempotence and rollback of nested state |
| scopes | Share a cache across data loaders | Type distinctions, key compatibility, selective clearing and failed lookups |

### Keep the original owner

These cases check that the selector leaves Sol High in charge. The comparison still runs both deliveries so that the full sample includes the cost of a fallback.

| Case | Reason to stay direct | What we checked |
| --- | --- | --- |
| conflict | Contradictory timestamp requirements | Escalate the decision without changing output. |
| journal | Shared state | Reject invalid batches atomically and deduplicate by tenant on retry. |
| manifest | Existing parser repair | Preserve embedded delimiters and reject malformed keys. |
| noreview | No independent review booked | Handle empty and non-ASCII filenames without adding a reviewer. |
| overlay | Prior configuration decision supplied in the task | Preserve explicit zero, false and empty values. This replays context in a fresh session. |
| positions | Urgent correction | Return all zero-based balance indices, including repeated matches. |
