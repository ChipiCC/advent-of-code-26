from __future__ import annotations

import os
import urllib.error
import urllib.request

from aoc.config import ENV_FILE, current_year

USER_AGENT = "advent-of-code-python-runner/0.1"


class FetchError(RuntimeError):
    pass


def load_session() -> str | None:
    session = os.environ.get("AOC_SESSION")
    if session and session.strip():
        return session.strip()

    if not ENV_FILE.exists():
        return None

    for raw_line in ENV_FILE.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        if key.strip() == "AOC_SESSION":
            value = value.strip().strip("'\"")
            return value or None
    return None


def fetch_input(day: int, *, year: int | None = None) -> bytes:
    session = load_session()
    if not session:
        raise FetchError(
            "AOC_SESSION is not set. Add it to .env (see .env.example) "
            "or export it in your shell."
        )

    year = year or current_year()
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    request = urllib.request.Request(
        url,
        headers={
            "Cookie": f"session={session}",
            "User-Agent": USER_AGENT,
        },
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read()
            content_type = response.headers.get("Content-Type", "")
    except urllib.error.HTTPError as exc:
        if exc.code == 400:
            raise FetchError(
                f"AoC rejected the request for day {day} (HTTP 400). "
                "Check that the session cookie is valid and the puzzle is unlocked."
            ) from exc
        if exc.code == 404:
            raise FetchError(f"Day {day} of {year} does not exist.") from exc
        raise FetchError(f"AoC returned HTTP {exc.code} for day {day}.") from exc
    except urllib.error.URLError as exc:
        raise FetchError(f"Could not reach adventofcode.com: {exc.reason}") from exc

    if "text/html" in content_type or body.lstrip().lower().startswith(b"<!doctype html"):
        raise FetchError(
            "AoC returned the login page instead of the input. "
            "The session cookie is missing, expired or invalid."
        )
    return body
