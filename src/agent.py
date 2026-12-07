"""Lead loader + personalized draft generator (template-based, zero LLM cost)."""
import csv
import os

from src.safety import soften

LEADS_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "leads_sample.csv")

DEFAULT_SENDER_NAME = "Your Name"

SUBJECT_TEMPLATE = "{company} — a fix for {pain_short}"

BODY_TEMPLATE = """Hi {first_name},

I noticed {company} likely deals with a common problem: {pain_point}.

We build small automation agents for exactly this. For you that would mean {offer_angle} — set up as a low-risk pilot first, so you can see it working before committing to anything.

If that sounds relevant, I'd be glad to show a 10-minute demo. If not, no follow-up — just reply "not interested" and I won't contact you again.

Best regards,
{sender_name}
--
This is a one-off message sent as part of a small pilot. Reply "unsubscribe" and you will never hear from me again.
"""


def load_leads(path: str = LEADS_PATH) -> list:
    with open(path, newline="", encoding="utf-8") as f:
        return [row for row in csv.DictReader(f) if row.get("email", "").strip()]


def _pain_short(pain_point: str) -> str:
    words = pain_point.split()
    return " ".join(words[:4]) if len(words) > 4 else pain_point


def generate_draft(lead: dict) -> dict:
    first_name = lead["contact_name"].split()[0]
    subject = SUBJECT_TEMPLATE.format(
        company=lead["company"], pain_short=_pain_short(lead["pain_point"])
    )
    body = BODY_TEMPLATE.format(
        first_name=first_name,
        company=lead["company"],
        pain_point=lead["pain_point"],
        offer_angle=lead["offer_angle"],
        sender_name=os.environ.get("SENDER_NAME", "").strip() or DEFAULT_SENDER_NAME,
    )
    return {
        "to": lead["email"].strip(),
        "company": lead["company"],
        "contact_name": lead["contact_name"],
        "role": lead["role"],
        "subject": soften(subject),
        "body": soften(body),
    }


def generate_all_drafts() -> list:
    return [generate_draft(lead) for lead in load_leads()]
