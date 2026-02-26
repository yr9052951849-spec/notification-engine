from datetime import datetime, timedelta, timezone
from storage import user_history

HOURLY_LIMIT = 3


def exceeds_hourly_limit(user_id: str) -> bool:
    now = datetime.now(timezone.utc)  # timezone-aware

    one_hour_ago = now - timedelta(hours=1)

    recent_events = [
        t for t in user_history.get(user_id, [])
        if t > one_hour_ago
    ]

    return len(recent_events) >= HOURLY_LIMIT