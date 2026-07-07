"""CRM layer: HubSpot Free API if HUBSPOT_TOKEN is set, otherwise a
HubSpot-import-compatible CSV export. Stdlib only (urllib)."""
import csv
import json
import os
import urllib.error
import urllib.request

HUBSPOT_BASE = "https://api.hubapi.com"
EXPORT_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs", "crm_import.csv")


def _token() -> str:
    return os.environ.get("HUBSPOT_TOKEN", "").strip()


def has_hubspot() -> bool:
    return bool(_token())


def _request(method: str, path: str, payload: dict = None) -> dict:
    req = urllib.request.Request(
        HUBSPOT_BASE + path,
        data=json.dumps(payload).encode("utf-8") if payload else None,
        method=method,
        headers={
            "Authorization": f"Bearer {_token()}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HubSpot API {e.code}: {e.read().decode('utf-8')[:300]}")


def upsert_contact(draft: dict) -> dict:
    """Create contact; on 409 (exists) update it instead."""
    first, _, last = draft["contact_name"].partition(" ")
    props = {
        "email": draft["to"],
        "firstname": first,
        "lastname": last or "-",
        "company": draft["company"],
        "jobtitle": draft["role"],
    }
    try:
        return _request("POST", "/crm/v3/objects/contacts", {"properties": props})
    except RuntimeError as e:
        if "409" not in str(e):
            raise
        # contact exists -> find by email, then PATCH
        search = _request(
            "POST",
            "/crm/v3/objects/contacts/search",
            {"filterGroups": [{"filters": [
                {"propertyName": "email", "operator": "EQ", "value": draft["to"]}
            ]}]},
        )
        contact_id = search["results"][0]["id"]
        return _request(
            "PATCH", f"/crm/v3/objects/contacts/{contact_id}", {"properties": props}
        )


def add_note(contact_id: str, subject: str, body: str) -> dict:
    """Attach the drafted email as a note on the contact."""
    import time
    note = _request(
        "POST",
        "/crm/v3/objects/notes",
        {
            "properties": {
                "hs_note_body": f"[b2b-email-proof draft]\nSubject: {subject}\n\n{body}",
                "hs_timestamp": str(int(time.time() * 1000)),
            },
            "associations": [{
                "to": {"id": contact_id},
                "types": [{
                    "associationCategory": "HUBSPOT_DEFINED",
                    "associationTypeId": 202,  # note -> contact
                }],
            }],
        },
    )
    return note


def export_import_csv(drafts: list, statuses: dict = None) -> str:
    """Fallback: write a CSV that HubSpot Free's contact importer accepts as-is."""
    statuses = statuses or {}
    os.makedirs(os.path.dirname(EXPORT_PATH), exist_ok=True)
    # utf-8-sig so Excel and HubSpot's importer read Unicode correctly
    with open(EXPORT_PATH, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([
            "First Name", "Last Name", "Email", "Company Name", "Job Title",
            "Last Activity", "Notes",
        ])
        for d in drafts:
            first, _, last = d["contact_name"].partition(" ")
            writer.writerow([
                first, last or "-", d["to"], d["company"], d["role"],
                statuses.get(d["to"], "draft (dry-run)"),
                f"Drafted subject: {d['subject']}",
            ])
    return EXPORT_PATH
