"""Tests for Advent of Code 2026 - Day 02."""

from aoc2026 import day02

EXAMPLE_PART1 = """\
obbvb
"""


def test_part1() -> None:
    assert day02.part1(EXAMPLE_PART1.rstrip("\n")) == 16


EXAMPLE_PART2 = """\
rybryb
"""


def test_part2() -> None:
    assert day02.part2(EXAMPLE_PART2.rstrip("\n")) == 32
