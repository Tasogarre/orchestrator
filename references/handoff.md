# Model choices and handoffs

## Choose a model the host can actually run

| Job | Codex | Claude Code |
| --- | --- | --- |
| Fresh build of four independent Python list functions | Use one GPT-6 Luna Low owner when all [cost and quality conditions](routing.md#choosing-before-the-first-model-call) hold | Haiku 5.5 Medium is a candidate for narrow, testable work |
| [Diagnosis with source and checks supplied](routing.md#running-a-reviewed-diagnosis) | Start with Sol High. Only explicit `--triage` with verified source, isolation and a booked Sol High review can qualify for GPT-6 Luna Low. Omit it if exact localisation matters or the caller is unsure. The reviewer can correct the report only. | No Claude measurement for this route. |
| [Repository diagnosis and repair](../docs/repository-repairs.md) | Keep GPT-6.2 Sol High as owner. Verify the actual patch against the agreed behaviour. | The Codex comparison does not cover Claude. |
| Another single owner | GPT-6.1 Terra High is an option when its capability is relevant and the job justifies the cost | Sonnet 5.5 High for broader implementation and repair |
| Capable current owner or fresh finisher | GPT-6.2 Sol High for consequential planning, final acceptance or an independent finish | Opus 5.5 High for consequential planning, final acceptance or an independent finish |

Choose one viable route. Never send the same task through every tier to find the cheapest model. Do not infer that Terra is needed between Luna and Sol. A family name, alias or fast parent session does not establish the child's model, effort or speed. For controlled comparisons, pin Standard speed explicitly and set identical finishing obligations on both arms. For Claude coding tasks like the [nine-task study](claude-subscription-study.md), consider Sonnet High for implementation with the required checks and finishing when every delivery must pass. It delivered 27/27 at the lowest estimated cost among routes that passed all 27. Haiku Medium delivered all 18 bounded transformations and eight of nine repository changes after finishing. Consider it first for comparable bounded work with a qualified check.

For static charts, tables and calendars like the [tested screenshot panel](subscription-study.md), price Luna first when accuracy and cost lead. Terra High is a faster alternative to Luna on that panel. Verify actions separately before using static-image results to route interactive computer work.

## Dispatch and finish

**Put review ownership in the task the recipient actually reads.** The caller sending work to an orchestrating parent names who will book the review. The parent includes that assignment in each worker or finisher brief. Use the actual model, effort and booking arrangement. A skill cannot see a caller's unannounced review schedule.

| What is arranged | Sentence for the outgoing task |
| --- | --- |
| Harness has booked the reviewer | “The external harness will run a fresh Opus High finisher on your actual submission afterwards.” For GPT, name the scheduled Sol High finisher. Return the submission for that review. |
| Parent owns a compulsory review | To the parent: “You own the required independent review. Arrange one fresh family finisher after implementation.” To the worker: “Return your submission and checks to the parent. The parent will arrange the review.” |
| Checks can establish success | “Return your submission and checks to the parent. The parent will arrange a fresh finisher if the evidence is insufficient.” |
| Recipient is the booked finisher | “You are the assigned independent reviewer. Inspect this submission and return your findings and final checks to the parent.” |

When a required review has no confirmed owner, resolve that with the caller before booking it. Keep acceptance pending until the named review has actually returned. The family decision owner checks the final submission, the evidence and any required review. Confirmation can use those results in the existing session. A separate call is needed only for missing judgement or required independence.

Give the owner the goal, owned paths, visible contract, permitted submission tool, checks and stop condition. Send only the context it needs. An exported directory can be writable without Git history. When the task authorises edits and the workspace is freshly exported or its write boundary is uncertain, give the worker a concrete first action through the authorised submission tool. Have it create a temporary file in the owned directory, write a value, read it back and remove it. Record success or the actual error before implementation. Respect a genuine denial.

Use one writer per coherent unit. Stop that writer before a fresh finisher starts. Give the finisher the contract and actual diff, scoped write access, and the instruction to preserve correct behaviour and repair demonstrated defects. Rerun acceptance after repairs. If two attempts fail the same check, diagnose the shared assumption before spending more.

Parallel readers can inspect independent questions when the user and host permit it. Parallel writers need disjoint behaviour as well as disjoint paths, isolated workspaces, a common base and enough benefit to cover integration. A shared schema, lockfile or runtime usually calls for one owner. Workers must not recursively hire more agents.
