"""Tests for Advent of Code 2026 - Day 01."""

from aoc2026 import day01

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part1() -> None:
    assert day01.part1(EXAMPLE.rstrip("\n")) == 186276


def test_part2() -> None:
    assert day01.part2(EXAMPLE.rstrip("\n")) == 193050
