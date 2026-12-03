"""Day 2: robot travel"""

from collections.abc import Sequence

import structlog
from rich import print

from aoc2026._util import read_input

logger = structlog.stdlib.get_logger(__name__)


def part1(inputs: Sequence[str]) -> int:
    FIELD = "roygbv"

    position = 0
    distance = 0

    for command in inputs:
        try:
            next_position = FIELD.index(command)
        except ValueError:
            logger.exception("Could not find command '%s' in the field", command)
            return None

        if next_position <= position:
            next_position += len(FIELD)
        current_distance = next_position - position
        distance += current_distance
        logger.debug(
            "step",
            command=command,
            prev_position=position,
            next_position=next_position,
            current_distance=current_distance,
            total_distance=distance,
        )
        position = next_position % len(FIELD)

    return distance


def _distance_for_command(field: str, position: int, command: str) -> tuple[int, int]:
    """Returns (position, distance)"""
    next_position = field.index(command)
    if next_position <= position:
        next_position += len(field)
    distance = next_position - position
    return (next_position, distance)


def part2(inputs: Sequence[str]) -> tuple[str, int]:
    FIELD = "roygbv"
    instructions = list(inputs)
    optimal_program = ""
    position = 0
    distance = 0

    while len(instructions) > 0:
        current_choices = set(instructions)
        choices_and_distances = [
            (choice, _distance_for_command(FIELD, position, choice))
            for choice in current_choices
        ]
        best_choice = max(choices_and_distances, key=lambda x: x[1][1])
        command = best_choice[0]
        next_position, current_distance = best_choice[1]
        distance += current_distance
        logger.debug(
            "choice_selection",
            selected_command=command,
            prev_position=position,
            next_position=next_position,
            current_distance=current_distance,
            total_distance=distance,
        )
        position = next_position % len(FIELD)
        optimal_program += command
        instructions.remove(command)

    return (optimal_program, distance)


def main():
    puzzle_input = read_input("day02.txt")[0]

    result = part1(puzzle_input)
    print("Part 1 result:", result)

    part2_result = part2(puzzle_input)
    print("Part 2 result:", part2_result)


if __name__ == "__main__":
    main()
