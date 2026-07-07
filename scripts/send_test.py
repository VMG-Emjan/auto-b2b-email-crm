"""Send real test emails — only to allowlisted addresses, max 3 per run,
and only when DRY_RUN=false. Everything else is refused and logged."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.agent import generate_all_drafts
from src.config import load_env
from src.email_client import send_email
from src.logger import log_event
from src.safety import SendBudget, is_allowed_recipient, is_dry_run


def main():
    load_env()
    if is_dry_run():
        print("[send-test] DRY_RUN is not 'false' -> refusing to send. "
              "Set DRY_RUN=false in .env after reviewing the dry-run preview.")
        log_event("send_refused", reason="dry_run_active")
        return 1

    budget = SendBudget()
    results = []
    for d in generate_all_drafts():
        if not is_allowed_recipient(d["to"]):
            log_event("send_blocked", to=d["to"], reason="not_in_allowlist")
            print(f"[blocked] {d['to']} — not in TEST_RECIPIENTS allowlist")
            continue
        if not budget.can_send():
            log_event("send_blocked", to=d["to"], reason="max_sends_reached")
            print(f"[blocked] {d['to']} — max {budget.max_sends} sends per run reached")
            continue
        result = send_email(d["to"], d["subject"], d["body"])
        budget.register_send()
        log_event("email_sent", **result)
        results.append(result)
        print(f"[sent] {d['to']} — {d['subject']}")

    print(f"\n[send-test] {len(results)} email(s) sent, everything logged to outputs/activity_log.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
