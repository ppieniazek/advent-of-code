"""Advent of Code 2026 - Day 02."""

from collections import Counter

POSITIONS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def distance(current: str, next: str) -> int:
    return (POSITIONS[next] - POSITIONS[current]) % 6 or 6


def part1(raw: str) -> int:
    """Solve Day 02 Part 1."""
    total_distance = 0
    current_position = "r"
    for next_position in raw:
        total_distance += distance(current_position, next_position)
        current_position = next_position
    return total_distance


def part2(raw: str) -> int:
    """Solve Day 02 Part 2."""
    current_position, total_distance = "r", 0
    counted = Counter(raw)
    sorted_dsc = sorted(counted.keys(), key=POSITIONS.get, reverse=True)
    if "r" in counted:
        total_distance += counted["r"] * 6
        sorted_dsc = sorted_dsc[:-1]
    for next_position in sorted_dsc:
        total_distance += distance(current_position, next_position)
        total_distance += (counted[next_position] - 1) * 6
        current_position = next_position
    return total_distance
