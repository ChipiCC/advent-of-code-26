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


def part2(data: str) -> Answer:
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
    remaining_list = [pattern_position[char] for char in instruction]

    def _best_position(current_position, remaining_list):
        best_position = None
        best_distance = -1

        for candidate in remaining_list:
            steps = 0
            found = False
            for value in values_list[current_position + 1:]:
                steps += 1
                if candidate == value:
                    found = True
                    break
            if not found:
                for value in values_list:
                    steps += 1
                    if candidate == value:
                        break
            if steps > best_distance:
                best_distance = steps
                best_position = candidate

        return best_position

    while remaining_list:
        next_pos = _best_position(prev_pos, remaining_list)
        if next_pos is None:
            break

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

        remaining_list.remove(next_pos)
        prev_pos = next_pos

    return steps