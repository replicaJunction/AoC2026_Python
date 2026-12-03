"""Day 1: frequency of items

My instinctive approach: use a defaultdict to track frequencies myself

Other approaches:

- Use a `collections.Counter` object to calculate frequencies for me:
    https://docs.python.org/3/library/collections.html#collections.Counter
"""

import operator
from collections import Counter, defaultdict
from collections.abc import Sequence
from functools import reduce

import structlog
from rich import print

from aoc2026._util import read_input

logger = structlog.stdlib.get_logger(__name__)


def part1_naive(inputs: Sequence[str]) -> int:
    numeric_inputs = [int(x) for x in inputs]
    freq: defaultdict[int, int] = defaultdict(lambda: 0)
    for input in numeric_inputs:
        freq[input] += 1

    logger.debug("freq", data=dict(freq))

    top_three_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]
    logger.debug("Top three values", data=top_three_items)

    top_three_values = [x[0] for x in top_three_items]
    return reduce(operator.mul, top_three_values, 1)


def part1_counter(inputs: Sequence[str]) -> int:
    """After writing the naive version myself, I looked up the Python
    docs for the Counter class and found this approach."""
    numeric_inputs = [int(x) for x in inputs]
    freq = Counter(numeric_inputs)
    logger.debug("freq", data=freq)

    top_three_items = freq.most_common(3)
    logger.debug("Top three values", data=top_three_items)

    top_three_values = [x[0] for x in top_three_items]
    return reduce(operator.mul, top_three_values, 1)


def part1(inputs: Sequence[str]) -> int:
    return part1_counter(inputs)


def part2(inputs: Sequence[str]) -> int:
    """Similar to part 1, but now multiply the three least common items."""
    numeric_inputs = [int(x) for x in inputs]
    freq = Counter(numeric_inputs)
    logger.debug("freq", data=freq)

    # Counter doesn't have a `.least_common()` but this recipe is
    # mentioned in the Python docs. It counts the whole dict, then
    # indexes backwards for the last three elements.
    bottom_three_items = freq.most_common()[:-4:-1]
    logger.debug("Bottom three values", data=bottom_three_items)

    top_three_values = [x[0] for x in bottom_three_items]
    return reduce(operator.mul, top_three_values, 1)


def main():
    puzzle_input = read_input("day01.txt")
    result = part1(puzzle_input)
    print("Part 1 result:", result)

    part2_result = part2(puzzle_input)
    print("Part 2 result:", part2_result)


if __name__ == "__main__":
    main()
