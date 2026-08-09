# TikTok Ads Setup — Yeti Roofing

Operational kit for standing up TikTok advertising for Yeti Roofing, based on
the Ad Vault Boardroom "TikTok Ads Setup" SOP.

## Contents

| File | Purpose |
|------|---------|
| `tiktok-ads-runbook.md` | Step-by-step click-path for Business Center, Ad Account, Campaign, and Pixel. |
| `tiktok-ads-checklist.md` | Pre-launch checklist to tick off before spending money. |
| `pixel/tiktok-base-pixel.html` | Base TikTok Pixel snippet — paste into `<head>`, add your Pixel ID. |
| `pixel/tiktok-events.js` | Roofing lead-gen event helpers (SubmitForm, Contact, etc.). |

## Account

| Field | Value |
|-------|-------|
| Login email | `tigretech2026@gmail.com` |
| Password | **Stored in the team password manager — not committed to git.** |
| Advertise from | The connected Yeti Roofing TikTok profile (never a generated identity). |

## What this kit does and does not do

- **Does:** documents every step, provides the exact pixel/event code to install,
  and gives a launch checklist.
- **Does not:** create the Business Center, log in, add payment, or verify email —
  those are interactive browser steps that a person must complete. Follow
  `tiktok-ads-runbook.md` to do them.

## Optimization event

For a roofing lead-gen funnel, the primary conversion is a **quote/estimate form
submission**. Optimize the campaign toward the **`SubmitForm`** event once it is
firing and verified in Events Manager.
