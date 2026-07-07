"""Dry-run: generate all personalized drafts, print previews, write them to
outputs/dry_run_preview.md. Never sends anything."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.agent import generate_all_drafts
from src.config import load_env
from src.logger import log_event
from src.safety import get_allowlist

PREVIEW_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs", "dry_run_preview.md")


def main():
    load_env()
    drafts = generate_all_drafts()
    allowlist = get_allowlist()

    lines = ["# Dry-run preview\n"]
    for i, d in enumerate(drafts, 1):
        allowed = "YES (in allowlist)" if d["to"].lower() in allowlist else "no"
        print(f"--- Draft {i}/{len(drafts)} -> {d['to']} (sendable: {allowed})")
        print(f"Subject: {d['subject']}\n")
        print(d["body"])
        lines += [
            f"## Draft {i}: {d['company']} ({d['contact_name']}, {d['role']})",
            f"- **To:** {d['to']}",
            f"- **Sendable (allowlist):** {allowed}",
            f"- **Subject:** {d['subject']}",
            "", "```", d["body"], "```", "",
        ]

    os.makedirs(os.path.dirname(PREVIEW_PATH), exist_ok=True)
    with open(PREVIEW_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    log_event("dry_run", drafts=len(drafts), allowlisted=sum(
        1 for d in drafts if d["to"].lower() in allowlist))
    print(f"\n[dry-run] {len(drafts)} drafts written to {os.path.abspath(PREVIEW_PATH)}")
    print("[dry-run] Nothing was sent. Sending requires scripts/send_test.py with DRY_RUN=false.")


if __name__ == "__main__":
    main()
