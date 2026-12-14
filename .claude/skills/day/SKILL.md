---
name: day
description: Work on one daily exercise in this python-mastery practice repo (day_NN folders). Use when the user mentions a day ("day 1", "day_01", "today's task"), asks to review, test, hint at or solve an exercise, or wants to start a new day.
argument-hint: "<day number> [review|hint|solve|test|new]"
---

# Daily exercise

Work on exactly one `day_NN/` folder. The day number comes from the arguments or the user's message; if none is given, use the highest-numbered `day_*` folder.

## Keep context small

- Read only that day's files: `notes.md`, `task.py`, `algorithm.py`, `test_day_NN.py`. Don't open other days unless `notes.md` says the exercise builds on one, and then read only the file it refers to.
- Don't list or search the whole repo, and never open `.venv/`, `.mypy_cache/`, `.ruff_cache/`, `.pytest_cache/` or `__pycache__/`.
- Read `notes.md` once per session and don't re-read files you just edited.
- Run checks only through the script below. It prints one line per tool and only the end of any failure output.
- Keep replies short: what's wrong, the fix, and the check result. No restating the problem statement.

## Check

```bash
.claude/skills/day/scripts/check.sh <N>
```

It runs ruff check, ruff format --check, mypy and pytest on `day_NN/` only. It uses `uv run --no-sync` because `pyproject.toml` names a `src/python_mastery` package that doesn't exist, which makes a plain `uv run` fail. "pytest: no tests yet" isn't a failure.

To run one test: `uv run --no-sync pytest day_NN/test_day_NN.py::test_name -q --tb=short`.

## Modes

This is a practice repo: the user writes the solutions. If no mode is given, use **review**.

- **review**: run the check, then point out bugs, edge cases `notes.md` asks for (rounding, filtering, empty input) and more idiomatic Python. Don't rewrite their code; show at most small snippets. If every check passes and both `task.py` and `algorithm.py` are complete, then run the `finish-day` skill to update the docs.
- **hint**: give one next step or a concept to look up, not code.
- **solve**: write a full solution only when the user asks for it explicitly. Follow the skeleton in `notes.md` exactly (names, `TypedDict`s, signatures, output format).
- **test**: write pytest tests in `test_day_NN.py` from the sample data and expected output in `notes.md`, plus edge cases. Import sibling modules directly (`from task import ...`).
- **new**: run `.claude/skills/day/scripts/new_day.sh <N>`, which creates the folder with empty files, then ask the user to paste the problem into `notes.md`.
