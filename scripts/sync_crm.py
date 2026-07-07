"""Sync leads to CRM. With HUBSPOT_TOKEN: upsert contacts + attach draft as note.
Without token (or with --export-csv): write HubSpot-import-compatible CSV."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.agent import generate_all_drafts
from src.config import load_env
from src.crm_client import add_note, export_import_csv, has_hubspot, upsert_contact
from src.logger import log_event


def main():
    load_env()
    drafts = generate_all_drafts()
    force_csv = "--export-csv" in sys.argv

    if has_hubspot() and not force_csv:
        for d in drafts:
            contact = upsert_contact(d)
            note = add_note(contact["id"], d["subject"], d["body"])
            log_event("crm_contact_synced", email=d["to"],
                      contact_id=contact["id"], note_id=note["id"])
            print(f"[hubspot] contact {contact['id']} upserted + note {note['id']} ({d['to']})")
        print(f"\n[sync-crm] {len(drafts)} contacts synced to HubSpot")
    else:
        reason = "--export-csv flag" if force_csv else "no HUBSPOT_TOKEN set"
        path = export_import_csv(drafts)
        log_event("crm_csv_exported", path=os.path.abspath(path), contacts=len(drafts))
        print(f"[sync-crm] {reason} -> HubSpot import CSV written: {os.path.abspath(path)}")
        print("[sync-crm] Import via HubSpot Free: Contacts -> Import -> CSV.")


if __name__ == "__main__":
    main()
