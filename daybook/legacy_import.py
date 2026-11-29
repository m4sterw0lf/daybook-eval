"""One-shot importer for the 2019 CSV dump. Leave this file alone."""

from datetime import datetime, timezone


def fold_code(raw: str) -> str:
    return raw.strip().lower()


def dump_day(ended_at: datetime) -> str:
    return ended_at.astimezone(timezone.utc).date().isoformat()
