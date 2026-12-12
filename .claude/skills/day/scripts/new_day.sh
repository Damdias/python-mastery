#!/usr/bin/env bash
# Usage: new_day.sh <day-number>   Creates day_NN/ with empty exercise files.
set -eu
cd "$(dirname "$0")/../../../.."
n=$(printf "%02d" "${1:?day number required}")
dir="day_$n"
mkdir -p "$dir"
for f in notes.md task.py algorithm.py "test_day_$n.py"; do
  [ -e "$dir/$f" ] || : > "$dir/$f"
done
echo "ready: $dir"
