"""Advent of Code 2026 - Day 03."""

import itertools


def is_square(
    top_left: tuple[int, int], trees: set[tuple[int, int]], side_length: int
) -> bool:
    top_right = (top_left[0], top_left[1] + side_length)
    bottom_left = (top_left[0] + side_length, top_left[1])
    bottom_right = (top_left[0] + side_length, top_left[1] + side_length)
    return top_right in trees and bottom_left in trees and bottom_right in trees


def part1(raw: str) -> int:
    """Solve Day 03 Part 1."""
    rows = raw.splitlines()
    width, height = len(rows[0]), len(rows)
    trees = {
        (row, col)
        for row, line in enumerate(rows)
        for col, char in enumerate(line)
        if char == "#"
    }

    squares = 0
    for r, c in trees:
        for side_length in range(1, min(height - r, width - c)):
            if is_square((r, c), trees, side_length):
                squares += 1
    return squares


def square_in_trees(
    a: tuple[int, int],
    b: tuple[int, int],
    trees: set[tuple[int, int]],
    width: int,
    height: int,
    negative: bool = False,
) -> frozenset[tuple[int, int]] | None:
    ar, ac, br, bc = a[0], a[1], b[0], b[1]
    dc, dr = bc - ac, br - ar
    if negative:
        dc, dr = -dc, -dr
    c, d = (ar - dc, ac + dr), (br - dc, bc + dr)
    if c not in trees or d not in trees:
        return None
    return frozenset((a, b, c, d))


def part2(raw: str) -> int:
    """Solve Day 03 Part 2."""
    rows = raw.splitlines()
    width, height = len(rows[0]), len(rows)
    trees = {
        (row, col)
        for row, line in enumerate(rows)
        for col, char in enumerate(line)
        if char == "#"
    }
    found_squares = set()

    for a, b in itertools.combinations(trees, 2):
        positive_square, negative_square = (
            square_in_trees(a, b, trees, width, height),
            square_in_trees(a, b, trees, width, height, True),
        )
        if positive_square:
            found_squares.add(positive_square)
        if negative_square:
            found_squares.add(negative_square)

    return len(found_squares)
