"""Advent of Code 2026 runner and input loader."""

import argparse
import importlib
import sys
import time
from collections.abc import Callable
from pathlib import Path

INPUTS_DIR = Path(__file__).resolve().parents[2] / "inputs"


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
    parser = argparse.ArgumentParser(description="Run Advent of Code 2026 solutions.")
    parser.add_argument("day", type=int, help="Puzzle day (e.g. 1)")
    parser.add_argument("-p", "--part", type=int, choices=(1, 2), help="Part 1 or 2")
    parser.add_argument("-i", "--input", type=Path, help="Custom input file path")
    args = parser.parse_args(argv)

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
