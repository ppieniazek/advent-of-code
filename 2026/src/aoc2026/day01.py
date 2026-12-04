"""Advent of Code 2026 - Day 01."""

import math
from collections import Counter


def part1(raw: str) -> int:
    """Solve Day 01 Part 1."""
    counts = Counter(int(line) for line in raw.splitlines() if line.strip())
    return math.prod(num for num, _ in counts.most_common(3))


def part2(raw: str) -> int:
    """Solve Day 01 Part 2."""
    counts = Counter(int(line) for line in raw.splitlines() if line.strip())
    return math.prod(num for num, _ in counts.most_common()[-3:])
