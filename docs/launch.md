# Does selecting the first model save time and credits?

[Run a reviewed build](../references/routing.md#running-a-reviewed-build) · [Workflow rows](launch-workflows.csv) · [Stage rows](launch-stages.csv) · [Totals](results.json)

On six fresh builds, selecting GPT-6 Luna Low before launch used **75.4% fewer estimated credits** and took **24.3% less elapsed time** than direct GPT-6.2 Sol High. Both routes passed all six before and after their independent Sol High review. Each route received identical examples, checks and repair rights.

| Primary jobs | Direct Sol High | Pre-launch Luna Low |
| --- | ---: | ---: |
| Estimated credits | 3.989 | 0.982 |
| Estimated credits with no cache discount | 4.555 | 2.146 |
| Total elapsed seconds | 133.1 | 100.8 |
| Median elapsed seconds | 22.9 | 16.3 |
| Tokens | 73,805 | 71,585 |

The pre-launch route cost less and took less time in every primary pair. Removing one pair at a time left savings of 74.0% to 76.6% in estimated credits and 22.4% to 26.1% in time. Without cache discounts the six-job saving was 52.9%. Most of the benefit came from the lower price of implementation, with only a 3.0% reduction in tokens.

The current command requests a strict four-file response schema on Luna’s turn. See the [live study of 12 builds](live.md) for the result with that requirement. The comparison above used prompted JSON. See the [separate format experiment](final.md#does-enforcing-the-submission-format-help) for the effect on a different set of jobs.

## What the jobs tested

Each job asked for four independent Python modules implementing `solve(xs)`. Each received visible examples and a contract to preserve the input, return a list of integers and reject invalid elements, including Booleans.

| Job | Four behaviours |
| --- | --- |
| Alarms | Identify nonzero readings after a negative, measure time since a negative, count nonzero readings in triples and track highs at negative readings. |
| Receipts | Find values with later reversals, count earlier positive entries, order repeated amounts by final appearance and calculate differences in disjoint pairs. |
| Inspections | Find absolute records, measure distance to the nearest zero, remove the first nonzero item and take the last item of each block of four. |
| Trends | Detect neighbours with opposite signs, measure movement over triples, sum mirrored pairs and round moving averages down. |
| Dispatch | Find drops of at least three, measure spans between first and last appearances, count earlier matches in magnitude and take every third entry from index one. |
| Allocations | Find parity changes, measure parity runs, compute later minima and retain values with unique magnitudes. |

We checked the references and empty starters and rejected 48 faulty variants. The external grader checked 3,988 valid inputs per function, including every list up to length five over five integers, and six invalid inputs. Each submitted version ran on a clean copy. The grader locked 36 anonymous initial and final outcomes before matching them to model identities. A second run reproduced those outcomes. The built-in example check is narrower than this separate grading process.

## What happened when we reversed the order?

Each route went first in three of the six primary pairs. We repeated Receipts, Inspections and Allocations in the opposite order. The same jobs count once when describing the sample.

On the repeats, estimated credits fell from 1.712 to 0.450 and total time fell from 68.4 to 48.7 seconds. Both routes finished at 3/3. Luna initially reversed the requested order of repeated amounts in Receipts. The visible check caught the mistake and Sol fixed it. The repair is included in the totals.

## What the numbers cover

On 18 December 2026 the command ran serially on macOS with Codex CLI 0.179.0, Standard speed and included subscription usage. The clock ran from CLI invocation to process exit. It included contract validation, local selection, isolation checks, both model sessions, submission transfer, visible verification, repairs and cleanup. Shared fixture preparation, external grading and coordination are excluded. The trial measured the launch path with structured input. It did not measure a person or model preparing or validating the job description.

We applied 17 December 2026 rates per million uncached input, cached input and output tokens. Sol rates were 50, 2.5 and 250 credits. Luna rates were 2.5, 0.25 and 12.5 credits. The estimates reflect observed caching unless marked otherwise. Cached input and reasoning output are already counted. The paid balance stayed unchanged.

The release also checks account continuity, session and response identity, and stalled writes. A separate end-to-end check verified the final launcher with the [sample contract](examples/build.json). That check contributes no additional pair to the comparison.

Six jobs in one family cannot establish equal reliability across new tasks. Keep the independent review. These figures cannot predict the effect of adding a review to an unreviewed job, delegating from an active chat or working on a repository. [Repository evidence](repository-repairs.md) covers a different comparison.

## Where the launcher result applies

Two separate checks used the offline selector with supplied task attributes. Each compared direct GPT-6.2 Sol High with selection before launch at Standard speed. Each included one fresh Sol High review with repair rights per delivery. The same 17 December rates apply. These checks cover selection under controlled conditions. They do not add jobs to the six launcher pairs.

| Primary sample | Final passes on each route | Direct → selected credits | Direct → selected seconds |
| --- | ---: | ---: | ---: |
| Twelve other four-module Python builds | 12/12 | 7.948 → 2.887 | 252.0 → 215.4 |
| Three builds and three repository repairs | 6/6 | 8.184 → 7.412 | 224.2 → 210.5 |

On the twelve builds, Luna passed ten before review and Sol passed twelve. Sol repaired both misses. Estimated credits fell 63.7% with observed caching and 52.8% with no discounts. Total time fell 14.5%.

The mixed sample shows why it matters to record which model actually ran. Estimated credits fell 9.4% with observed caching but rose 3.4% without discounts. Elapsed time fell 6.1%. All three repairs kept Sol on both sides. Those repeated Sol runs accounted for the entire apparent time advantage. The three builds that switched to Luna took 57.07 seconds together against 57.02 seconds for Sol.

Both comparisons include implementation, checks, review and repairs. They exclude shared preparation and independent grading. Their [aggregate figures](results.json) are separate from the launcher rows, and their tokens are already in the retained subtotal. The [broader workload study](expanded.md) and [diagnosis and format tests](final.md) examine other possible uses of pre-launch selection. Only the supplied-code diagnosis group also has a [reviewed command](../references/routing.md#running-a-reviewed-diagnosis). Its inputs and checks differ from those in the study.
