---
name: wrap-up
description: Use when the user asks to update memory, document what was done, write conclusions, or wrap up, pause or hand over a task before ending or clearing a session
---

# Wrap up a work session

Bring the project's written record up to date so a fresh session can continue without this
conversation. Never delete files while doing this.

## Steps

1. **Inventory**: list what changed this session: scripts created or edited, outputs written,
   Slurm jobs submitted (IDs and state), decisions taken and parameters chosen.
2. **Docs**: update the project README and `docs/README.md` for new or changed scripts (purpose,
   inputs, outputs, how to run). Create them if missing.
3. **Decisions log**: append the parameters and decisions (with reasons) to the analysis folder's
   decisions or methods notes; create `analysis/NN.name/DECISIONS.md` if none exists.
4. **Conclusions**: if an analysis produced results, write or update `CONCLUSIONS.txt` per the
   `statistics` skill (findings with effect sizes, limitations, hypotheses, next steps). Do not
   overstate.
5. **Memory**: update the existing project memory file rather than creating a duplicate; record
   current state, what is running, what is blocked, and the next step, with absolute dates. Keep
   its `MEMORY.md` line short (under ~150 characters). Save any new user feedback as a feedback
   memory.
6. **Report**: list each file touched with a one-line summary, then the next 1-3 steps. Suggest
   `/clear` if the next task is unrelated.
