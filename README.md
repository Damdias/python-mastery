# Python Mastery

My daily and weekly Python practice.

## Progress

| Exercise | Topic | Status |
| --- | --- | --- |
| [Day 01](day_01/notes.md) | Salary aggregator: streaming input, filtering, metrics | Done |
| [Day 02](day_02/notes.md) | Transaction processor: completed-only filtering, lazy batches; Two Sum | Done |
| [Day 03](day_03/notes.md) | Multi-tenant duplicate document detection: normalization, lazy streaming; Longest Consecutive Sequence | Done |
| [Day 04](day_04/notes.md) | Order transformer: flatten nested orders, financial summary; Longest Substring Without Repeating Characters | Done |
| Week 01 | Salary report command-line tool | To do |

## Layout

- `day_NN/`: one exercise per day (`notes.md`, `task.py`, `algorithm.py`, `test_day_NN.py`)
- `week_NN/`: a small project that builds on that week's exercises

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.13.

## Commands

```bash
for d in day_*; do uv run --no-sync pytest "$d"; done   # run all days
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
