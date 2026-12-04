"""Advent of Code 2026 - day 01."""

from math import prod

from aoc.types import Answer

from aoc.utils import process_input

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    processed_data = process_input("day02.txt")

    red = "r"
    orange = "o"
    yellow = "y"
    green = "g"
    blue = "b"
    violet = "v"

    pattern_position = {
        red: 0,
        orange: 1,
        yellow: 2,
        green: 3,
        blue: 4,
        violet: 5,
    }

    instruction = processed_data[0]
    steps = 0
    prev_pos = 0

    values_list = list(pattern_position.values())

    for char in instruction:
        next_pos = pattern_position[char]
        found = False
        for value in values_list[prev_pos + 1:]:
            steps += 1
            if next_pos == value:
                found = True
                break
        if not found:
            for value in values_list:
                steps += 1
                if next_pos == value:
                    break
        prev_pos = next_pos

    return steps