from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from aoc.config import DAYS_DIR, INPUTS_DIR, current_year
from aoc.runner import input_path

MODULE_TEMPLATE = '''"""Advent of Code {year} - day {day:02d}."""

from aoc.types import Answer

EXAMPLE_ANSWER_1: Answer | None = None
EXAMPLE_ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    raise NotImplementedError


def part2(data: str) -> Answer:
    raise NotImplementedError
'''


@dataclass(frozen=True)
class ScaffoldResult:
    module_path: Path
    example_path: Path
    module_created: bool
    example_created: bool


def create_day(day: int, *, year: int | None = None, force: bool = False) -> ScaffoldResult:
    DAYS_DIR.mkdir(parents=True, exist_ok=True)
    INPUTS_DIR.mkdir(parents=True, exist_ok=True)

    module_path = DAYS_DIR / f"day{day:02d}.py"
    module_created = False
    if force or not module_path.exists():
        module_path.write_text(
            MODULE_TEMPLATE.format(year=year or current_year(), day=day)
        )
        module_created = True

    example_path = input_path(day, 1)
    example_created = False
    if not example_path.exists():
        example_path.touch()
        example_created = True

    return ScaffoldResult(
        module_path=module_path,
        example_path=example_path,
        module_created=module_created,
        example_created=example_created,
    )
