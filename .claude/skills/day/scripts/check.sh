#!/usr/bin/env bash
# Usage: check.sh <day-number>   e.g. check.sh 1
# Runs ruff, mypy and pytest on one day folder and prints only what failed.
set -u
cd "$(dirname "$0")/../../../.." || exit 1
dir=$(printf "day_%02d" "${1:?day number required}")
[ -d "$dir" ] || { echo "no such folder: $dir"; exit 1; }

status=0
run() {
  local name=$1; shift
  out=$("$@" 2>&1); local rc=$?
  if [ $rc -eq 0 ]; then
    echo "$name: ok"
  elif [ "$name" = pytest ] && [ $rc -eq 5 ]; then
    echo "pytest: no tests yet"
  else
    status=1
    echo "$name: FAILED"
    printf '%s\n' "$out" | tail -n 40
  fi
}

run ruff   uv run --quiet --no-sync ruff check --output-format=concise "$dir"
run format uv run --quiet --no-sync ruff format --check --quiet "$dir"
run mypy   uv run --quiet --no-sync mypy --no-error-summary --no-pretty "$dir"
run pytest uv run --quiet --no-sync pytest "$dir" -q --tb=short --no-header -p no:cacheprovider
exit $status
