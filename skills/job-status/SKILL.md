---
name: job-status
description: Use when the user asks to check status of Slurm jobs, whether jobs finished, failed or are pending, or to check job logs on an HPC cluster
argument-hint: [job IDs or name pattern]
---

# Slurm job status

Scope: `$ARGUMENTS` (job IDs or a name pattern; if empty, all of the user's jobs from the last
2 days). Read-only: never `scancel`, resubmit or change jobs without asking.

## Commands

```bash
squeue -u $USER -o "%.12i %.30j %.9P %.8T %.10M %.10l %.6D %R"
sacct -u $USER -S now-2days -X --format=JobID,JobName%30,Partition,State,ExitCode,Elapsed,MaxRSS,ReqMem,End
# For each FAILED / OUT_OF_MEMORY / TIMEOUT / CANCELLED job:
sacct -j <id> -X -n --format=StdOut%200,StdErr%200,WorkDir%200
tail -n 40 <stderr or stdout path>
```

Expand `%j`, `%x`, `%A`, `%a` placeholders in the StdOut/StdErr paths before reading them. Add
`--format=JobID,MaxRSS,Elapsed` without `-X` when memory per step matters.

## Report

1. Counts: running / pending / completed / failed.
2. A table of the jobs in scope: ID, name, state, elapsed, exit code; pending jobs with their reason.
3. For each failure: the key error lines from the log and the likely cause (OOM: compare MaxRSS
   with ReqMem; TIMEOUT: compare Elapsed with the limit; code error: the traceback line).
4. A recommendation (e.g. resubmit with more memory, fix line X) and wait for approval.
5. If a dependency chain is involved, say which downstream jobs are blocked or will never start
   (`DependencyNeverSatisfied`).
