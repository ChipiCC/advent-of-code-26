"""Advent of Code 2026 - day 04."""

from aoc.types import Answer
from aoc.utils import process_input

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    processed_data = process_input("day04.txt")
    # Needed AI AhHHHHHhhhhHHHHH :(
    def minimum_instructions(bar_code):
        for length in range(1, len(bar_code) + 1):
            colors_by_position = {}

            for position, color in enumerate(bar_code):
                if color == "?":
                    continue

                instruction_position = position % length
                previous_color = colors_by_position.get(instruction_position)
                if previous_color is not None and previous_color != color:
                    break
                colors_by_position[instruction_position] = color
            else:
                return length

    amount = 0

    for bar_code in processed_data:
        amount += minimum_instructions(bar_code)

    return amount


def part2(data: str) -> Answer:
    processed_data = process_input("day04.txt")
    one_line = "".join(processed_data)
    def minimum_instructions(bar_code):
        for length in range(1, len(bar_code) + 1):
            colors_by_position = {}

            for position, color in enumerate(bar_code):
                if color == "?":
                    continue

                instruction_position = position % length
                previous_color = colors_by_position.get(instruction_position)
                if previous_color is not None and previous_color != color:
                    break
                colors_by_position[instruction_position] = color
            else:
                return length

    amount = minimum_instructions(one_line)

    return amount