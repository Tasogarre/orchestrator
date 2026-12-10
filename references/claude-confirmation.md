# Claude 5.5 confirmation test, version 1.1

**Decision to make:** does letting the current Opus session choose an owner reduce the cost of a correct delivery compared with keeping that work in Opus? Sonnet and Haiku also get direct baselines. This is a frozen protocol. There have been zero live Claude runs in this study.

## What is already frozen

The [schedule and case commitments](../docs/claude-confirmation.json) pin nine private task packets, 27 matched blocks, arm order and review obligations. Six cases exercise bounded data transformations. The three repository cases cover service-tier selection, dependency ordering and a four-format ledger migration. The cases have been used in GPT testing. They are a fixed panel for measuring transfer to Claude. Generalisation to new projects needs fresh tasks.

The sensor release gate includes the ordering case that survived an independently designed fault in the GPT study. The service-tier starter explicitly lists its writable deliverables. This prevents the frozen grader from penalising a documentation edit that an owner reasonably thought was allowed.

Each commitment is SHA-256 of a UTF-8 JSON object mapping relative packet paths to lowercase SHA-256 content hashes, sorted by path with compact separators. Before launching a model, run `python3 scripts/verify_claude_panel.py PATH_TO_PRIVATE_CASES` from the skill checkout. It hashes files without executing them. Solvers receive only the visible starter and task. The operator keeps the private packets and separately verifies the public role-definition digest. Bind the released skill to its Git commit before launch. A changed task, gate, model, price basis or policy gets a new protocol version before results are opened.

| Arm | Who owns the work | What counts |
| --- | --- | --- |
| Haiku direct | Haiku 5.5 Medium | Actual owner and any required repair or finish |
| Sonnet direct | Sonnet 5.5 High | Same obligations |
| Opus direct, primary baseline | Opus 5.5 High | Same obligations |
| Released skill, primary candidate | Opus 5.5 High makes the choice inline | Parent work plus every selected owner, finish, failed attempt and repair |

Each case runs three times per arm, for **108 workflows**. Every arm in repeat one receives a fresh Opus High finish with write access. Repeats two and three allow deterministic acceptance where qualified. Give one fresh Opus High repair on a failed or insufficient gate, equally for every arm. A required independent finish fulfils that opportunity. Rerun verification once and record a remaining failure. Up to 243 workflow model stages plus three separate subscription/transport qualification stages is the ceiling for this design. Seek a new run window before execution.

## How to run it

1. **Qualify the host.** Confirm the signed-in Claude subscription, sufficient included allowance and no usage-credit overage, API key, alternate provider, Fast mode or model fallback. Verify the exact model and effort with an observed host receipt for each role. Keep credentials in the trusted host transport. Deny host files, prior workspaces, oracle files, network and nested tools to model-controlled commands. A worktree alone cannot establish this. Record the allowance before and after each block.
2. **Qualify the grader.** In the blank guest, run the reference and deliberately faulty controls through the same public entry points used for submissions. Check an ordinary success, compatibility and a failure or boundary. Keep at least one separate hidden oracle for final scoring. The manifest reserves four dependency test methods and 22 of 87 ledger examples for the release gate. The remaining methods and 65 ledger examples stay hidden for final grading. If a frozen check or negative control fails calibration, stop the panel and version the correction before admitting any Claude workflow.
3. **Run in order.** Use one 1 GiB guest and one active model. Start each stage in a fresh context and reset the workspace to the exact starter or sealed predecessor. Deliver the same task and tools to all four arms. The policy parent sees the pinned skill and the choices it can really execute. In the primary comparison, charge its decision even when it stays direct. Expose the budget/deadline and the same release-gate availability to both sides.
4. **Lock results blind.** Assign opaque submission IDs and shuffle their order. Keep model names, timing, prompts, costs and the assignment key outside the grader. Run the unchanged public tests and hidden behaviour checks through the final public interface. Record critical defects, repairs, unchanged starters, repeatability and failures. Freeze grades and digests before revealing any arm. Never treat generated input vectors as independent model runs.
5. **Close the ledger.** Deduplicate per-request usage for every arm, including failed and retried requests. Track uncached input, cache writes by TTL, cache reads, output, model-active seconds and end-to-end elapsed time. Record metered setup, test authorship and grading separately. Capture rates, currency, tier and date from the actual provider at launch. Price each request in its own context-length band before adding it to the arm. At the protocol date, Haiku 5.5 had different rates above 100,000 prompt tokens. Recheck that boundary and cache-write rates at execution. Include both observed-cache and all-input-cold estimates. Use actual plan-quota deltas only when attributable. Shared or rounded allowance readings cannot price individual arms. Report any residual unknowns and clean up the disposable environment.

## What would justify a change

Require all critical checks and all 27 paired deliveries to pass, with zero additional severe defects. Report the primary candidate against direct Opus on identical blocks. Also report against direct Sonnet and Haiku so an expensive baseline cannot hide a simpler winning route. Show acceptance count, total cost including failures, cost per accepted delivery, paired elapsed seconds and both review strata. Keep each task's three repeats together in a paired task-level bootstrap (10,000 draws, seed 55201), and show the individual repository results. Nine tasks limit precision.

Promote the candidate for this panel only if it saves at least 20% against direct Opus at both observed and all-cold rates, the upper bound of its 95% paired cost-ratio interval is below 1 at observed rates, and neither review stratum costs more at observed rates. Speed is secondary. If a cheaper fixed owner matches correctness, name it. A failed quality gate, unverified identity, incomplete cost coverage or an interrupted block cannot support a savings claim. Preserve partial evidence and report the remaining blocks.

[Claude model IDs](https://platform.claude.com/docs/en/models/overview) · [Claude price bands and cache rates](https://platform.claude.com/docs/en/about-claude/pricing) · [Claude Code model and effort controls](https://code.claude.com/docs/en/model-config) · [Claude Code usage and credits](https://code.claude.com/docs/en/costs)
