---
name: plan-first
description: Use when the user asks for a plan before implementation, asks to explain what will be done before doing it, or wants to validate decisions before running an analysis or pipeline
argument-hint: <task description>
---

# Plan first, then wait for approval

Task: `$ARGUMENTS` (if empty, the task currently under discussion).

Investigate first (read the relevant scripts, data headers, memory, docs) so the plan rests on
facts. Do not modify files or submit jobs while planning.

## The plan, in this order

1. **Goal**: one or two sentences restating what the user wants and why.
2. **Inputs**: every data file and script to be used, with paths, verified to exist (state size,
   format, key columns or obs/var fields you checked).
3. **Steps**: numbered; for each, what it does, the tool or method, where the code goes
   (`analysis/NN.name/` or `src/`), and expected outputs with paths.
4. **Decisions to validate**: each open choice (thresholds, test, covariates, normalization,
   reference set) with the options, your recommendation, and the reason. Number them so the user
   can answer "3: option b".
5. **Compute**: whether Slurm jobs are needed, partition, rough resources and run time, and the
   dev-partition smoke test you will run first.
6. **Risks and unknowns**: what could invalidate the result and how you will check for it.
7. **Not doing**: anything adjacent you are deliberately leaving out.

End with the question of whether to proceed, then stop and wait for the user's answer.
