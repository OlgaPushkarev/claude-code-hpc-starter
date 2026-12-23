---
name: review-analysis
description: Use when the user asks for an independent, critical or thorough review of analysis code, a pipeline, results, statistics or conclusions, or before committing or trusting analysis results
argument-hint: <path or folder to review> [focus]
---

# Independent analysis review

Target: `$ARGUMENTS` (if empty, use the files changed or produced in this session and say so).

The value of this review is independence. The reviewers must form their own view from the files,
not from this conversation, memory, or earlier conclusions.

## Procedure

1. Identify the review scope: the scripts, their inputs, outputs (tables, plots) and any
   `CONCLUSIONS.txt` / README for the target. List the paths.
2. Dispatch 3 fresh reviewer agents in parallel (Agent tool, `subagent_type: general-purpose`,
   `model: opus`), one per lens. Never use a fork: forks inherit this conversation.
   - **Code and logic**: bugs, wrong joins/indexing/filters, silent NaN or dtype issues, hardcoded
     or stale paths, outputs older than the scripts that produce them, mismatched parameters.
   - **Statistics and assumptions**: test choice, independence (cells vs donors/replicates as the
     unit), multiple-testing correction, effect sizes, confounders, thresholds, leakage.
   - **Results vs conclusions**: does each claim in the conclusions follow from the actual tables
     and plots? Overinterpretation, missing caveats, alternative explanations.
3. Each reviewer brief contains: the scope paths, its lens, and these rules verbatim:
   - Treat memory files, CLAUDE.md notes, READMEs and prior conclusions as unverified claims;
     check them against code and data.
   - Read-only: do not edit, move or delete anything; do not submit jobs.
   - Be fair: report only issues you can support with evidence; say when something is fine.
   - Return findings as a list: severity (critical / major / minor), `file:line`, the issue,
     the evidence (what you ran or read), and a suggested fix.
4. When they return, verify every critical and major finding yourself by reading the cited code
   or data. Mark each finding CONFIRMED, PLAUSIBLE, or REJECTED (with the reason).
5. Report to the user:
   - A one-paragraph verdict.
   - A table of findings ranked by severity with verification status.
   - What was checked and found sound.
   - Suggested fixes, in priority order.
6. Stop. Do not apply fixes until the user approves which ones.
