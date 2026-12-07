[← Back to README](../README.md)

# Status and limitations

## Proof checklist

- [x] Dry-run produces 5 personalized drafts (`outputs/dry_run_preview.md`)
- [x] Send refused while `DRY_RUN=true` (exit 1, logged `send_refused`)
- [x] Non-allowlisted recipients blocked (4× `send_blocked` in log)
- [x] Real test email sent to allowlisted address and verified in inbox via IMAP (2026-07-07)
- [x] CRM import CSV generated (`outputs/crm_import.csv`)
- [x] HubSpot contact + note via API (5 contacts upserted + email drafts attached as notes, 2026-07-07)
- [x] JSONL activity log

## Cost note

Entire proof runs on free tiers: $0. No credit card, no paid plan, no domain verification required.
