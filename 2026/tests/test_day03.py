"""Tests for Advent of Code 2026 - Day 03."""

from aoc2026 import day03

EXAMPLE = """\
#..#
.##.
.##.
#..#
"""


def test_part1() -> None:
    assert day03.part1(EXAMPLE.rstrip("\n")) == 2


EXAMPLE_PART2 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""


def test_part2() -> None:
    assert day03.part2(EXAMPLE_PART2.rstrip("\n")) == 5
