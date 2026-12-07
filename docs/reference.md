[← Back to README](../README.md)

# Setup and reference

## Setup

```
copy .env.example .env
# fill in SMTP_USER, SMTP_PASSWORD (Gmail App Password), TEST_RECIPIENTS
# optional: SENDER_NAME — the name in the e-mail signature (default "Your Name")
```

No `pip install` needed — stdlib only.

## Commands

```
python scripts/dry_run.py          # generate + preview all drafts (never sends)
python scripts/send_test.py        # real send: allowlist only, max 3, needs DRY_RUN=false
python scripts/sync_crm.py         # HubSpot upsert + note (needs HUBSPOT_TOKEN)
python scripts/sync_crm.py --export-csv   # force CRM import CSV fallback
```

## Outputs

- `outputs/dry_run_preview.md` — all drafts with sendability flags
- `outputs/crm_import.csv` — HubSpot-ready contact import
- `outputs/activity_log.jsonl` — every event (drafts, blocks, sends, CRM syncs)
