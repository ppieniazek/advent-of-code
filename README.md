# Advent of Code

Minimalist multi-year [Advent of Code](https://adventofcode.com/) repository in Python, using `uv`, `ruff`, `ty`, and `pytest` with out-of-the-box defaults.

Each year (`2026/`, `2027/`, ...) is an independent `uv` package with its own `.python-version`, `pyproject.toml`, `uv.lock`, `.venv/`, `inputs/`, `src/`, and `tests/`.

## Daily Workflow

```bash
cd 2026
```

1. Save your puzzle input to `inputs/day01.txt` (gitignored).
2. Implement `part1` and `part2` in `src/aoc2026/day01.py` and tests in `tests/test_day01.py`.
3. Run solutions, tests, and checks:

```bash
uv run aoc 1              # Run Day 1 (both parts, or -p 1 / -p 2)
uv run pytest             # Run tests
uv run ruff check         # Lint
uv run ruff format        # Format
uv run ty check           # Type check
```

Or activate `.venv` once (`source .venv/bin/activate`) and run `aoc 1`, `pytest`, `ruff`, and `ty` directly.

## Starting a New Year

```bash
uv init --package --name aoc2027 --no-readme --vcs none --no-workspace 2027
uv add --directory 2027 --dev pytest ruff ty
```
