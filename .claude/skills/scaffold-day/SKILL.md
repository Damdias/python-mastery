---
name: scaffold-day
description: Format the notes.md of a day_NN/ exercise as clean Markdown, then create task.py, algorithm.py and test_day_NN.py from it, using the skeletons in the notes and unit tests for both, with the algorithm tests commented out until the task is done. Use when the user has added notes.md to a day folder and wants the files set up, scaffolded or generated. It does not solve the exercise.
argument-hint: "<day number>"
---

# Scaffold a day from notes.md

Turn `day_NN/notes.md` into a ready-to-solve folder laid out like `day_01/`. The user writes the solutions.

The day number comes from the arguments or the user's message; if none is given, use the highest-numbered `day_*` folder. If `notes.md` is missing or empty, stop and ask the user for it.

## Guardrails

- **Add files only,** except for the layout of `notes.md` (step 2). Never edit, overwrite, rename or delete any other existing file. If a target file already exists, skip it and say so, even if it is empty.
- **No extra code.** Solution files hold only the code `notes.md` shows. Don't implement function bodies, and don't add helpers, classes, docstrings, comments, `__main__` blocks or interactive demos.
- **No new libraries.** Don't add dependencies or run `uv add`, `uv sync` or `pip`. Use only the imports in the skeletons; tests may also use `pytest`, which the project already has.
- **Don't invent requirements.** If `notes.md` is unclear or contradicts itself, ask.

## Steps

### 1. Read the notes

Read `day_NN/notes.md` in full. It has two parts, **Task** and **Algorithm**. For each, collect:

- the implementation or function skeleton
- sample data and expected output
- business and technical requirements, constraints and checklist
- the test cases or scenario table

If a part has no skeleton, don't create its file or tests; say so.

Also read `day_01/task.py`, `day_01/algorithm.py` and `day_01/test_day_01.py` once, for style only. Copy no code from them.

### 2. Format the notes

Rewrite `notes.md` as clean Markdown in the style of `day_01/notes.md`. Do this on every run, even if the other files already exist. If it is already clean, leave it alone.

First copy the original to the scratchpad or another temporary folder outside the repo, since an uncommitted `notes.md` can't be restored from git.

Change the layout only:

- `#` for the title, `##` and `###` for the sections
- fenced code blocks with a language for code, sample data and expected output, with line breaks and indentation restored
- Markdown tables for tab-separated tables, lists and `- [ ]` for checklists

Keep all wording, names, values, signatures and expected output as written. Remove only leftovers from web page widgets that repeat or mean nothing outside the page (stray numbers, `Index 0` labels, progress counters such as `0/10`). If you can't tell whether something is a leftover, keep it.

### 3. Create the solution files

- `task.py`: the Task skeleton.
- `algorithm.py`: the Algorithm skeleton.

Notes pasted from a web page often lose line breaks (`Iteratorfrom typing import ...`, `class X(TypedDict):    id: int`, several `assert`s on one line). Restore line breaks and indentation only. Keep every name, type, signature, default value and the `# Your implementation` / `...` body exactly as written.

### 4. Create the tests

`test_day_NN.py` covers both files, in the style of `day_01/test_day_01.py`:

- import with `from task import ...` at the top; the `from algorithm import ...` line belongs in the Algorithm section below
- type annotations, `-> None` on every test
- one `test_<behaviour>` function per scenario, with a small builder function for repeated records
- Task tests first, then the Algorithm section, commented out

Cover every row of the scenario table, every listed `assert`, the sample data with its expected output, and each requirement or checklist item that a test can observe (for example input not modified, lazy output, order kept). Add no cases beyond what the notes state. No `print` calls.

#### Algorithm section

The user does the task first, so the algorithm tests stay commented out until they are ready for them. Keep them in the same file, as one separate section at the end:

```python
# =============================================================================
# Algorithm tests
# Finish the task first, then uncomment the block below (select it, Cmd+/).
# =============================================================================

# from algorithm import two_sum
#
#
# def test_two_sum_finds_pair() -> None:
#     assert two_sum([2, 7, 11, 15], 9) == (0, 1)
```

- The names above only show the layout; take the real ones from `notes.md`.
- Everything only the algorithm tests need goes inside the block: imports (no `# noqa`, which ruff reports as unused here), builders, constants and tests. Uncommenting the block must be the only edit the user has to make, and the file must pass lint both before and after.
- Prefix each line with `# ` (a bare `#` on blank lines). Leave the banner separated from the block by a blank line so it is not uncommented with it.

### 5. Format and check

Write the Algorithm section uncommented at first, so it gets formatted and checked like the rest. Format only the files you just created:

```bash
uv run --no-sync ruff format <new files>
.claude/skills/day/scripts/check.sh <N>
```

The bodies are still `...`, so failing tests and mypy `empty-body` errors are expected. Don't fix them by writing code. Do fix anything else in the new files: syntax or import errors, lint findings, wrong expected values.

Then comment out the Algorithm section and run `check.sh` again. ruff and format must pass, and pytest must collect only the Task tests.

## Report

Keep it short:

- files created, and files skipped because they already existed
- whether `notes.md` was reformatted, what was removed from it, and where the original copy is
- requirements in the notes that no test covers
- that the algorithm tests are commented out at the end of the test file, to uncomment once the task is done
- the check result, saying which failures are only because nothing is implemented yet

Every day has its own `task.py` and `algorithm.py`, so run tests one day at a time. A run across several days can import another day's module.
