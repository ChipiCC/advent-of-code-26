"""Advent of Code 2026 - day 08."""

from math import prod

from aoc.types import Answer

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None

"""
    Step 1:
        abcde
        ^    v
        abcdea

    Step 2:
        abcdea
        ^^   vv
        abcdeacb
"""

def part1(data: str) -> Answer:
    lines = data.splitlines()
    inputs = []
    for line in lines:
        input = line.split(":")[1].strip()
        inputs.append(input)
    seed = inputs[0]
    password_start = int(inputs[1])
    password_length = int(inputs[2])
    extended_seed = seed
    position = 0
    counter = 1
    while len(extended_seed) < (password_start + password_length):
        to_add = extended_seed[position:position+counter]
        extended_seed = extended_seed + "".join(reversed(to_add))
        position += 1
        counter += 1
    start = password_start - 1
    password = extended_seed[start:start + password_length]
    return password


def part2(data: str) -> Answer:
    """
    OK I get it, you feel excited and proud resolving part 1 but them they punch you in the face, ok...
    But its could, at least Im learning trade offs and this is a good example :)
    """
    lines = data.splitlines()
    inputs = []
    for line in lines:
        input = line.split(":")[1].strip()
        inputs.append(input)
    seed = inputs[0]
    password_start = int(inputs[1]) + 100000000000000
    password_length = int(inputs[2])
    start = password_start - 1

    def length_after(step: int) -> int:
        return len(seed) + step * (step + 1) // 2

    def char_at(position: int) -> str:
        while position >= len(seed):
            # Smallest step whose extended string reaches this position.
            low, high = 1, 1
            while length_after(high) <= position:
                high *= 2
            while low < high:
                mid = (low + high) // 2
                if length_after(mid) > position:
                    high = mid
                else:
                    low = mid + 1
            step = low
            offset = position - length_after(step - 1)
            # The appended part is the reverse of seed[step-1 : step-1+step].
            position = 2 * step - 2 - offset
        return seed[position]

    return "".join(char_at(start + i) for i in range(password_length))