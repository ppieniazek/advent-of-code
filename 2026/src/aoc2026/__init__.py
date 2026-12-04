"""Advent of Code 2026 runner and input loader."""

import argparse
import importlib
import sys
import time
from collections.abc import Callable
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUTS_DIR = PROJECT_ROOT / "inputs"

_SOLUTION_TEMPLATE = '''"""Advent of Code 2026 - Day {day:02d}."""


def part1(raw: str) -> int:
    """Solve Day {day:02d} Part 1."""
    return 0


def part2(raw: str) -> int:
    """Solve Day {day:02d} Part 2."""
    return 0
'''

_TEST_TEMPLATE = '''"""Tests for Advent of Code 2026 - Day {day:02d}."""

from aoc2026 import day{day:02d}

EXAMPLE = """\\
"""


def test_part1() -> None:
    assert day{day:02d}.part1(EXAMPLE.rstrip("\\n")) == 0


def test_part2() -> None:
    assert day{day:02d}.part2(EXAMPLE.rstrip("\\n")) == 0
'''


def scaffold_day(day: int, *, root: Path | None = None) -> list[tuple[Path, bool]]:
    """Create starter solution, test, and input files for the given day."""
    if day < 1:
        raise ValueError(f"Day must be >= 1, got {day}")

    base = PROJECT_ROOT if root is None else root
    targets = [
        (
            base / "src" / "aoc2026" / f"day{day:02d}.py",
            _SOLUTION_TEMPLATE.format(day=day),
        ),
        (base / "tests" / f"test_day{day:02d}.py", _TEST_TEMPLATE.format(day=day)),
        (base / "inputs" / f"day{day:02d}.txt", ""),
    ]

    results: list[tuple[Path, bool]] = []
    for path, content in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            results.append((path, False))
        else:
            path.write_text(content, encoding="utf-8")
            results.append((path, True))
    return results


def reset_day(
    day: int,
    *,
    root: Path | None = None,
    include_input: bool = False,
) -> list[tuple[Path, str]]:
    """Reset boilerplate files for the given day, preserving input by default."""
    if day < 1:
        raise ValueError(f"Day must be >= 1, got {day}")

    base = PROJECT_ROOT if root is None else root
    code_targets = [
        (
            base / "src" / "aoc2026" / f"day{day:02d}.py",
            _SOLUTION_TEMPLATE.format(day=day),
        ),
        (base / "tests" / f"test_day{day:02d}.py", _TEST_TEMPLATE.format(day=day)),
    ]

    results: list[tuple[Path, str]] = []
    for path, content in code_targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        existed = path.exists()
        path.write_text(content, encoding="utf-8")
        results.append((path, "Reset" if existed else "Created"))

    input_path = base / "inputs" / f"day{day:02d}.txt"
    input_path.parent.mkdir(parents=True, exist_ok=True)
    if include_input:
        existed = input_path.exists()
        input_path.write_text("", encoding="utf-8")
        results.append((input_path, "Reset" if existed else "Created"))
    elif input_path.exists():
        results.append((input_path, "Kept"))
    else:
        input_path.write_text("", encoding="utf-8")
        results.append((input_path, "Created"))

    return results


def read_input(day: int) -> str:
    """Read and return the puzzle input for the given day."""
    if day < 1:
        raise ValueError(f"Day must be >= 1, got {day}")
    path = INPUTS_DIR / f"day{day:02d}.txt"
    if not path.is_file():
        raise FileNotFoundError(f"Missing inputs/day{day:02d}.txt ({path})")
    return path.read_text(encoding="utf-8").rstrip("\r\n")


def main(argv: list[str] | None = None) -> None:
    """Run one or both parts of an Advent of Code 2026 day."""
    args_list = sys.argv[1:] if argv is None else list(argv)

    if args_list and args_list[0] == "new":
        new_parser = argparse.ArgumentParser(
            prog="aoc new",
            description="Scaffold files for an Advent of Code 2026 day.",
        )
        new_parser.add_argument("day", type=int, help="Puzzle day (e.g. 2)")
        parsed = new_parser.parse_args(args_list[1:])

        try:
            results = scaffold_day(parsed.day)
        except ValueError as exc:
            sys.exit(str(exc))

        for path, created in results:
            try:
                display = path.relative_to(PROJECT_ROOT)
            except ValueError:
                display = path
            status = "Created" if created else "Skipped (exists)"
            print(f"{status}: {display}")
        return

    if args_list and args_list[0] == "reset":
        reset_parser = argparse.ArgumentParser(
            prog="aoc reset",
            description="Reset boilerplate files for an Advent of Code 2026 day.",
        )
        reset_parser.add_argument("day", type=int, help="Puzzle day (e.g. 1)")
        reset_parser.add_argument(
            "--input",
            action="store_true",
            help="Also clear inputs/dayXX.txt",
        )
        parsed = reset_parser.parse_args(args_list[1:])

        try:
            reset_results = reset_day(parsed.day, include_input=parsed.input)
        except ValueError as exc:
            sys.exit(str(exc))

        for path, status in reset_results:
            try:
                display = path.relative_to(PROJECT_ROOT)
            except ValueError:
                display = path
            print(f"{status}: {display}")
        return

    parser = argparse.ArgumentParser(
        description="Run Advent of Code 2026 solutions.",
        epilog=(
            "Use 'aoc new <day>' to scaffold a day "
            "or 'aoc reset <day>' to reset its boilerplate."
        ),
    )
    parser.add_argument("day", type=int, help="Puzzle day (e.g. 1)")
    parser.add_argument("-p", "--part", type=int, choices=(1, 2), help="Part 1 or 2")
    parser.add_argument("-i", "--input", type=Path, help="Custom input file path")
    args = parser.parse_args(args_list)

    module_name = f"aoc2026.day{args.day:02d}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        if exc.name == module_name:
            sys.exit(f"Solution module not found: {module_name}")
        raise

    try:
        raw = (
            args.input.read_text(encoding="utf-8").rstrip("\r\n")
            if args.input
            else read_input(args.day)
        )
    except (FileNotFoundError, ValueError) as exc:
        sys.exit(str(exc))

    print(f"--- AoC 2026 Day {args.day:02d} ---")
    for part in (args.part,) if args.part else (1, 2):
        solver: Callable[[str], object] = getattr(module, f"part{part}")
        t0 = time.perf_counter()
        answer = solver(raw)
        ms = (time.perf_counter() - t0) * 1000
        print(f"Part {part}: {answer} ({ms:.2f} ms)")
