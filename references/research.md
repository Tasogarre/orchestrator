# Why the routing rules work this way

Start with the [local testing guide](../docs/testing.md) for measurements. The [reviewed launcher](../docs/launch.md) measures a command you can run. The [broader workload study](../docs/expanded.md) tests an experimental choice of implementer. The sources below explain the design of those tests. Their performance figures do not transfer to this skill.

## Separating a valid answer from a correct one

The [diagnosis and submission study](../docs/final.md) tested two distinct hypotheses. With the source already selected, a cheaper first diagnosis could leave enough savings to cover corrections. Separately, a required JSON file map could prevent unusable submissions even when the model had written working code.

The [Codex app server reference](https://learn.chatgpt.com/docs/app-server) describes a per-turn output schema. The [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs) explains why schema-conforming content can still be mistaken. We checked these sources on 18 December 2026. We held the prompt fixed, changed enforcement on the implementation turn only and counted malformed JSON separately from behaviour failures. Both models had the same review obligation.

Locally, the larger diagnosis sample retained the credit and time advantage after review. A blind reading found three first reports with an exact location and working test but a weak or wrong explanation. Reviewing those reports mattered. On the separate implementation tasks, enforcement removed the observed formatting failures without consistently reducing total cost or time. These are measurements on supplied Python examples. The sources explain the mechanism.

### Which findings affect routing?

The [live comparison](../docs/live.md) tested the released commands with structured Luna submissions, supplied checks and one booked Sol High review in both arms. All 12 builds passed with either first model. On diagnosis the cost and time advantage persisted across 47 fully metered pairs, but the Luna-first route missed two of 48 deliveries. A reproduced failure establishes that a reported line ran. The explanation and the location still need independent assessment.

The [routing rule](routing.md#running-a-reviewed-diagnosis) therefore keeps Sol High for exact or unspecified diagnoses. Hosts can opt into Luna for preliminary triage with an existing review. The live study had no separate triage group. Its savings cannot establish equal quality or predict the cost of that narrower use.

The [earlier diagnoses](../docs/final.md) required a model-written test. The [earlier builds](../docs/launch.md) used prompted JSON. Their effect sizes belong to those protocols. The [mixed-workload study](../docs/expanded.md) does not determine a general delay allowance. Keep file discovery and repository changes direct.

## Testing work in an existing project

We checked the benchmark methods on 18 December 2026.

| Question | Research | How we tested it |
| --- | --- | --- |
| Can a generated test isolate the reported defect? | [SWT-Bench](https://swtbench.com/) checks whether a proposed test fails on faulty code and passes after repair. | We also required it to pass an alternative repair and a version with an unrelated change. A test tied to one implementation can fail even when the behaviour is correct. |
| Can a feature work without breaking its neighbours? | [FeatureBench](https://libercoders.github.io/FeatureBench/) pairs behaviour that needs to change with behaviour that must still pass. | We tested changes spanning modules and kept checks for established callers. Models received selected source files. They did not have to find those files themselves. |
| Can the agent trace a real issue? | [SWE-bench Lite](https://www.swebench.com/lite.html) and [BugsInPy](https://github.com/soarsmu/BugsInPy) supply faults tied to repository revisions. | We used six [repository repairs](../docs/repository-repairs.md) and separately injected faults into code extracts. The latter let us check a precise location and reproduction without claiming a new upstream discovery. |
| Does a lower individual rate reduce total cost? | [AI Agents That Matter](https://arxiv.org/abs/2407.01502) argues for measuring cost alongside task success. [Anthropic’s evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes the actual outcome from an agent’s account of its work. | We kept failures and required reviews, compared accepted results and repriced the same inputs without cache discounts. We separated jobs that switched models from repeat runs of the same model. |

## Choosing an owner

The product guidance in this section was checked on 10 December 2026. Confirm availability, permissions and rates on your own host.

| Design question | What the source supports | Decision in this skill |
| --- | --- | --- |
| Does using more agents help? | Controlled experiments found that coordination can help parallel work and hurt sequential tasks. Anthropic's production research system uses a lead agent and independent searches where breadth pays for the extra context. [Scaling agent systems](https://arxiv.org/abs/2512.08296) · [Production research system](https://www.anthropic.com/research/multi-agent-research-system) | Give one person or model ownership of a coupled change. Parallelise genuinely independent evidence gathering. |
| Do we need a separate router? | RouteLLM learns a cost-quality trade-off between models. Its results depend on the request distribution and do not include this skill's handoffs, repairs or warm context. Anthropic describes orchestrator-workers as useful when the necessary subtasks become clear during execution. [RouteLLM](https://arxiv.org/abs/2406.18665) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Start with the capable session already present. Compare the whole selected workflow with that session finishing directly. |
| When does checking beat another opinion? | Anthropic's evaluation guidance distinguishes the final environment state from an agent's account of its work. Agent evaluation research calls for holdouts, cost controls and reproducible comparisons. [Agent evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [AI Agents That Matter](https://arxiv.org/abs/2407.01502) | Freeze a task, test a correct reference and realistic faults, then grade the actual delivered result blind. Give both sides the same review opportunity. |
| What does Antigravity already do? | Its Orchestrator can pair a planner with an executor in one conversation. Selecting Neon for both at equal thinking levels runs it directly. Google's teamwork examples use different execution patterns for different tasks, including sequential solve-and-verify. [Model and effort selection](https://antigravity.google/docs/models/) · [Google's teamwork report](https://www.research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) | Inspect the effective pair, settings and current mode. Avoid buying a second layer of routing for the same unit. |
| Which model and speed did we buy? | OpenAI identifies Terra for visual reasoning and Luna for focused work. Codex publishes distinct rates for uncached input, cached input and output. Claude Code supports versioned model IDs in subagent definitions and can substitute models under some host settings. [OpenAI model selection](https://learn.chatgpt.com/docs/model-selection) · [Codex rates](https://learn.chatgpt.com/docs/pricing) · [Claude subagents](https://code.claude.com/docs/en/sub-agents) | Use those roles as hypotheses, pin settings and inspect receipts. Strong own-task evidence can justify a different choice. |

## Small projects and coordination

[YottaBot's One Agent Is Enough](https://yotta.bot/white-papers/one-agent-is-enough.pdf) compared solo work and four-worker teams building one Go service in Boo. It counted machine costs and included interruptions in elapsed time. There was one run per configuration, some restarts were excluded and the manager also implemented shared code. Its ratios cannot price a different host.

The distinction between assigning one owner and coordinating a team matters. [Selective read-only delegation](https://arxiv.org/abs/2612.02273) found lower median costs on its software engineering tasks. [Teams on ProgramBench](https://arxiv.org/abs/2610.17471) improved task scores at a higher cost. These studies motivated separate tests for a single cheaper owner, a forced team and the actual routing policy. See the [local evidence and limitations](owner-study.md).

### How the paper informed our tests

The following page numbers refer to the [paper](https://yotta.bot/white-papers/one-agent-is-enough.pdf) accompanying the [article](https://yotta.bot/news/one-agent-is-enough). The right column describes our local controls and their limits. See the [paired measurements](owner-study.md) for results.

| Claim to check | Local test and limit |
| --- | --- |
| Short work, shared decisions and one acceptance check favour one owner (pp. 3 to 5, 12) | Separate coupled state changes, independent modules and read-only judgements. Class was known in advance. Length alone was never the routing rule. [Task structure research](https://arxiv.org/abs/2512.08296) motivated this split. |
| Concurrent work buys speed or quality (pp. 4 to 8) | Compare actual overlapping workers with both solo owners on the same builds. Count elapsed time once. Blindly test observable behaviour before and after review. Equal passes leave maintainability and style open. |
| Cheaper workers barely affect the bill when management dominates (pp. 4, 8 to 10, 13) | Separate the manager, workers and required finish. Report manager share with and without review. Compare a single cheaper owner with no model manager. A cost multiple cannot establish the fraction of work that was productive. |
| Assignments, file returns, lookups and repeated instructions accumulate (pp. 9 to 10) | Charge all context, including transfers. Compare host selection and inline coordination. Input totals cannot identify the cost of any one activity. Interactive lookups and long-running sessions remain untested. |
| Repetition can dominate a run (p. 10) | Exercise timeouts, duplicate events and missing usage offline. Allow only a bounded assignment request in the study and reconcile every stage. This design cannot estimate the frequency of runaway polling. |
| Workers repeat setup and overwrite each other (p. 11) | Start from fixed interfaces and disjoint files. Compare worker output tokens with one Luna owner and check retained files after integration. Formatting can change bytes without changing behaviour. |
| Caching might change the ranking (p. 12) | Price observed cache reads and reprice both routes cold. Balance route order in the retest. Neither scenario simulates perfect future reuse. [OpenAI caching](https://developers.openai.com/api/docs/guides/prompt-caching/) and [Claude caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) have different accounting rules. |
| Strong checks may permit less review (pp. 12 to 13) | Use known faults, lock pre-review grades and count rescues and regressions. Preserve every required review. Selective delegation on review tasks remains unmeasured because the policies stayed direct. |
| Failure handling and operator choices limit generalisation (pp. 13 to 15) | Keep failed submissions, identify every owner, separate qualification, use withheld checks and report fresh validation separately. No transfer to other hosts, service costs, model families or large projects is assumed. |
