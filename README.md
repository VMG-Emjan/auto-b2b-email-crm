<div align="center">

<img src="docs/assets/logo.svg" alt="b2b-email-proof logo" width="120">

# b2b-email-proof

**A B2B e-mail and CRM agent that is safe by default and cannot do bulk outreach.**

It reads a small lead list, writes personalised drafts and previews them in dry-run mode.<br />
Real sends go only to an allowlist (max 3), and CRM records go to HubSpot Free or an import CSV.

[![Python](https://img.shields.io/badge/Python-3.10%2B%20stdlib%20only-3776ab?style=flat-square&logo=python&logoColor=white)](requirements.txt)
[![Dry run](https://img.shields.io/badge/default-dry%20run-f4c430?style=flat-square)](docs/safety.md)
[![CRM](https://img.shields.io/badge/CRM-HubSpot%20Free%20or%20CSV-ff7a59?style=flat-square)](docs/reference.md)
[![Cost](https://img.shields.io/badge/cost-%240-2ea44f?style=flat-square)](docs/limitations.md)

<a href="#get-started"><img alt="Get started" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="docs/safety.md"><img alt="Safety model" src="https://img.shields.io/badge/Safety%20model-24292f?style=for-the-badge" height="40"></a> <a href="docs/limitations.md"><img alt="Proof checklist" src="https://img.shields.io/badge/Proof%20checklist-24292f?style=for-the-badge" height="40"></a>

<br />

<img src="docs/assets/hero.svg" alt="Lead CSV, drafts, dry run, send gate, CRM and JSONL log." width="1000" />

<sub>Drafts are free to make; sending has to pass three locks.</sub>

<img src="docs/assets/readme/screen-preview-md.jpg" alt="outputs/dry_run_preview.md rendered by GitHub, showing the first draft." width="1000" />

<sub>Real `outputs/dry_run_preview.md` written by `python scripts/dry_run.py` from the fictitious sample leads, rendered with GitHub's Markdown API.</sub>

</div>

## What b2b-email-proof does

This is a demonstration proof, not a campaign system. It shows the whole loop (lead list, personalised draft,
send, CRM record, audit log) with the safety rails a real outreach tool needs.

| Layer | Tool | Cost |
|---|---|---|
| Drafts | `src/agent.py` with a tone filter and an opt-out line | $0 |
| Email sending | Gmail SMTP (App Password, personal test only) | $0 |
| CRM | HubSpot Free (private-app token) or CSV import fallback | $0 |
| Audit | `outputs/activity_log.jsonl`, one JSON line per event | $0 |

## Get started

No `pip install` needed: standard library only.

```
copy .env.example .env
python scripts/dry_run.py                 # generate + preview all drafts (never sends)
python scripts/sync_crm.py --export-csv   # HubSpot import CSV, no API call
```

Real sends and HubSpot sync need values in `.env`; see [setup and reference](docs/reference.md#setup).

## Showcases

### Five personalised drafts, nothing sent

<img src="docs/assets/readme/dryrun.svg" alt="dry_run.py writes five drafts to outputs/dry_run_preview.md and sends nothing." width="800" />

<img src="docs/assets/readme/screen-dry-run.jpg" alt="Terminal output of python scripts/dry_run.py." width="800" />

<sub>Real output of `python scripts/dry_run.py` on `data/leads_sample.csv` (fictitious leads, example.com). Middle cut with `…`; the local path is shown as `<repo>`.</sub>

### The send gate and the CRM fallback

<img src="docs/assets/readme/gate.svg" alt="send_test.py refuses while DRY_RUN is not false; sync_crm.py writes a HubSpot import CSV." width="800" />

<img src="docs/assets/readme/screen-safety-crm.jpg" alt="Terminal output of send_test.py refusing, sync_crm.py --export-csv and the CSV." width="800" />

<sub>Real output with no `.env`: the send is refused (exit 1) and the CRM step writes a CSV instead of calling HubSpot.</sub>

### Every step in the audit log

<img src="docs/assets/readme/screen-activity-log.jpg" alt="outputs/activity_log.jsonl with dry_run, send_refused and crm_csv_exported events." width="800" />

<sub>Real `outputs/activity_log.jsonl` after the three runs above (path shortened to `<repo>`).</sub>

## How it works

```
data/leads_sample.csv → src/agent.py (draft + tone filter + opt-out)
  → scripts/dry_run.py      preview only
  → scripts/send_test.py    DRY_RUN=false + allowlist + max 3, 10 s apart → Gmail SMTP
  → scripts/sync_crm.py     HubSpot upsert + note, or import CSV
  → outputs/activity_log.jsonl
```

## Quality

- The dry run, the refused send and the CSV fallback were run for this README (screenshots above).
- The proof checklist records a real allowlisted test e-mail and a HubSpot sync on 2026-07-07: [proof checklist](docs/limitations.md#proof-checklist).
- No automated test suite in the repository.

## Known limitations

- Deliberately tiny: max 3 sends per run, allowlist only.
- Gmail SMTP only for real sends.

## Documentation

| Page | Contents |
|---|---|
| [Free tools used](docs/overview.md) | Stack and cost |
| [Safety model](docs/safety.md) | Dry run, allowlist, cap, tone filter, opt-out |
| [Setup and reference](docs/reference.md) | Setup, commands, outputs |
| [Proof checklist and cost](docs/limitations.md) | What was proven and how |
