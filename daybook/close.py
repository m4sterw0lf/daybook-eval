from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def sheet_day(ended_at: datetime, studio_zone: str) -> str:
    """Calendar day printed on the studio sheet for a class that has ended."""
    if ended_at.tzinfo is None:
        ended_at = ended_at.replace(tzinfo=ZoneInfo(studio_zone))
    return ended_at.astimezone(timezone.utc).date().isoformat()
