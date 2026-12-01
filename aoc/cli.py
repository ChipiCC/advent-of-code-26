from __future__ import annotations

import argparse
import sys
import traceback
from collections.abc import Sequence

from aoc.config import INPUTS_DIR, ROOT, current_year
from aoc.fetch import FetchError, fetch_input, load_session
from aoc.runner import (
    PartResult,
    available_days,
    input_path,
    run_day,
    validate_day,
)
from aoc.scaffold import create_day


def parse_day(token: str) -> int:
    try:
        return validate_day(int(token))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def positive_int(token: str) -> int:
    try:
        value = int(token)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"expected a number, got {token!r}") from exc
    if value < 1:
        raise argparse.ArgumentTypeError("example number must be at least 1")
    return value


def expand_day_tokens(tokens: Sequence[str]) -> list[int]:
    days: list[int] = []
    for token in tokens:
        start, separator, end = token.partition("-")
        if separator:
            try:
                first, last = int(start), int(end)
            except ValueError as exc:
                raise argparse.ArgumentTypeError(f"invalid day range: {token}") from exc
            if first > last:
                raise argparse.ArgumentTypeError(f"invalid day range: {token}")
            days.extend(parse_day(str(day)) for day in range(first, last + 1))
        else:
            days.append(parse_day(token))
    return days


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m aoc",
        description="Run and scaffold Advent of Code solutions.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser(
        "run", help="run one or more days (default command)"
    )
    run_parser.add_argument(
        "days",
        nargs="*",
        metavar="DAY",
        help="day numbers, ranges like 1-5, or nothing to run every existing day",
    )
    run_parser.add_argument(
        "-e",
        "--example",
        nargs="?",
        const=1,
        type=positive_int,
        metavar="N",
        help="use inputs/dayNN_example[_N].txt instead of the real input",
    )
    run_parser.add_argument(
        "-p", "--part", type=int, choices=(1, 2), help="run only one part"
    )

    new_parser = subparsers.add_parser("new", help="scaffold a new day")
    new_parser.add_argument("days", nargs="+", metavar="DAY", help="day numbers or ranges")
    new_parser.add_argument(
        "--force", action="store_true", help="overwrite an existing day module"
    )

    fetch_parser = subparsers.add_parser(
        "fetch", help="download puzzle inputs (requires AOC_SESSION)"
    )
    fetch_parser.add_argument(
        "days", nargs="*", metavar="DAY", help="day numbers or ranges, default: all"
    )
    fetch_parser.add_argument(
        "--force", action="store_true", help="overwrite inputs that already exist"
    )
    return parser


def print_results(day: int, results: Sequence[PartResult], label: str) -> bool:
    printable_label = f" ({label})" if label else ""
    print(f"Day {day:02d}{printable_label}")
    ok = True
    for result in results:
        if result.error is not None:
            print(f"  part {result.part}: error")
            traceback.print_exception(result.error)
            ok = False
        elif result.skipped:
            print(f"  part {result.part}: not implemented")
        else:
            print(
                f"  part {result.part}: {result.answer}"
                f"  [{result.elapsed * 1000:.2f} ms]"
            )
    return ok


def command_run(args: argparse.Namespace) -> int:
    days = expand_day_tokens(args.days) if args.days else available_days()
    if not days:
        print("No days found. Create one with `python -m aoc new 1`.")
        return 1

    parts = (args.part,) if args.part else (1, 2)
    label = "" if args.example is None else f"example {args.example}"
    failures = 0
    for index, day in enumerate(days):
        if index:
            print()
        try:
            results = run_day(day, example=args.example, parts=parts)
        except (FileNotFoundError, ModuleNotFoundError) as exc:
            print(f"Day {day:02d}: {exc}")
            failures += 1
            continue
        except Exception:
            print(f"Day {day:02d}: failed to start")
            traceback.print_exc()
            failures += 1
            continue
        if not print_results(day, results, label):
            failures += 1
    return 1 if failures else 0


def command_new(args: argparse.Namespace) -> int:
    for day in expand_day_tokens(args.days):
        result = create_day(day, force=args.force)
        module_status = "created" if result.module_created else "kept"
        example_status = "created" if result.example_created else "kept"
        print(f"Day {day:02d}: {result.module_path.relative_to(ROOT)} ({module_status})")
        print(f"        {result.example_path.relative_to(ROOT)} ({example_status})")
        if result.module_created:
            print(f"        next: python -m aoc fetch {day}")
    return 0


def command_fetch(args: argparse.Namespace) -> int:
    days = expand_day_tokens(args.days) if args.days else list(range(1, 26))
    if not load_session():
        print(
            "AOC_SESSION is not set. Copy .env.example to .env and paste your "
            "adventofcode.com session cookie.",
            file=sys.stderr,
        )
        return 1
    INPUTS_DIR.mkdir(parents=True, exist_ok=True)
    failures = 0
    for day in days:
        path = input_path(day)
        if path.exists() and not args.force:
            print(f"Day {day:02d}: {path.relative_to(ROOT)} already exists (use --force)")
            continue
        try:
            body = fetch_input(day, year=current_year())
        except FetchError as exc:
            print(f"Day {day:02d}: {exc}", file=sys.stderr)
            failures += 1
            continue
        path.write_bytes(body)
        print(f"Day {day:02d}: saved {path.relative_to(ROOT)} ({len(body)} bytes)")
    return 1 if failures else 0


def main(argv: Sequence[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    if not arguments or arguments[0] not in {"run", "new", "fetch", "-h", "--help"}:
        arguments.insert(0, "run")

    parser = build_parser()
    args = parser.parse_args(arguments)
    handlers = {
        "run": command_run,
        "new": command_new,
        "fetch": command_fetch,
    }
    try:
        return handlers[args.command](args)
    except argparse.ArgumentTypeError as exc:
        parser.error(str(exc))  # exits with status 2
