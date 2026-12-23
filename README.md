# Claude Code starter kit for research computing on HPC clusters

Style skills, workflow commands and safety hooks for [Claude Code](https://claude.com/claude-code),
built for computational biology and data analysis on a shared HPC cluster with Slurm.

The style skills encode one researcher's conventions (figure style, script layout, statistics
defaults). Treat them as worked examples: install them, then edit them to match your own lab's
conventions. The workflow commands and safety hooks are general.

## What's inside

| Path | What it is |
|---|---|
| `skills/code-dev/` | Code organisation: numbered scripts with `#%%` cells, parameters at the top, `analysis/NN.name/{plots,data,tables}`, `src/` helpers, error handling, README/docs. |
| `skills/statistics/` | Non-parametric tests by default, multiple-testing correction, raw and corrected p-values, effect sizes, a `CONCLUSIONS.txt` per analysis. |
| `skills/visualization/` | Figure style: pdf + png + `_data.tsv` for every plot, fonts >= 14, gray two-category palette, `Blues` / `bwr`, box/violin conventions. |
| `skills/plan-first/` | `/plan-first <task>`: a fixed-shape plan (inputs, steps, numbered decisions, risks), then waits for approval. |
| `skills/review-analysis/` | `/review-analysis <path>`: three fresh, independent reviewer agents (code, statistics, conclusions); findings are verified before reporting; nothing is changed. |
| `skills/wrap-up/` | `/wrap-up`: updates docs, a decisions log, `CONCLUSIONS.txt` and memory before ending a session. |
| `skills/job-status/` | `/job-status [ids]`: read-only Slurm status with log diagnosis for failed jobs. |
| `hooks/format_python.sh` | After every edit: `ruff format`, auto-sort imports, `ruff check`; lint findings go back to Claude to fix. |
| `hooks/guard_lab_content.sh` + `tools/check_no_lab_specific_content.py` | Before `git push` (and `git commit` in repos that have a remote): blocks if the changes contain cluster paths, usernames, names, emails or study names. |
| `tools/python_delete_guard.py` | Before python/Rscript commands: forces a permission prompt if the inline code or script contains file-deletion calls. |
| `hooks/statusline.sh` | Status line `model | folder | ctx 34%`, so you can see when to `/compact` or `/clear`. |
| `CLAUDE.md.template` | Global instructions: short always-on core rules plus "invoke the skills". |
| `settings.snippet.json` | Hooks, permission rules (read-only commands allowed; push, PR and checkout/rebase ask first) and an auto-mode environment description. |

## Requirements

Claude Code, `bash`, `jq`, `python3` (3.8+), and `ruff` on PATH (or set `RUFF` in
`hooks/format_python.sh`). `/job-status` assumes Slurm.

## Install

```bash
git clone <this repository> claude-code-hpc-starter
bash claude-code-hpc-starter/install.sh
```

The installer copies everything into `~/.claude/` and **never overwrites existing files**; it
reports what it skipped so you can merge by hand. Then:

1. Edit `~/.claude/settings.json`: replace the `/path/to/...` placeholders.
2. Edit `STATIC_PATTERNS` in `~/.claude/tools/check_no_lab_specific_content.py`: add your cluster,
   storage, lab, name, email and study patterns (your username and home/scratch storage paths are
   added automatically).
3. Adjust the style skills in `~/.claude/skills/` to your conventions.
4. Restart Claude Code and run `/skills` to check that the skills are listed.

## Day-to-day use

- Ask for work normally: Claude invokes `code-dev`, `statistics` and `visualization` by itself
  before coding, testing or plotting (typing `/visualization` forces it).
- `/plan-first <task>` at the start of anything non-trivial; answer its numbered decisions.
- `/job-status` instead of "check status"; `/loop 30m /job-status` to poll in the background.
- `/review-analysis <path>` before committing or trusting results.
- `/wrap-up`, then `/clear`, between unrelated tasks; `/compact` to shrink a long session but keep
  working on the same task.

## Prompts that work well

- "Create a plan and share it with me before you continue."
- "Start independent agents to review the code, strategy, data and conclusions. Let them treat
  memory as an unverified source of information."
- "Are you sure about X? Show me where in the output that comes from."
- "Check state-of-the-art literature to verify the correctness of the strategy."
- "Don't overinterpret, stay reasonable, precise and thorough."
- "You can continue with the plan, but don't delete any files; archive superseded scripts instead."

## Design notes

- Skills must live in `~/.claude/skills/<name>/SKILL.md` with `name` and `description`
  frontmatter; flat `.md` files are not discovered. Skills load on demand, which keeps the
  always-on context small; `CLAUDE.md` holds only the core rules.
- Hooks are enforced by Claude Code itself; `CLAUDE.md` rules are instructions Claude usually, but
  not always, follows. Put anything that must never happen in a hook or permission rule.
- The lab-content guard skips commits in repositories without a remote (nothing can leave the
  machine) and always checks pushes. On a first push without an upstream it scans the current
  files, not past commits: to publish a repository that started local-only, push a fresh,
  scrubbed history.
- The delete guard does not see deletions inside imported modules or `python -m` code.
- Leave auto-compaction at the default; a very large auto-compact window makes long sessions
  slower and less accurate.

## License

MIT, see `LICENSE`. `tools/check_no_lab_specific_content.py` is adapted from PerturbNMF
(MIT); see `NOTICE`.
