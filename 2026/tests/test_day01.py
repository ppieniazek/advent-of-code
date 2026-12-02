"""Tests for Advent of Code 2026 - Day 01."""

from pathlib import Path

import pytest

from aoc2026 import day01, read_input

EXAMPLE = """\
alpha
beta
gamma
"""


def test_part1() -> None:
    assert day01.part1(EXAMPLE.rstrip("\n")) == 3


def test_part2() -> None:
    assert day01.part2(EXAMPLE.rstrip("\n")) == 3


def test_read_input_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("aoc2026.INPUTS_DIR", tmp_path)
    with pytest.raises(FileNotFoundError, match=r"inputs/day01\.txt"):
        read_input(1)
