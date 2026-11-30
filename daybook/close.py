from datetime import datetime
from zoneinfo import ZoneInfo


def sheet_day(ended_at: datetime, studio_zone: str) -> str:
    """Calendar day printed on the studio sheet for a class that has ended."""
    zone = ZoneInfo(studio_zone)
    if ended_at.tzinfo is None:
        ended_at = ended_at.replace(tzinfo=zone)
    # The sheet follows the studio's calendar, not the UTC close host's.
    return ended_at.astimezone(zone).date().isoformat()
