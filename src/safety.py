"""Safety rails: allowlist, send cap, rate limit, tone softening, dry-run default."""
import os
import re
import time

MAX_SENDS_PER_RUN = 3
RATE_LIMIT_SECONDS = 10

# aggressive/spammy phrases -> softer alternatives
SOFTEN_MAP = {
    r"\bact now\b": "when it suits you",
    r"\blimited time\b": "flexible",
    r"\bguaranteed?\b": "designed",
    r"\bfree money\b": "cost savings",
    r"\bbuy now\b": "take a look",
    r"\burgent\b": "timely",
    r"\bonce in a lifetime\b": "practical",
    r"\bdon't miss out\b": "worth a look",
    r"!!+": "!",
}


def is_dry_run() -> bool:
    """Default is dry-run. Sending requires DRY_RUN=false explicitly."""
    return os.environ.get("DRY_RUN", "true").strip().lower() != "false"


def get_allowlist() -> set:
    raw = os.environ.get("TEST_RECIPIENTS", "")
    return {a.strip().lower() for a in raw.split(",") if a.strip()}


def is_allowed_recipient(email: str) -> bool:
    return email.strip().lower() in get_allowlist()


def soften(text: str) -> str:
    for pattern, replacement in SOFTEN_MAP.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


class SendBudget:
    """Hard cap on real sends per run, with rate limiting between sends."""

    def __init__(self, max_sends: int = MAX_SENDS_PER_RUN):
        self.max_sends = max_sends
        self.sent = 0

    def can_send(self) -> bool:
        return self.sent < self.max_sends

    def register_send(self):
        self.sent += 1
        if self.sent < self.max_sends:
            time.sleep(RATE_LIMIT_SECONDS)
