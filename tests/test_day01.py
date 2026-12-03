import aoc2026
import aoc2026.day01

SAMPLE_INPUT = """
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
""".strip().splitlines()


def test_part1_sample_input() -> None:
    result = aoc2026.day01.part1(SAMPLE_INPUT)
    assert result == 186276


def test_part2_sample_input() -> None:
    result = aoc2026.day01.part2(SAMPLE_INPUT)
    assert result == 193050
