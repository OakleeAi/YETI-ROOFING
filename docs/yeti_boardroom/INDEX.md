# Yeti Boardroom — Vault Index

Single source of truth for Boardroom marketing docs (Ad Vault), the TikTok
ads setup kit, and the Tigre lead-system replication standard.

## Boardroom Google Doc exports
Source: https://docs.google.com/document/d/1vsRw5taDr3z7IxsqQ_DtyXRvwHcgpJRVWCiU435eSoU
Full text preserved, links intact.

| File | Source tab | Status |
|------|-----------|--------|
| `ad-scripts.md` | Ad Scripts (all verticals — Home Services/roofing incl.) | ✅ done |
| `google-search-ads-sop.md` | Google Search Ads SOP | ✅ done |
| `tiktok-ads-sop.md` | TikTok Ads SOP | ✅ done |
| `lead-form-sop.md` | Facebook & TikTok Lead Form SOP | ✅ done |
| `fb-pixel-tracking-and-compliance.md` | Facebook Pixel Tracking + Compliance 101 | ✅ done |

> Note: the original request referenced an "Ad Scripts (roofing)", a "TikTok Lead
> Form", and a "Facebook Ad Tracking for Peptides" tab. The delivered set is the
> five files above (final scope). The ad-scripts file covers all verticals
> including roofing; the lead-form file covers both Facebook and TikTok. The doc
> contains **no peptides content** — that material is the Facebook Pixel Tracking
> + Compliance doc, committed as `fb-pixel-tracking-and-compliance.md`.

## TikTok Ads setup kit (derived operational docs)
| File | Purpose |
|------|---------|
| `tiktok-ads-overview.md` | Overview, account info, optimization event. |
| `tiktok-ads-runbook.md` | Step-by-step setup click-path (derived from `tiktok-ads-sop.md`). |
| `tiktok-ads-checklist.md` | Pre-launch checklist. |
| `pixel/tiktok-base-pixel.html` | Base TikTok Pixel snippet. |
| `pixel/tiktok-events.js` | Roofing lead-gen event helpers. |

## Email sender DNS (tigretechnology.com)

| File | Purpose |
|------|---------|
| `dns-email-sender-setup.md` | GoDaddy records required to verify `bookings@notify.tigretechnology.com`, verification steps, and the already-verified fallback senders. |
| `scripts/check-email-dns.py` | Checks the required TXT/NS records from a container without `dig`; exits non-zero while any are missing. |

## Tigre client lead-system replication

| File | Purpose | Status |
|------|---------|--------|
| [`../replication/MASTER_PROMPT.md`](../replication/MASTER_PROMPT.md) | Authoritative, industry-neutral command and acceptance standard for cloning the Yeti lead machine. | **Authoritative** |

The master prompt supersedes any earlier local QUICKSTART or replication-kit draft.
