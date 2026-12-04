# Advent of Code

Minimalist multi-year [Advent of Code](https://adventofcode.com/) repository in Python, using `uv`, `ruff`, `ty`, and `pytest` with out-of-the-box defaults.

Each year (`2026/`, `2027/`, ...) is an independent `uv` package with its own `.python-version`, `pyproject.toml`, `uv.lock`, `.venv/`, `inputs/`, `src/`, `tests/`, and `README.md`.

## Years

- [2026](2026/README.md) — Python 3.15+

## Daily Workflow

Work inside a year's directory (see [2026/README.md](2026/README.md) for full details):

```bash
cd 2026
```

1. **Scaffold a new day** (creates `src/aoc2026/dayXX.py`, `tests/test_dayXX.py`, and `inputs/dayXX.txt`; never overwrites existing files):

   ```bash
   uv run aoc new 2
   ```

2. **Add your puzzle input** to `inputs/dayXX.txt` (gitignored) and **add example tests** in `tests/test_dayXX.py`.
3. **Implement and test:**

   ```bash
   uv run pytest                    # Run all tests
   uv run pytest tests/test_day02.py
   ```

4. **Run on your real input:**

   ```bash
   uv run aoc 2                     # Run both parts
   uv run aoc 2 -p 1                # Run only Part 1 (or -p 2)
   uv run aoc 2 -i path/to/file.txt # Run against a custom input file
   ```

5. **Reset a day's boilerplate** (if you want to start fresh):

   ```bash
   uv run aoc reset 2               # Reset code & tests (keeps inputs/day02.txt)
   uv run aoc reset 2 --input       # Also clear inputs/day02.txt
   ```

Formatting, linting, and type-checking are handled automatically in Zed via `ruff` and `ty`, or manually with `uv run ruff check`, `uv run ruff format`, and `uv run ty check` (or directly after `source .venv/bin/activate`).

## Starting a New Year

```bash
uv init --package --name aoc2027 --vcs none --no-workspace 2027
uv add --directory 2027 --dev pytest ruff ty
```
