# b2b-email-proof

A minimal, safety-first **B2B email + CRM agent mini-proof**. It reads a small lead list, generates personalized outreach drafts, previews everything in dry-run mode, can send a strictly limited real test email (allowlist only), and produces CRM records (HubSpot Free API or a HubSpot-import-compatible CSV).

This is a **demonstration proof**, not a campaign system. It deliberately cannot do bulk outreach.

## Free tools used

| Layer | Tool | Cost |
|---|---|---|
| Email sending | Gmail SMTP (App Password, personal test only) | $0 |
| CRM | HubSpot Free (private-app token) or CSV import fallback | $0 |
| Runtime | Python 3.10+ standard library only | $0 |

## Safety model

- **Dry-run is the default.** Real sending requires `DRY_RUN=false` explicitly.
- **Allowlist.** Real emails go only to addresses in `TEST_RECIPIENTS`. Everything else is blocked and logged.
- **Hard cap:** max 3 sends per run, 10s rate limit between sends.
- **Tone filter:** spammy/aggressive phrases are softened automatically.
- **Opt-out:** every draft ends with an unsubscribe line; never contact anyone who opts out.
- **No real customer data** — `data/leads_sample.csv` is fabricated (plus one internal test address).
- Secrets live only in `.env` (gitignored). See `.env.example`.

## Setup

```
copy .env.example .env
# fill in SMTP_USER, SMTP_PASSWORD (Gmail App Password), TEST_RECIPIENTS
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
