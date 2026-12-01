"""Advent of Code 2026 - day 01."""

from math import prod

from aoc.types import Answer

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    numbers = []
    numbers_map = {}
    with open("./inputs/day01.txt", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            numbers.append(int(line))

    for number in numbers:
        if number not in numbers_map:
            numbers_map[number] = 0
        numbers_map[number] += 1

    ordered_numbers = sorted(numbers_map, key=numbers_map.get, reverse=True)
    lead_numbers = ordered_numbers[:3]
    last_numbers = ordered_numbers[-3:]
    ANSWER_1 = prod(count for count in lead_numbers)
    ANSWER_2 = prod(count for count in last_numbers)
    print(f"Answer1: {ANSWER_1}")
    print(f"Answer2: {ANSWER_2}")
