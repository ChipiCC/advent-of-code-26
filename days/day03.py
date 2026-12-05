"""Advent of Code 2026 - day 03."""

from math import prod

from aoc.types import Answer
from aoc.utils import process_input

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    processed_data = process_input("day03.txt")
    print("data", processed_data)

