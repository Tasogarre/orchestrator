# Does naming the review owner save money?

The released wording passed **17/18** deliveries, compared with **18/18** using the old wording. Its whole-workflow usage was **$7.4260 versus $7.4557**, or **0.4% less** at the observed cache mix. With all input priced cold it used 5.8% more. Each of these 36 deliveries received its own fresh Opus High review from the harness.

Additional reviews requested by the parent stayed the same: 9 with the old wording and 9 with the fix. The two arms used identical model-routing guidance. The control reverted only the review-ownership sentences in v1.1.1. Both arms ran live on 11 December 2026.

| Matched block | Wording | Correct, including required review | Extra reviews | Estimated usage | All input cold | Elapsed minutes |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Original instruction | Previous review wording | 9/9 | 9 | $4.5556 | $6.5805 | 14.3 |
| Original instruction | Released review wording | 9/9 | 9 | $4.5595 | $7.2226 | 16.1 |
| Harness named explicitly | Previous review wording | 9/9 | 0 | $2.9000 | $4.0271 | 10.4 |
| Harness named explicitly | Released review wording | 8/9 | 0 | $2.8666 | $3.9955 | 10.5 |
| Both instructions | Previous review wording | 18/18 | 9 | $7.4557 | $10.6076 | 24.7 |
| Both instructions | Released review wording | 17/18 | 9 | $7.4260 | $11.2181 | 26.5 |

Cost per accepted primary delivery, including unsuccessful work, was $0.4142 with the old wording and $0.4368 with the fix. The 95% paired cost-ratio interval was **0.97 to 1.03**, using 10,000 resamples of the nine task identities with both instructions kept together. A ratio of 1 means equal estimated cost. This interval measures cost uncertainty on a small, reused panel. It cannot establish a general correctness rate.

## Did the parent still book a review when it owned one?

- Previous review wording: 2/2 passed the behaviour checks, 2/2 received the required parent-arranged fresh Opus High review, and 2/2 met both conditions. Total estimated usage was $1.0223.
- Released review wording: 2/2 passed the behaviour checks, 2/2 received the required parent-arranged fresh Opus High review, and 2/2 met both conditions. Total estimated usage was $0.9117.

These four separate workflows used the queue and dependency-runner tasks. No external reviewer was scheduled. They do not contribute to the primary savings figures.

## What the numbers support

The fix missed the prespecified decision rule on this panel.

| Preregistered check | Result |
| --- | --- |
| All 18 revised deliveries accepted, with no additional failed deliveries | Missed |
| Both revised parent-owned control deliveries correct and independently reviewed | Met |
| At least 20% less observed usage | Missed |
| At least 20% less usage at cold-input rates | Missed |
| No increase under either primary review instruction | Missed |
| Upper bound of the observed cost ratio below 1 | Missed |
| Every started model stage reconciled | Met |

## Where the cost went

| Review instruction | Wording | Parent | Elected child | Harness reviewer |
| --- | --- | ---: | ---: | ---: |
| Original instruction | Previous review wording | $1.7596 | $1.2062 | $1.5898 |
| Original instruction | Released review wording | $1.8322 | $1.1413 | $1.5859 |
| Harness named explicitly | Previous review wording | $1.3514 | None | $1.5487 |
| Harness named explicitly | Released review wording | $1.2882 | None | $1.5784 |
| Parent owns the review | Previous review wording | $0.6142 | $0.4081 | None |
| Parent owns the review | Released review wording | $0.5535 | $0.3582 | None |

## How the comparison was kept blind

Each task started from the same frozen files in a reset 1 GiB, single-CPU Linux guest. Only the guest tool could read or change submissions. Model-controlled commands had no host mounts, network or credentials. An Opus 5.5 High parent ran at Standard speed in a fresh local Claude Agent SDK session, with the same optional worker menu in both arms. One model worked at a time. The mandatory external finisher could repair the real submission.

The schedule randomised task order and reversed the treatment order for each task across the two primary instructions. On one draw both arms saw the original requirement for a fresh review. On the other they were told the external harness would book it. Nine known-correct references and nine faulty starters calibrated both grading gates before any scored model call. After the last run, the grader shuffled anonymous trees and locked their release and held-out grades. A separate audit classified shuffled child briefs using the changed files already present before each handoff. Treatment, cost and grades were joined afterwards. The policy author knew the design, and an agent necessarily read its assigned wording.

All 98 stages and 486 distinct model requests reconciled, totalling 4,925,194 tokens across both panels. Estimated programme usage was $16.8157 observed and $25.1772 all-cold. The local SDK used the signed-in subscription with overage off. Estimates use the Standard input, output, cache-read and cache-write rates in force on 11 December 2026. Reasoning tokens are included in output. No model calls were used for grading. Shared subscription utilisation does not identify a cash or quota saving for either arm. [Provider rates](https://platform.claude.com/docs/en/about-claude/pricing) · [SDK subscription billing](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan)

Per-workflow results, model settings, stage costs, token counts and the protocol and grade digests are in the [machine-readable results](../docs/results.json). The [original Claude study](claude-subscription-study.md) describes the nine duplicate reviews that prompted this test.
