from __future__ import annotations

import importlib
import time
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

from aoc.config import DAYS_DIR, INPUTS_DIR, MAX_DAY, MIN_DAY, ROOT
from aoc.types import Answer


@dataclass(frozen=True)
class PartResult:
    part: int
    answer: Answer | None
    elapsed: float
    error: BaseException | None = None
    skipped: bool = False


def available_days() -> list[int]:
    return sorted(
        int(path.stem[3:])
        for path in DAYS_DIR.glob("day[0-9][0-9].py")
        if path.stem[3:].isdigit()
    )


def validate_day(day: int) -> int:
    if not MIN_DAY <= day <= MAX_DAY:
        raise ValueError(f"day must be between {MIN_DAY} and {MAX_DAY}, got {day}")
    return day


def day_module_name(day: int) -> str:
    return f"days.day{day:02d}"


def load_day(day: int) -> ModuleType:
    module_name = day_module_name(day)
    try:
        return importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        if exc.name == module_name:
            raise FileNotFoundError(
                f"{module_name} does not exist; create it with `python -m aoc new {day}`"
            ) from exc
        raise


def input_path(day: int, example: int | None = None) -> Path:
    if example is None:
        suffix = ""
    elif example == 1:
        suffix = "_example"
    else:
        suffix = f"_example_{example}"
    return INPUTS_DIR / f"day{day:02d}{suffix}.txt"


def read_input(day: int, example: int | None = None) -> str:
    path = input_path(day, example)
    if not path.exists():
        if example is None:
            hint = f"download it with `python -m aoc fetch {day}`"
        else:
            hint = "copy the sample from the puzzle page"
        relative = path.relative_to(ROOT)
        raise FileNotFoundError(f"{relative} not found; {hint}")
    return path.read_text().rstrip("\n")


def run_part(func: object, part: int, data: str) -> PartResult:
    if not callable(func):
        return PartResult(part=part, answer=None, elapsed=0.0, skipped=True)

    started = time.perf_counter()
    try:
        answer = func(data)
    except NotImplementedError:
        return PartResult(
            part=part, answer=None, elapsed=time.perf_counter() - started, skipped=True
        )
    except Exception as exc:  # reported by the CLI
        return PartResult(
            part=part, answer=None, elapsed=time.perf_counter() - started, error=exc
        )
    return PartResult(
        part=part, answer=answer, elapsed=time.perf_counter() - started
    )


def run_day(
    day: int, *, example: int | None = None, parts: tuple[int, ...] = (1, 2)
) -> list[PartResult]:
    module = load_day(day)
    data = read_input(day, example)
    results = []
    for part in parts:
        func = getattr(module, f"part{part}", None)
        results.append(run_part(func, part, data))
    return results
