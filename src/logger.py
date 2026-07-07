"""Append-only JSONL activity log under outputs/."""
import json
import os
from datetime import datetime, timezone

LOG_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs", "activity_log.jsonl")


def log_event(event: str, **fields):
    record = {"ts": datetime.now(timezone.utc).isoformat(), "event": event, **fields}
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record
