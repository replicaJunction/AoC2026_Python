import pytest

import aoc2026.day02


@pytest.mark.parametrize(
    ("program", "expected"),
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_part1_sample_input(program: str, expected: int) -> None:
    result = aoc2026.day02.part1(program)
    assert result == expected


@pytest.mark.parametrize(
    ("program", "expected_program", "expected_distance"),
    (
        ("rybryb", "rrbbyy", 32),
        ("vrvbvg", "rvvvbg", 33),
        ("groovyyoyo", None, 55),
        ("roygbvroygbvroygbv", None, 103),
    ),
)
def test_part2_sample_input(
    program: str,
    expected_program: str | None,
    expected_distance: int,
) -> None:
    result = aoc2026.day02.part2(program)
    if expected_program is not None:
        assert result[0] == expected_program
    assert result[1] == expected_distance
