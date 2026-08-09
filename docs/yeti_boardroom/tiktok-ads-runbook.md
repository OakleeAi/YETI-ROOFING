# TikTok Ads Setup — Runbook

Do these in order. Steps 1–3 are done in a browser while logged in as
`tigretech2026@gmail.com` (password in the team password manager). Step 4 is the
part that touches website code — the snippets live in `pixel/`.

---

## Step 1 — Create the TikTok Business Center

1. Go to https://business.tiktok.com and click **Get Started / Create Now**.
2. Log in with the Yeti Roofing TikTok account (or create one for
   `tigretech2026@gmail.com`).
3. Enter business info: **Yeti Roofing**, business type, country/region, industry
   = *Home Improvement / Construction*.
4. Verify the email sent to `tigretech2026@gmail.com`.
5. Finish setup and confirm you can reach the Business Center dashboard.

**Done when:** Business Center exists, info complete, email verified, dashboard loads.

---

## Step 2 — Create the Ad Account & connect the TikTok profile

1. In Business Center → **Assets → Advertiser Accounts → Add → Create New**.
2. Name it consistently, e.g. `Yeti Roofing – Ad Account`.
3. Set **Time zone** and **billing country** (⚠️ time zone is permanent).
4. Add a **payment method** (Assets → Finance / Payment).
5. Go to **Assets → TikTok Accounts → Add TikTok Account**.
6. Log into the Yeti Roofing TikTok profile and **approve the authorization**.
7. **Assign** that TikTok account to the ad account created in step 2.

**Done when:** ad account created, payment added, TikTok profile connected and assigned.

---

## Step 3 — Create the campaign

Reference video (SOP): TikTok Campaign Creation Loom (see `tiktok-ads-overview.md` resources).

1. Open **Ads Manager** → **Campaign → Create**.
2. **Objective:** for lead generation choose **Lead Generation** or **Website
   Conversions** (use Conversions once the pixel + `SubmitForm` event are verified —
   see Step 4).
3. **Budget:** set campaign or ad-group daily budget (start modest, e.g. $20–50/day).
4. **Audience:** location = your service area, age/gender to fit homeowners,
   interests = home improvement / real estate / homeownership.
5. **Placements:** review — start with TikTok placement only.
6. **Creative:** upload video(s). Advertise from the **connected profile**
   (Spark Ads) so engagement lands on the Yeti Roofing profile.
7. **Landing page:** add the destination URL; test it loads and the form works.
8. **Optimization event:** select **Complete Payment / Form / `SubmitForm`**
   (only available after Step 4).
9. **Publish.**

**Done when:** campaign published with correct objective, budget, audience,
creative, landing page, and optimization event.

---

## Step 4 — Install the TikTok Pixel & configure events

Reference video (SOP): TikTok Events Placement Loom.

1. Ads Manager → **Tools → Events → Web Events → Manage → Set up Web Events**.
2. Choose **TikTok Pixel → Manually install code**. Copy the **Pixel ID**.
3. Paste `pixel/tiktok-base-pixel.html` into the site's `<head>` on **every page**
   and replace `YOUR_PIXEL_ID` with your real Pixel ID.
4. Wire conversion events using `pixel/tiktok-events.js`:
   - Fire **`SubmitForm`** on quote/estimate form submit (**primary event**).
   - Fire **`Contact`** on click-to-call / text.
   - Optionally **`ClickButton`** on "Get a Free Estimate", **`ViewContent`** on
     service pages.
5. Use the **TikTok Pixel Helper** Chrome extension to confirm events fire.
6. In **Events Manager**, confirm `PageView` and `SubmitForm` show live data.
7. Back in the campaign, set the **optimization event** to `SubmitForm`.

**Done when:** pixel installed on all pages, events fire, data verified in Events
Manager, optimization event selected.

> ⚠️ This repo has no website code yet. Add the site (or point to the repo/host
> that serves yetiroofing) and install the snippets there. If the site is on a
> no-code host (Shopify, Webflow, Wix, GHL/HighLevel, etc.), TikTok also offers a
> one-click partner integration under **Events → Connect a partner platform**.

---

## Troubleshooting

- Confirm you're logged into the correct TikTok account.
- Confirm Business Center **owns** the ad account.
- Confirm the TikTok profile is **assigned** to the ad account.
- Pixel not firing? Check it's on every page and the Pixel ID is correct; use the
  Pixel Helper extension.
- Test tracking **before** spending money.
