---
name: finish-day
description: Update the README and other docs after both the task and the algorithm of a day_NN/ exercise are complete. Use when the user says a day is done or finished, asks to update the README or docs for a day, or when a review finds that a day passes every check. It does not solve or change code.
argument-hint: "<day number>"
---

# Finish a day

Record a completed `day_NN/` exercise in the docs.

The day number comes from the arguments or the user's message; if none is given, use the highest-numbered `day_*` folder.

## 1. Confirm it is complete

All of these must be true:

- `.claude/skills/day/scripts/check.sh <N>` passes: ruff, format, mypy and pytest. "pytest: no tests yet" doesn't count.
- `task.py` and `algorithm.py` have no `...` or `# Your implementation` left.
- The algorithm tests in `test_day_NN.py` are uncommented.

If any is false, change no docs. Say what is left and stop.

## 2. Update the docs

Read `day_NN/notes.md` (for the titles) and `README.md`.

- **README.md, Progress table:** add or update the day's row, in day order, above any week rows that come after it:
  `| [Day NN](day_NN/notes.md) | <task in a few words>; <algorithm name> | Done |`
  Match the wording style of the existing rows. Don't change other rows' status.
- **README.md, other sections:** edit only what this day made wrong, such as a new command, folder or requirement.
- **AGENTS.md:** edit only if the day changed tooling, layout or conventions. Most days don't.

Don't edit `notes.md` or any `.py` file, and don't write new doc files.

## 3. Report

List the files changed and the rows or lines added. If nothing needed changing, say so. Don't commit unless the user asks.
