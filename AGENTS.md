# AGENTS.md

Guidance for AI coding agents working in this repository.

## What this repo is

A personal Python practice repo organized as daily exercises. Each `day_NN/` folder is a self-contained exercise:

- `notes.md`: the problem statement, sample data, expected output, and usually an implementation skeleton (type signatures, `TypedDict`s) to follow.
- `task.py` / `algorithm.py`: where the solution goes.
- `test_day_NN.py`: pytest tests for that day.

The exercises build on each other (for example, day 01 extends an earlier `defaultdict` salary aggregator with streaming input, filtering and extra metrics). Read `notes.md` first and keep to its signatures and output format, such as rounding rules.

## Tooling

Python 3.13 (`.python-version`), managed with **uv**. Dev tools are in the `dev` dependency group: pytest, ruff, mypy.

```bash
for d in day_*; do uv run --no-sync pytest "$d"; done   # all days, one run each
uv run --no-sync pytest day_01                      # one day
uv run --no-sync pytest day_01/test_day_01.py::test_name   # single test
uv run --no-sync ruff check .                       # lint
uv run --no-sync ruff format .                      # format
uv run --no-sync mypy day_01                        # type-check
```

`--no-sync` is needed while `src/python_mastery` doesn't exist (see Notes). For a compact one-day check of all four tools: `.claude/skills/day/scripts/check.sh 1`.

## Notes

- Day folders are not packages (no `__init__.py`), so pytest imports them in rootdir mode. Test files need unique basenames across days, hence `test_day_NN.py`. pytest puts each test file's folder on `sys.path`, so tests can import sibling modules directly (e.g. `from task import ...`). Every day has its own `task.py` and `algorithm.py`, so run one day per pytest run; a run across days imports the wrong module.
- `pyproject.toml` defines a `python-mastery = "python_mastery:main"` script and uses the `uv_build` backend, but there is no `src/python_mastery` package yet. This is uv's scaffold default and isn't used by the exercises, but it makes `uv sync` and plain `uv run` fail with "Expected a Python module at: src/python_mastery/__init__.py".
