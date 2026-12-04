# Advent of Code 2026

Python 3.15+ setup managed with `uv`.

## Project Layout

- `src/aoc2026/dayXX.py` — Solution module with `part1(raw: str)` and `part2(raw: str)`
- `tests/test_dayXX.py` — Example-based tests for the day
- `inputs/dayXX.txt` — Puzzle input for the day

## Daily Workflow

### 1. Scaffold a new day

```bash
uv run aoc new 2
```

This creates `src/aoc2026/day02.py`, `tests/test_day02.py`, and `inputs/day02.txt`. Existing files are never overwritten.

### 2. Add your puzzle input

Paste your puzzle input into `inputs/dayXX.txt`.

### 3. Add the example test

Open `tests/test_dayXX.py`, paste the example from the puzzle description into `EXAMPLE`, and update the expected values in `test_part1()` and `test_part2()`.

### 4. Implement and test

Write your solution in `src/aoc2026/dayXX.py`, then run:

```bash
# Run all tests
uv run pytest

# Or run just one day's tests
uv run pytest tests/test_day02.py
```

### 5. Run on your real input

```bash
# Run both parts
uv run aoc 2

# Run only Part 1 or Part 2
uv run aoc 2 -p 1
uv run aoc 2 -p 2

# Run against a custom input file
uv run aoc 2 -i path/to/example.txt
```

## Starting Fresh (Reset a Day)

If you want to wipe your solution and tests for a day back to clean boilerplate:

```bash
# Reset src/aoc2026/day01.py and tests/test_day01.py (keeps inputs/day01.txt)
uv run aoc reset 1

# Also clear inputs/day01.txt
uv run aoc reset 1 --input
```

## Tooling

- **Formatting, linting, and type-checking**: handled automatically in Zed IDE via `ruff` and `ty`.
- **Testing**: `uv run pytest`.
