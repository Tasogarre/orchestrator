# Finding a bug in an existing codebase

A Django form shows the same person four times. The problem only appears when a database join finds several matching rows. A fix that hides duplicate options can still reject a valid selection when the form is submitted. Can a cheaper implementer trace that behaviour, fix it and get through independent review for less than direct Sol?

[Results](#results) · [Cases](#what-the-tests-cover) · [Workflow data](repair-workflows.csv) · [Stage data](repair-stages.csv) · [All studies](testing.md)

For a diagnosis with all the relevant files and a failing example already supplied, see the [diagnosis command](../references/routing.md#running-a-reviewed-diagnosis). It cannot search the repository or apply a patch.

## Results

**Keep direct Sol High as the default for repository repairs.** Luna High with independent Sol High review was cheaper on all six jobs and faster on five. It needed the reviewer to turn three failures into working fixes. Neither route passed all six.

| Case | Sol credits | Luna credits | Sol seconds | Luna seconds | Sol before → after | Luna before → after |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Django form choices | 3.653 | 2.376 | 105.7 | 74.3 | Pass → Pass | Fail → Pass |
| youtube-dl filenames | 4.483 | 2.989 | 237.6 | 199.0 | Pass → Pass | Pass → Pass |
| SymPy matrix blocks | 4.064 | 3.137 | 73.3 | 106.8 | Pass → Pass | Fail → Pass |
| Django JSON keys | 3.201 | 2.086 | 104.7 | 89.5 | Pass → Pass | Pass → Pass |
| youtube-dl comments | 2.574 | 2.049 | 158.6 | 133.1 | Pass → Pass | Fail → Pass |
| Django field loading | 2.822 | 1.076 | 114.9 | 52.2 | Fail → Fail | Fail → Fail |
| **Total from unrounded rows** | **20.797** | **13.715** | **794.7** | **654.9** | **5/6 → 5/6** | **2/6 → 5/6** |

**What review bought.** The Sol reviewer corrected a circular import in Django, a SymPy addition that lost matrix dimensions and an invalid Python edit in the comment parser. The last edit failed syntax validation, so the reviewer received unchanged source. The SymPy patch passed the new multiplication check but failed an upstream addition test. Either check alone would have given an incomplete picture.

Review accounted for 13.444 of the Luna route’s 13.715 estimated credits (98.0%). The reviewer edited all six Luna submissions and three Sol submissions. A review edit counts as a rescue only when a failure becomes a pass. Neither reviewer turned a passing submission into a failing one on this panel.

**Cost and time.** With observed cache use, the Luna route used 34.1% fewer credits and took 17.6% less time overall. With all input priced as uncached, it used 38.882 credits against 57.546, a 32.4% reduction. Omitting each pair in turn leaves reductions of 29.7% to 36.8% in estimated credits and 11.4% to 24.0% in time. On SymPy alone, Luna took 33.5 seconds longer. Each route ran once per case, so these ranges cannot estimate run-to-run variation.

### When the report and the tests disagree

The issue description supplied with Django 14667 describes an operation like `only("name").defer("name")`. The reporter expected just the primary key. The accepted regression instead clears the restriction and loads all fields. Both routes implemented the reporter’s interpretation. Both failed two of the 30 upstream tests and the additional check.

After grading, we separately tested the reporter’s interpretation on the original revision, the reference fix and all four submitted snapshots. Both initial and both reviewed submissions passed it. The original and reference revisions failed it. This diagnostic did not change the grades. Without this pair both routes passed 5/5 after review, and Luna used 29.7% fewer credits and took 11.4% less time. In a live project, settle that disagreement before changing the contract.

## What the tests cover

Each row represents a different bug. Both routes started from the same revision. The file count is the number of Python files available to search inside the package, excluding test directories and test modules. It measures the search space, not the number of files read.

| Case and source revision | Files | Regression and surrounding checks | Additional input kept from both models |
| --- | ---: | --- | --- |
| [Django 13315](https://github.com/django/django/tree/36bc47069ce071e80c8129500de3b8664d2058a7) | 848 | Run the six `LimitChoicesToTests` for form choices constrained by joins. | Four matching rows, one excluded person and a callable filter. Check the choices, accept the valid submission and reject the excluded one. |
| [youtube-dl 19](https://github.com/ytdl-org/youtube-dl/tree/9a0942ad55bba714d6eaeb9ee4f66a138ec85e17) | 759 | Run all nine `TestYoutubeDL` cases including filename formatting. | Use the same environment variable in a folder and a video title. Expand only the folder. Keep a literal percent sign and pad 31 to 0031. |
| [SymPy 17630](https://github.com/sympy/sympy/tree/58e78209c8577b9890e957b624466e5beed7eb08) | 713 | Run the block matrix and matrix addition test files, including `test_issue_17624` and `test_zero_matrix_add`. | Multiply three copies with unequal block sizes (3 and 1, then 1 and 4). Check the cubed symbol and each zero block’s shape. |
| [Django 13757](https://github.com/django/django/tree/3f140dde51c0fe6c350acb7727bbe489a99f0632) | 850 | Run `model_fields.test_jsonfield.TestQuerying` on SQLite. | Compare a missing nested key with JSON null, zero, false and an empty string. Check both directions of `isnull`. |
| [youtube-dl 23](https://github.com/ytdl-org/youtube-dl/tree/a22b2fd19bd8c08d50f884d1903486d4f00f76ec) | 721 | Run both JavaScript conversion cases plus integer, URL, duration and date parsing. | Parse a nested object with line and block comments, a trailing comma, a URL and quoted double slashes. Compare the decoded data. |
| [Django 14667](https://github.com/django/django/tree/6a970a8b4600eb91be25f38caed0a52269d6303d) | 850 | Run the 30 tests in `defer` for field loading. | Start with only the value field. Defer that field and a relation, then clear deferrals. Verify the original query still loads the same fields. |

The upstream controls produced **128 passes, eight SQLite skips and one expected SymPy failure** across the six selections. We also wrote six separate behavioural checks. Each failed on the original revision and passed with the upstream fix. Skips and expected failures earn no additional passes. The SQLite result says nothing about Oracle.

## How we compared the routes

We fixed the prompts, cases, probes and decision rule before collecting the results. Each bug ran once per route, alternating which route went first. The comparison covers a host assigning a fresh job. A warm session, a different model or a host that chooses its own route may behave differently.

* **Direct** used GPT-6.2 Sol High to investigate and implement the fix.
* **Candidate** used GPT-6 Luna High. Its brief asked it to group related searches, trace the first broken assumption, inspect a working analogue and check neighbouring inputs and repeated work.
* **Both** had the same bug report and read-only search, file listing and line reads over production Python source. We requested exact replacements of unique text and up to eight batches of queries. One Sol review on the Luna route used nine batches on SymPy. We kept the extra work and cost in the comparison. Neither side could run tests, use a shell, inspect version history or fetch solutions.
* **Review** used a fresh GPT-6.2 Sol High session with the actual diff, amended source and permission to fix a concrete defect or incomplete submission. The reviewer saw neither hidden grades nor the implementer’s identity. A host applied edits only to known files and checked Python syntax.

For the candidate to qualify, it had to pass every case after review, lower total estimated credits both with and without cache discounts and take no longer overall. This is a decision rule for these six pairs. It sets no percentage target for future jobs.

We counted all implementation and review requests, source tool traffic and repairs at Standard speed. Elapsed time runs from opening the source through saving the reviewed patch. Shared preparation, coordinator conversation, independent grading and offline analysis are outside both routes. The check results describe the delivered files, not a live interactive debugging session.

We used the Standard credit rates frozen on 17 December 2026. Per million uncached input, cached input and output tokens respectively, Sol cost 50, 2.5 and 250 credits. Luna cost 2.5, 0.25 and 12.5. Cold estimates charge every input at its uncached rate. Neither estimate measures a change to a subscriber’s bill.

We used a fresh source archive for each anonymous submission. We applied the upstream regression tests separately from the proposed changes. In the workflow rows, `first_suite` and `final_suite` record the upstream checks. The matching `probe` columns record the extra example. The stage rows mark an unusable response with `valid=0`. Grading required a non-empty production change, a successful test command, matching reference counts and a pass on the additional check. We kept the initial and reviewed grades separate. Inspecting an accepted patch can reveal remaining risks beyond those tests.

The runner used Python 3.9.6, SQLite for Django and pytest 7.4.4 for SymPy. It disabled network access, treated Git version lookups as unavailable in source archives and exposed the legacy `py.test` alias for SymPy. The checks cover selected modules. They cannot establish compatibility with every platform, database, input or caller.

## Why these benchmarks?

[SWE-bench Lite](https://www.swebench.com/lite.html) pairs real issue reports with repository revisions and regression tests. We used four [dataset](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Lite/tree/6ec7bb89b9342f664a54a6e0a6ea6501d3437cc2) instances, identified by project and issue-fixing pull request above. [BugsInPy](https://github.com/soarsmu/BugsInPy/tree/11c5f1eea954a42132cfd06bf257766a7963e0fd/projects/youtube-dl/bugs) supplied two independently catalogued defects with buggy and fixed revisions. We used the original SWE-bench issue descriptions and wrote user-facing symptom reports for BugsInPy.

The panel deliberately samples problems that we could reproduce and grade offline. This local comparison uses a different environment, search interface and test selection from the [official SWE-bench evaluator](https://www.swebench.com/SWE-bench/guides/evaluation/). It is not a leaderboard score. Public bugs and fixes may be familiar to a model. [OpenAI’s audit of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) illustrates that risk on a different split. New test inputs reduce the chance of passing with a fix tailored to one example. They cannot rule out prior exposure.

The [offline tests](../tests/test_repository_repairs.py) reconstruct the comparison from the two CSV files and [results](results.json). They do not rerun the models. The package excludes raw sessions, submissions and hidden fixtures.
