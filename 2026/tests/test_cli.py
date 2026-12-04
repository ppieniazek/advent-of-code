"""Tests for the Advent of Code 2026 CLI and scaffolding."""

from pathlib import Path
from types import SimpleNamespace

import pytest

from aoc2026 import main, read_input, reset_day, scaffold_day


def test_scaffold_day_creates_files(tmp_path: Path) -> None:
    results = scaffold_day(2, root=tmp_path)

    assert len(results) == 3
    assert all(created for _, created in results)

    solution = tmp_path / "src" / "aoc2026" / "day02.py"
    test_file = tmp_path / "tests" / "test_day02.py"
    input_file = tmp_path / "inputs" / "day02.txt"

    assert solution.is_file()
    assert "def part1(raw: str) -> int:" in solution.read_text(encoding="utf-8")
    assert "def part2(raw: str) -> int:" in solution.read_text(encoding="utf-8")

    assert test_file.is_file()
    assert "from aoc2026 import day02" in test_file.read_text(encoding="utf-8")

    assert input_file.is_file()
    assert input_file.read_text(encoding="utf-8") == ""


def test_scaffold_day_skips_existing(tmp_path: Path) -> None:
    solution = tmp_path / "src" / "aoc2026" / "day02.py"
    solution.parent.mkdir(parents=True)
    solution.write_text("# custom solution\n", encoding="utf-8")

    results = scaffold_day(2, root=tmp_path)

    assert results[0] == (solution, False)
    assert results[1][1] is True
    assert results[2][1] is True
    assert solution.read_text(encoding="utf-8") == "# custom solution\n"


def test_scaffold_day_invalid_day(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Day must be >= 1"):
        scaffold_day(0, root=tmp_path)


def test_main_new_subcommand(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("aoc2026.PROJECT_ROOT", tmp_path)

    main(["new", "3"])
    first_out = capsys.readouterr().out
    assert "Created: src/aoc2026/day03.py" in first_out
    assert "Created: tests/test_day03.py" in first_out
    assert "Created: inputs/day03.txt" in first_out

    main(["new", "3"])
    second_out = capsys.readouterr().out
    assert "Skipped (exists): src/aoc2026/day03.py" in second_out
    assert "Skipped (exists): tests/test_day03.py" in second_out
    assert "Skipped (exists): inputs/day03.txt" in second_out


def test_main_run_day_still_works(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    sample = tmp_path / "sample.txt"
    sample.write_text("one\ntwo\n", encoding="utf-8")

    def fake_import(name: str) -> SimpleNamespace:
        assert name == "aoc2026.day01"
        return SimpleNamespace(
            part1=lambda raw: len(raw.splitlines()),
            part2=lambda raw: len(raw),
        )

    monkeypatch.setattr("aoc2026.importlib.import_module", fake_import)

    main(["1", "-i", str(sample)])
    out = capsys.readouterr().out

    assert "--- AoC 2026 Day 01 ---" in out
    assert "Part 1: 2" in out
    assert "Part 2: 7" in out


def test_read_input_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("aoc2026.INPUTS_DIR", tmp_path)
    with pytest.raises(FileNotFoundError, match=r"inputs/day01\.txt"):
        read_input(1)


def test_reset_day_overwrites_boilerplate_keeps_input(tmp_path: Path) -> None:
    solution = tmp_path / "src" / "aoc2026" / "day02.py"
    test_file = tmp_path / "tests" / "test_day02.py"
    input_file = tmp_path / "inputs" / "day02.txt"

    solution.parent.mkdir(parents=True)
    test_file.parent.mkdir(parents=True)
    input_file.parent.mkdir(parents=True)

    solution.write_text("# old solution\n", encoding="utf-8")
    test_file.write_text("# old test\n", encoding="utf-8")
    input_file.write_text("puzzle-input\n", encoding="utf-8")

    results = reset_day(2, root=tmp_path)

    assert results == [
        (solution, "Reset"),
        (test_file, "Reset"),
        (input_file, "Kept"),
    ]
    assert "return 0" in solution.read_text(encoding="utf-8")
    assert "from aoc2026 import day02" in test_file.read_text(encoding="utf-8")
    assert input_file.read_text(encoding="utf-8") == "puzzle-input\n"


def test_reset_day_with_include_input(tmp_path: Path) -> None:
    scaffold_day(2, root=tmp_path)
    input_file = tmp_path / "inputs" / "day02.txt"
    input_file.write_text("puzzle-input\n", encoding="utf-8")

    results = reset_day(2, root=tmp_path, include_input=True)

    assert [status for _, status in results] == ["Reset", "Reset", "Reset"]
    assert input_file.read_text(encoding="utf-8") == ""


def test_main_reset_subcommand(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("aoc2026.PROJECT_ROOT", tmp_path)

    main(["new", "3"])
    capsys.readouterr()

    (tmp_path / "src" / "aoc2026" / "day03.py").write_text(
        "# dirty\n", encoding="utf-8"
    )
    (tmp_path / "inputs" / "day03.txt").write_text("123\n", encoding="utf-8")

    main(["reset", "3"])
    out = capsys.readouterr().out
    assert "Reset: src/aoc2026/day03.py" in out
    assert "Reset: tests/test_day03.py" in out
    assert "Kept: inputs/day03.txt" in out
    assert (tmp_path / "inputs" / "day03.txt").read_text(encoding="utf-8") == "123\n"

    main(["reset", "3", "--input"])
    out_with_input = capsys.readouterr().out
    assert "Reset: inputs/day03.txt" in out_with_input
    assert (tmp_path / "inputs" / "day03.txt").read_text(encoding="utf-8") == ""
