[← Back to README](../README.md)

# Safety and rules

## Safety model

- **Dry-run is the default.** Real sending requires `DRY_RUN=false` explicitly.
- **Allowlist.** Real emails go only to addresses in `TEST_RECIPIENTS`. Everything else is blocked and logged.
- **Hard cap:** max 3 sends per run, 10s rate limit between sends.
- **Tone filter:** spammy/aggressive phrases are softened automatically.
- **Opt-out:** every draft ends with an unsubscribe line; never contact anyone who opts out.
- **No real customer data** — `data/leads_sample.csv` is fabricated (plus one internal test address).
- Secrets live only in `.env` (gitignored). See `.env.example`.
