"""Advent of Code 2026 - day 05."""

from aoc.types import Answer

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    buttons = data.split()

    def apply_button(value: int, button: str) -> int:
        if button == "[oct]":
            return int(format(value, "o"))

        if button == "[bksp]":
            return value // 10

        if button.startswith("[*"):
            return value * int(button[2:-1])

        if button.startswith("[/"):
            return value // int(button[2:-1])

        if "->" in button:
            old_digit, new_digit = button[1:-1].split("->")
            return int(str(value).replace(old_digit, new_digit))

        digit = button[1:-1]
        if value == 0:
            return int(digit)
        return int(f"{value}{digit}")

    reachable = {0}
    frontier = {0}

    for _ in range(3):
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                next_frontier.add(apply_button(value, button))

        reachable.update(next_frontier)
        frontier = next_frontier

    total = sum(reachable)

    return total


def part2(data: str) -> Answer:
    buttons = data.split()

    def apply_button(value: int, button: str) -> int:
            if button == "[oct]":
                return int(format(value, "o"))
    
            if button == "[bksp]":
                return value // 10
    
            if button.startswith("[*"):
                return value * int(button[2:-1])
    
            if button.startswith("[/"):
                return value // int(button[2:-1])
    
            if "->" in button:
                old_digit, new_digit = button[1:-1].split("->")
                return int(str(value).replace(old_digit, new_digit))
    
            digit = button[1:-1]
            if value == 0:
                return int(digit)
            return int(f"{value}{digit}")
    
    reachable = {0}
    frontier = [0]

    while frontier:
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                next_value = apply_button(value, button)

                if next_value <= 9999 and next_value not in reachable:
                    next_frontier.add(next_value)

        reachable.update(next_frontier)
        frontier = list(next_frontier)

    return sum(reachable)
