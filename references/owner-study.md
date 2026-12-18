# When does it pay to choose a cheaper owner?

## Question and controls

[YottaBot's small-service study and related research](research.md#small-projects-and-coordination) motivated a test of a forced team, a single owner and the skill that chooses between them. Our comparison asks what it costs to deliver the same accepted result, including review. The figures below are our own measurements on constructed tasks.

All routes used Standard speed. Sol means GPT-6.2 Sol High and Luna means GPT-6 Luna Max. Every submission received the same independent Sol High finish with repair rights. The actual prompt named the harness as review owner. A direct Sol result here includes that review. Nothing here measures the price of a single unreviewed call.

We estimated credits using the [17 December 2026 Codex rates](https://learn.chatgpt.com/docs/pricing) per million uncached input, cached input and output tokens. Sol used 50, 2.5 and 250 respectively. Luna used 2.5, 0.25 and 12.5. For each stage subtract cached input from total input before pricing the remainder. Reasoning is included in output. Cold estimates reprice all input at the uncached rate. These are usage estimates on a subscription. They cannot establish a cash saving.

## Pilot and validation

The first panel used six coupled changes, six divisible builds and six read-only reviews. Two further loops added two unseen cases of each kind. Each case went to direct Sol and a Sol coordinator reading the previous skill. Only the divisible builds also went to Luna alone or Sol with four simultaneous Luna workers. Every worker received fixed interfaces and disjoint ownership. The broker combined the results for the coordinator. One workflow ran at a time.

| Panel | Route | Accepted | Credits | Cold | Seconds |
| --- | --- | ---: | ---: | ---: | ---: |
| Main | Direct Sol | 18/18 | 12.145 | 17.423 | 681 |
| Main | Previous skill | 18/18 | 19.085 | 21.347 | 849 |
| Validation | Direct Sol | 6/6 | 2.411 | 4.296 | 110 |
| Validation | Previous skill | 6/6 | 4.364 | 5.306 | 144 |

The previous policy stayed direct on all 24 tasks. In the main panel it used 57.1% more credits, falling to 22.5% more at cold rates. The validation differences were 81.0% and 23.5%. Cache mix, prompt length, the assignment tool, reviewer variation and the model draws all matter. This comparison does not isolate the causal cost of the prompt.

### Same divisible builds only

| Panel | Owner | Before → after review | Credits | Cold | Seconds |
| --- | --- | ---: | ---: | ---: | ---: |
| Main | Sol | 6 → 6 | 7.487 | 8.806 | 459 |
| Main | Previous skill | 6 → 6 | 10.120 | 10.874 | 567 |
| Main | Luna | 5 → 6 | 4.032 | 4.623 | 768 |
| Main | Sol with four Luna workers | 6 → 6 | 7.374 | 13.247 | 546 |
| Validation | Sol | 2 → 2 | 0.907 | 1.473 | 42 |
| Validation | Previous skill | 2 → 2 | 1.697 | 1.885 | 58 |
| Validation | Luna | 2 → 2 | 0.312 | 0.697 | 81 |
| Validation | Sol with four Luna workers | 2 → 2 | 1.314 | 2.060 | 58 |

One Luna owner saved 46.1% on six builds and 65.7% on two new ones, with 67.4% and 94.7% more elapsed time. The Go submission from Luna failed JSON parsing. The finisher had to supply the implementation. That recovery is charged to the Luna route. Earlier GPT-6 results describe a different Sol generation and remain [separate](evaluation.md).

The four workers overlapped for 4.5 to 32.8 seconds per build in the broker. The team used 3.88 times direct Sol's tokens on the six main builds. It used 1.5% fewer observed credits, 50.4% more cold credits and 18.9% more time. In validation it used 44.8% more observed credits and 40.5% more time. Before the common finish, the manager accounted for 83.9% of main team credits. Worker output totalled 32,817 tokens versus 29,948 for Luna alone. The corresponding validation values were 3,593 versus 3,632. A large worker duplication penalty was not universal.

Across all eight team builds, 34 of the 36 files submitted by workers remained byte-identical after integration and formatting. On the six main builds the manager accounted for 42.9% of team credits including review. Input was 64.5% of the manager's own credits. The corresponding validation figures were 58.4% and 83.9%. Pricing cached input changes how much repeated context matters.

Across all 64 pilot workflows, ten submissions changed at review. One went from failing to passing and none regressed. Exactly one finish per workflow was enforced. This design cannot measure whether a coordinator would independently duplicate review.

### Forecast made before the retest

Reusing direct Sol on 16 coupled changes and reviews and substituting Luna on eight builds would reduce total estimated credits from 14.556 to 10.506 and increase elapsed time from 791 to 1,140 seconds. That is **27.8% fewer credits and 44.1% more time**, or 22.8% fewer credits at cold rates. This replay assumes the class is known for free and keeps the other 16 direct results identical. It reuses measurements and adds no workflows to the ledger.

## Fresh retest

We tested six new cases per class. The builds covered image transforms, run-length editing, pricing, text formatting, word operations and grid walks. Coupled changes included undo history and shared rate limits. Reviews included rounding and configuration precedence. Each case ran once per route, with all six possible route orders used once within each class.

- **D, direct.** Sol owns the whole task.
- **H, host selection.** The broker invokes the offline selector with declared job properties before starting the owner. No model classifies the job. This tests a host integration with existing metadata. Classification work would need to be charged if a caller has to acquire those facts.
- **P, inline skill.** A fresh Sol coordinator sees the tested skill and can invoke one assignment tool. Its own work, all children and integration count. No prior session context is reused.

Each route received the same task, scope, job properties, cost priority, submission channel, visible checks and booked finish. The host selected from a structured contract. The inline coordinator could decide whether a handoff was worthwhile. For adoption we required all 18 correct, one Luna owner on each eligible build and direct Sol otherwise, at least 20% lower observed and cold cost per acceptance, no class regression at either rate and an upper paired observed ratio bound below one. The rule applies separately to H and P.

### Results across all 18 fresh tasks

| Route | Before → after review | Credits | Cold | Seconds | Tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| Direct Sol | 18 → 18 | 7.822 | 12.911 | 329 | 212,588 |
| Host selection | 18 → 18 | 6.350 | 10.333 | 397 | 216,587 |
| Inline skill | 18 → 18 | 13.457 | 17.640 | 532 | 299,562 |

**The host selected the intended owner on 18/18 tasks.** It cost less on 13 and finished faster on seven. In total it saved 18.8% and took 20.8% longer. The estimated credit ratio was 0.812, with a paired 95% interval of 0.677 to 0.956. Removing any one case gave ratios from 0.774 to 0.857. The cold saving was 19.97%. Both savings missed the predeclared 20% threshold, even though cold savings round to 20% at one decimal place. The study did not meet its adoption criterion.

**The inline coordinator delegated two of six eligible builds.** Each time one Luna worker supplied four files that the coordinator retained. All remaining tasks stayed with Sol. This arm cost less on one task and finished faster on two. Overall it used 72.0% more credits, 36.6% more cold credits and 61.9% more time. The observed ratio was 1.720, with a paired interval of 1.483 to 2.010. The arm missed both the routing and economic requirements. Do not start Sol merely to make a routing decision.

| Six cases per class | Host credits vs D | Host time vs D | Inline credits vs D | Inline time vs D |
| --- | ---: | ---: | ---: | ---: |
| Coupled changes | −3.9% | −5.6% | +44.2% | +35.0% |
| Independent builds | −49.1% | +62.6% | +106.1% | +118.8% |
| Read-only reviews | −0.9% | −6.8% | +65.9% | +5.4% |

The host used Sol on both coupled changes and reviews. Differences on those routes measure variation between fresh runs of the same assignment. The cost advantage came primarily from assigning a whole build to Luna. This saved credits even though total tokens increased. The six builds took a mean of 34.8 seconds with host selection and 21.4 seconds with direct Sol, a difference of 13.4 seconds. The six fresh builds accounted for 35% of direct Sol credits, compared with 58% for the eight builds in the pilot and validation combined. That smaller share helps explain why the overall saving fell short of the replay. Changing the task mix changes the answer.

## Study decision and later policy

[Version 1.3.0](https://github.com/Tasogarre/orchestrator/tree/5d57cac7446bd135c3e7f885bef0c9137a3679a9) kept direct ownership by default. It added one sentence before the experimental conditions, “Stay direct unless the user explicitly opts into this experiment.” Removing that sentence and its trailing space recovers the tested inline text. Its selector matched the trial. The extra restriction was verified offline.

[Version 1.4.0](https://github.com/Tasogarre/orchestrator/tree/v1.4.0) preferred lower total cost at equivalent quality. Its selector assumed the same cost priority used in the trial when the caller omits it. The subsequent [time and cost rules](routing.md#forecasts-and-reservations) additionally require comparable estimates. This is a policy preference for accepting a smaller saving when time permits. Both candidates still missed the original study threshold. An offline replay checks all 18 host decisions. It adds no live workflows. Neither release wording nor a warm coordinator with existing history was measured live.

## Measurement boundaries

The retest checked included Pro allowance, Standard service and a stable credit balance before dispatch. Across 115 admission and status readings, peak reported usage was 26% against a 65% stop. The balance stayed unchanged. No paid overage was used.

Independent authors supplied private packets, reference solutions and faulty controls. Calibration rejected 133 faulty submissions in the pilot and 84 in the retest. All submissions were isolated JSON edits or reports. The broker ran checks on separate copies. The model had no interactive shell or host filesystem. The pilot included a Go service with formatting, build, vet, race, own coverage and in-process handler checks. The fresh builds used Python. Do not compare raw totals across these different panels as a version speedup.

Offline probes of the existing runner used a local event emitter. A stall timed out, but a process could complete after 112 unchanged commands or without reporting usage. Two synthetic turns reporting 17 and 23 input tokens left 23 in the summary. Treat process success and complete study accounting as separate checks. The study broker bounded assignments and collected independent receipts. The portable runner has not gained those controls.

The grader shuffled anonymous pre-review and final snapshots and locked binary grades before joining routes and costs. All prescribed checks were critical. No independent style score was used. The operator knew the design. A pass establishes only the checked behaviours. Visible tests alone admitted realistic faults during calibration. Retain required review.

Count each workflow once including all started model stages, transfers in context, checks, repairs and the fresh finish. Wall time covers assignment through final visible checks, including waiting and local selection. Parallel stage seconds overlap. Preparation, independent grading, the coordinating conversation and unscored qualification are excluded from route comparisons. The broker verified host-reported model, effort and tier and reconciled incremental usage with cumulative totals. Provider billing records were unavailable.

For uncertainty, resample whole cases with replacement within each class, keep routes paired, and recompute total estimated credits per acceptance on each side. Use the 2.5th and 97.5th percentiles of 10,000 draws with seed 20261217. The reported aggregate intervals had no undefined draws. One draw per case cannot measure all variation or support a production reliability claim.

The pilot and validation cover 64 workflows, 160 scored stages, 177 usage records and 1,258,182 tokens. The fresh retest covers 54 workflows, 110 scored stages, 116 usage records and 728,737 tokens. All usage records reconciled. Qualification is recorded separately. No policy improvement is inferred by subtracting results of different tasks across studies.

## Data guide

[Results](../docs/results.json) contains the `owner_study` summary and commitments. [Workflows](../docs/owner-workflows.csv) has one row per scored delivery and [stages](../docs/owner-stages.csv) has one row per invocation. Join on study and order (workflow in the stage file). Pilot and validation share the pilot order sequence. The retest restarts numbering. C means coupled, R review, P in pilot case IDs and B in retest IDs mean divisible builds. L and F denote the pilot Luna and four-worker routes. P as an arm always means the policy tested in that study. The files contain final measurements only. Raw sessions, private fixtures and hidden answers are excluded. Recalculate the published totals with the [offline tests](acceptance-test.md).
