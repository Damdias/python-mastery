# Python Mastery

My daily and weekly Python practice.

## Progress

| Exercise | Topic | Status |
| --- | --- | --- |
| [Day 01](day_01/notes.md) | Salary aggregator: streaming input, filtering, metrics | Tests written, solution to do |
| [Week 01](week_01/notes.md) | Salary report command-line tool | To do |

## Layout

- `day_NN/`: one exercise per day (`notes.md`, `task.py`, `algorithm.py`, `test_day_NN.py`)
- `week_NN/`: a small project that builds on that week's exercises

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.13.

## Commands

```bash
uv run --no-sync pytest            # run all tests
uv run --no-sync pytest day_01     # run one day
uv run --no-sync ruff check .      # lint
uv run --no-sync ruff format .     # format
uv run --no-sync mypy day_01       # type-check
```

`--no-sync` is needed because `pyproject.toml` points to a `src/python_mastery` package that doesn't exist. On a fresh clone, install the tools first with `uv sync --no-install-project`.

## Routine

1. Read `notes.md`.
2. Write the solution yourself.
3. Run the tests and type check.
4. Review, then commit.
