# Can a cheaper owner keep the wait reasonable?

**The selector kept all nine held-out tasks with GPT-6.2 Sol High. This test established fallback behaviour only.** Both routes passed every check. The comparison measures variation between fresh Sol runs and cannot establish the benefit of delegating to GPT-6 Luna Max.

## Held-out results

| Route | Accepted before and after review | Estimated credits | Cold credits | Elapsed seconds | Tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct Sol | 9/9 | 3.748 | 6.198 | 140.2 | 105,290 |
| Guarded selection | 9/9 | 4.008 | 6.081 | 133.9 | 104,762 |

Guarded selection used 6.9% more estimated credits and took 4.5% less time. The cost ratio was 1.069, with a 95% interval of 0.804 to 1.420 from 10,000 paired resamples within job classes (seed 20261217). Repricing all input cold reversed the cost difference. The small sample and cache sensitivity limit interpretation.

## What this tested

The [frozen selector](https://github.com/Tasogarre/orchestrator/blob/v1.5.0/scripts/first_owner.py) used forecast cut-offs for savings, delay and total batch time. The experiment never demonstrated those cut-offs saved anything. The [current decision](routing.md#choosing-before-the-first-model-call) uses [separate paired comparisons](../docs/testing.md) of builds and supplied-code diagnoses. Diagnosis stays with Sol unless the host explicitly confirms triage and all other conditions hold. The [time exception](routing.md#local-comparisons) requires explicit approval for the individual job.

For the three independent builds, the host estimated 24.0 seconds direct and 47.4 seconds with Luna including review. The predicted 23.4 seconds of additional work exceeded the 15-second limit. The three coupled changes and three read-only reviews stayed direct by design. No actual handoff occurred, so this panel validates the fallback only.

## Method and limits

- The host supplied forecasts and fixed decisions before starting either side. Each job ran once per route in isolated sessions, serially, alternating order across pairs. The selector made no model call. The test measures host selection. It does not measure whether a running chat follows the written instructions.
- Every submission received a fresh GPT-6.2 Sol High finish with repair rights, including the direct control. Both stages used Standard speed. The tasks required JSON submissions with no interactive shell or project access. An independent grader shuffled anonymous snapshots and locked grades before joining routes and costs. The binary checks establish only the behaviours tested.
- All 36 scored model stages reconciled to 36 usage records and 210,052 tokens. Each route includes all owner and finisher work, selection where applicable, waiting and visible checks. Study setup, qualification, offline preparation, independent grading and the coordinating conversation are excluded.
- Estimates use observed cached input and the frozen 17 December 2026 Standard rates from the [earlier study](owner-study.md). Cached input and reasoning output are subsets. Estimated credits cannot establish cash savings or quota debits.

## Check the evidence

Join [workflows](../docs/guardrail-workflows.csv) by order to the workflow number in [stages](../docs/guardrail-stages.csv). D means direct and H means host selection. B, C and R identify independent builds, coupled changes and reviews. First and accepted are binary grades before and after review. Wall time is in seconds.

The [summary](../docs/results.json) contains the held-out panel under `guardrail_study.held_out`. Forecast pairs give estimated credits and seconds. BD, CD and RD are direct estimates. BH is the proposed Luna route including review. The [offline checks](../tests/test_guardrail_study.py) enforce the public scope, reconstruct costs, compare delays and verify that the frozen forecast passed the historical cost check but failed its delay check. Private fixtures and raw sessions are excluded.
