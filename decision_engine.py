# decision_engine.py

from datetime import datetime, timedelta, timezone
from storage import user_history, user_messages
from dedupe import is_exact_duplicate, is_near_duplicate

HOURLY_LIMIT = 3

def evaluate_notification(event):

    now = datetime.now(timezone.utc)

    # Initialize storage for user
    if event.user_id not in user_history:
        user_history[event.user_id] = []

    if event.user_id not in user_messages:
        user_messages[event.user_id] = []

    # Expiry check
    if event.expires_at and event.expires_at < now:
        return "Never", "Expired"

    # Exact duplicate check
    for msg in user_messages[event.user_id]:
        if is_exact_duplicate(event.message, msg):
            return "Never", "Exact Duplicate"

    # Near duplicate check
    for msg in user_messages[event.user_id]:
        if is_near_duplicate(event.message, msg):
            return "Never", "Near Duplicate"

    # Fatigue check
    one_hour_ago = now - timedelta(hours=1)
    recent = [t for t in user_history[event.user_id] if t > one_hour_ago]

    if len(recent) >= HOURLY_LIMIT:
        return "Later", "Fatigue Control"

    # Save current event
    user_history[event.user_id].append(now)
    user_messages[event.user_id].append(event.message)

    return "Now", "Default"