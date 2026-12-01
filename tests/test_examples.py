from __future__ import annotations

import importlib

import pytest

from aoc.runner import available_days, input_path, read_input

EXAMPLE_ANSWERS = {
    "EXAMPLE_ANSWER_1": 1,
    "EXAMPLE_ANSWER_2": 2,
}


@pytest.mark.parametrize("day", available_days())
def test_example(day: int) -> None:
    module = importlib.import_module(f"days.day{day:02d}")
    expected = {
        part: getattr(module, attribute, None)
        for attribute, part in EXAMPLE_ANSWERS.items()
    }
    checks = {part: answer for part, answer in expected.items() if answer is not None}
    if not checks:
        pytest.skip("no EXAMPLE_ANSWER_* set for this day")

    path = input_path(day, 1)
    if not path.exists():
        pytest.skip(f"{path.name} not found")

    data = read_input(day, 1)
    for part, answer in checks.items():
        func = getattr(module, f"part{part}")
        assert func(data) == answer, f"day {day:02d} part {part}"
