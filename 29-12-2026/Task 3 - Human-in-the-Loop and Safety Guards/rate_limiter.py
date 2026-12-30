from datetime import datetime, timedelta, timezone
from database import count_recent_runs, record_run

MAX_RUNS = 5


def check_rate_limit(user_id):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=1)

    count = count_recent_runs(
        user_id,
        cutoff.isoformat()
    )

    if count >= MAX_RUNS:
        return False

    record_run(user_id, now.isoformat())
    return True
