from __future__ import annotations

import datetime as dt
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAYS_DIR = ROOT / "days"
INPUTS_DIR = ROOT / "inputs"
ENV_FILE = ROOT / ".env"

MIN_DAY = 1
MAX_DAY = 25


def current_year() -> int:
    """AoC year, overridable with AOC_YEAR."""
    override = os.environ.get("AOC_YEAR")
    if override:
        return int(override)
    today = dt.date.today()
    return today.year if today.month == 12 else today.year - 1
