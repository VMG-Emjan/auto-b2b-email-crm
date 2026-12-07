[← Back to README](../README.md)

# Overview and features

A minimal, safety-first **B2B email + CRM agent mini-proof**. It reads a small lead list, generates personalized outreach drafts, previews everything in dry-run mode, can send a strictly limited real test email (allowlist only), and produces CRM records (HubSpot Free API or a HubSpot-import-compatible CSV).

This is a **demonstration proof**, not a campaign system. It deliberately cannot do bulk outreach.

## Free tools used

| Layer | Tool | Cost |
|---|---|---|
| Email sending | Gmail SMTP (App Password, personal test only) | $0 |
| CRM | HubSpot Free (private-app token) or CSV import fallback | $0 |
| Runtime | Python 3.10+ standard library only | $0 |
