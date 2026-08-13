# Tigre Client Lead Machine — Master Clone Prompt

Use this file as the single source of truth when cloning the Yeti lead system for a new client. Replace every `{{PLACEHOLDER}}`, then paste the completed prompt into ChatGPT, Claude, Codex, or Claude Code.

This system covers the full path:

**Ads and organic traffic → branded funnel → conversion tracking → CRM → instant alerts → instant email/SMS → follow-up → reporting → optimization → daily health checks**

It does not assume roofing. The industry-specific estimator, booking form, quiz, demo form, trial signup, or lead form is called the **primary conversion flow** throughout this document.

---

## 1. Client Intake Block

Complete this block first. Do not begin a build with blanks in any field marked REQUIRED.

```yaml
client:
  legal_name: "{{CLIENT_LEGAL_NAME}}"                    # REQUIRED
  public_brand: "{{PUBLIC_BRAND_NAME}}"                  # REQUIRED
  industry: "{{INDUSTRY}}"                               # REQUIRED
  offer: "{{CORE_OFFER}}"                                # REQUIRED
  offer_mechanism: "{{THE_NEW_WAY_OR_UNIQUE_MECHANISM}}" # REQUIRED
  primary_conversion: "{{ESTIMATE|BOOKING|DEMO|TRIAL|FORM}}"
  service_area: "{{CITIES_ZIPS_OR_NATIONWIDE}}"           # REQUIRED
  timezone: "{{TIMEZONE}}"
  phone: "{{PUBLIC_PHONE}}"
  owner_name: "{{OWNER_NAME}}"
  lead_responder_name: "{{LEAD_RESPONDER}}"
  lead_response_sla_minutes: 5

brand:
  domain: "{{DOMAIN}}"                                   # REQUIRED
  logo_folder: "{{LOGO_FOLDER_OR_URL}}"
  brand_colors: "{{HEX_COLORS}}"
  voice: "{{BRAND_VOICE}}"
  forbidden_claims: "{{COMPLIANCE_OR_BRAND_RESTRICTIONS}}"
  casting_standard: "{{CUSTOMER_AVATAR_AND_PRESENTER_RULES}}"

accounts:
  primary_google_login: "{{GOOGLE_LOGIN}}"
  meta_business_name: "{{META_BUSINESS_PORTFOLIO}}"
  meta_business_id: "{{META_BUSINESS_ID}}"
  meta_ad_account_id: "{{META_AD_ACCOUNT_ID}}"
  facebook_page_name: "{{FACEBOOK_PAGE_NAME}}"
  facebook_page_id: "{{FACEBOOK_PAGE_ID}}"
  instagram_handle: "{{INSTAGRAM_HANDLE}}"
  google_ads_customer_id: "{{GOOGLE_ADS_CUSTOMER_ID}}"
  tiktok_business_id: "{{TIKTOK_BUSINESS_ID_OR_NONE}}"

funnel:
  website_platform: "{{LOVABLE|WEBFLOW|WORDPRESS|GHL|CUSTOM}}"
  website_project_url: "{{PROJECT_URL}}"
  landing_page_url: "https://{{DOMAIN}}/{{LANDING_PATH}}"
  thank_you_url: "https://{{DOMAIN}}/{{THANK_YOU_PATH}}"
  conversion_provider: "{{ROOFR|GHL|CALENDLY|TYPEFORM|CUSTOM|OTHER}}"
  conversion_flow_url: "{{FORM_OR_WIDGET_URL}}"
  webhook_or_trigger: "{{WEBHOOK|ZAPIER_TRIGGER|EMAIL_PARSE|API}}"
  lead_source_platform: "{{ROOFR|GHL|NATIVE_FORM|APP|OTHER}}"

tracking:
  meta_dataset_id: "{{META_DATASET_ID}}"
  meta_capi_token_secret_name: "{{META_CAPI_SECRET_NAME}}"
  ga4_measurement_id: "{{GA4_MEASUREMENT_ID}}"
  ga4_api_secret_name: "{{GA4_API_SECRET_NAME}}"
  google_ads_conversion_name: "{{PRIMARY_CONVERSION_NAME}}"

automation:
  n8n_base_url: "{{N8N_URL}}"
  crm: "{{CLIENT_CRM_OR_TIGRE_CRM}}"
  crm_api_url: "{{CRM_API_URL}}"
  telegram_chat_or_group: "{{TELEGRAM_DESTINATION}}"
  telegram_owner_chat: "{{OWNER_ALERT_DESTINATION}}"
  telegram_team_chat: "{{TEAM_ALERT_DESTINATION}}"
  resend_sender: "{{BRAND}} <{{SENDER_EMAIL}}>"
  responder_email: "{{RESPONDER_EMAIL}}"
  responder_phone: "{{RESPONDER_PHONE}}"

economics:
  daily_meta_budget: {{META_DAILY_BUDGET}}
  daily_google_budget: {{GOOGLE_DAILY_BUDGET}}
  target_cpl: {{TARGET_CPL}}
  review_spend: {{REVIEW_SPEND}}
  kill_spend_zero_leads: {{KILL_SPEND}}
  scale_multiplier_min: 1.2
  scale_multiplier_max: 1.5
  average_sale: {{AVERAGE_SALE}}
  gross_margin_percent: {{GROSS_MARGIN_PERCENT}}
  estimated_ltv: {{ESTIMATED_LTV}}

content:
  approved_posts_per_day: {{POSTS_PER_DAY}}
  approved_post_times: "{{LOCAL_TIMES}}"
  low_queue_threshold: 4

durability:
  repository_name: "{{CLIENT_SLUG}}-system"
  credential_owner: "{{CLIENT_OR_TIGRE}}"

launch:
  launch_date: "{{YYYY-MM-DD}}"
  ads_initially_paused: true
  requires_owner_publish_approval: true
```

---

## 2. The One Master Command

Paste the completed intake block above this command.

```text
BUILD THE TIGRE CLIENT LEAD MACHINE described below for this client from front to back.

You are the implementation owner. Work autonomously through every safe, reversible, in-scope step. Use existing signed-in browser sessions, APIs, connectors, local code, and the client's authorized accounts. Do not merely give instructions when you can complete the action.

OPERATING RULES
1. Never delete records, workflows, ads, contacts, files, or assets. Archive or pause only when explicitly authorized.
2. Temporary searches and filters are allowed, but restore every screen to its original unfiltered state before leaving it.
3. Never mix clients' assets. Each client gets its own Business Portfolio, ad account, dataset/pixel, domain, CRM records, API credentials, sender domain, content library, and reporting.
4. Store all tokens and API keys in platform secrets/credentials. Never paste secrets into workflow node text, code, logs, chat reports, or source control.
5. Build all paid campaigns PAUSED. Do not publish or enable spend without the owner's explicit approval.
6. Mark every test identity clearly in internal systems, but do not use the words test, fake, sample, pipe, junk, or QA in any field that a production junk filter may reject. Use a realistic reserved identity and unique email alias.
7. Do not claim success from UI setup alone. Every critical path requires an end-to-end receipt.
8. When blocked by login, OAuth, passkey, billing, legal acceptance, or human judgment, stop only at that screen, tell the human exactly what to approve, and resume after they say done.
9. Do not silently change budgets, geographic targeting, payment methods, live campaigns, domain DNS, or public brand voice.
10. Report facts only. Distinguish configured, published, active, delivering, and verified.

BUILD ORDER — DO NOT REORDER

PHASE 0 — DISCOVERY AND ASSET MAP
- Inventory the website, domain/DNS, conversion provider, CRM, Meta assets, Google assets, email sender, alert channel, n8n/Zapier, creative library, billing owners, and current campaigns.
- Record every asset ID and owner in a Client Asset Registry.
- Identify any asset owned by another client's portfolio. Use ownership transfer or partner sharing; never merge unrelated portfolios.
- Produce a red/yellow/green preflight report and resolve red items before paid traffic.

PHASE 1 — DOMAIN, EMAIL, AND BRAND FOUNDATION
- Verify the production domain points to the correct website host.
- Configure and verify inbound MX, SPF, DKIM, and DMARC for the client's mail provider.
- Configure the transactional sender domain for Resend or the selected provider.
- Send one inbound and one outbound mailbox test. Confirm delivery and SPF/DKIM/DMARC pass from full headers.
- Confirm the public phone, sender email, logo, colors, legal name, privacy policy, terms, and consent language.
- Never overwrite unrelated DNS records. Preserve all verified records.

PHASE 2 — BRANDED FUNNEL
- Build or audit the branded landing page on the client's domain.
- Keep the client's domain in the middle: traffic lands on the client domain, the primary conversion flow is embedded or integrated there, and completion reaches a branded thank-you state.
- Mobile-first QA at 375x812 and desktop QA at 1440px.
- Verify every step: page load, form/widget load, address or qualification step, questions, contact submission, confirmation, mobile keyboard behavior, CTA, legal consent, thank-you state, and CRM creation.
- Capture screenshots of every step.
- If the third-party iframe cannot signal the parent page, use the provider webhook/API/trigger and server-side conversion events. Do not fake browser tracking.

PHASE 3 — CRM AND LEAD DATA CONTRACT
- Define one normalized lead object:
  lead_id, event_id, created_at, first_name, last_name, full_name, email, phone, address_1, city, state, postal_code, country, service, source, campaign, ad_set, ad, landing_page, conversion_provider, estimate_low, estimate_high, appointment_time, consent, status.
- Map the conversion provider payload into this object once. All downstream systems consume the normalized object.
- Create/update the CRM contact and opportunity/job without duplicates.
- Deduplicate by provider lead ID first, then normalized email+phone+address. Use an idempotency key and a short alert cooldown.
- Make the winning claim atomic: the first valid execution creates the CRM/intake claim; duplicate-key rejection means another execution won and this execution exits before CAPI, alerts, email, SMS, or nurture. Random delay is not a substitute for atomicity.
- Preserve repeat-lead intelligence: update the existing contact and alert that the person returned; do not create a duplicate sequence.
- Define terminal CRM statuses that stop automation: LOST, WON, UNQUALIFIED, OPTED_OUT, INVALID.

PHASE 4 — N8N LEAD INTAKE WORKFLOW
Create a client-specific workflow named "{{PUBLIC_BRAND_NAME}} — Lead Intake v1" with these logical steps:
1. Production webhook/trigger.
2. Normalize and validate payload.
3. Junk and internal-test gate.
4. Idempotency/deduplication gate.
5. CRM upsert.
6. Meta Conversions API event using the same stable event_id as any browser event.
7. GA4 Measurement Protocol generate_lead event.
8. Immediate Telegram alert with CALL WITHIN 5 MINUTES, lead details, source, and estimate/booking data.
9. Immediate branded email containing the customer's actual estimate, booking details, trial instructions, or next step.
10. Optional immediate SMS if compliant consent and provider credentials exist.
11. Follow-up waits and CRM-status checks before every send.
12. Day 1, Day 3, and Day 7 follow-ups; extend to the client's approved cadence.
13. Failure branch to TIGRETALK containing workflow, node, execution URL, and a concise error.

The workflow must never send a customer email or SMS for junk/internal records. It may notify TIGRETALK that the record was filtered.

PHASE 5 — TRACKING
META
- Create/claim the client's dataset inside the correct client portfolio.
- Install the base pixel on the website.
- Fire the primary conversion as Lead from the server on every accepted production lead.
- Include event_id, event_time, action_source, event_source_url, hashed email/phone, IP, user agent, click IDs when available, currency, and value when defensible.
- Test in Events Manager and capture a Server receipt.
- Configure the ad set to optimize for Lead on the correct dataset.

GOOGLE
- Create GA4 property and web stream.
- Install the GA4 tag and keep the Google Ads AW tag for audiences.
- Create a Measurement Protocol secret and fire generate_lead server-side.
- Mark generate_lead as a GA4 key event.
- Import generate_lead into Google Ads as the PRIMARY conversion.
- Demote unreliable iframe/tag-only form actions to secondary.
- Verify GA4 Realtime/DebugView and the Google Ads conversion status.
- Verify Search Console by DNS and submit /sitemap.xml.

PHASE 6 — ALERTS AND SPEED TO LEAD
- Create a dedicated Telegram group or thread containing the owner, assigned responder, and TIGRETALK.
- New lead alert must show name, tap-to-call phone, email, address, source, estimate/booking value, and the 5-minute SLA.
- Send only one primary alert per lead event. Repeat visits receive one repeat-lead alert after the cooldown, never duplicate alerts at the same timestamp.
- Add an escalation if no CRM activity/status change occurs within the client's approved window.
- Send a daily call sheet for untouched/new leads.

PHASE 7 — META ASSET AND CAMPAIGN BUILD
- Create or verify the client's Business Portfolio.
- Claim or partner-share the Facebook Page, connect the professional Instagram account, and assign the ad account.
- Confirm Facebook Page + Instagram identity at the ad level.
- Build the agreed campaign PAUSED with the correct objective, conversion location, dataset, Lead event, service area, age constraints, exclusions, placements, and budget.
- Build a cold ad set and, only when audience size is viable, a warm retargeting ad set that excludes prior leads.
- Fit every creative to placement: 1:1 feed, 4:5 feed, and 9:16 Reels/Stories. Never let critical text enter unsafe crop zones.
- Use industry-compliant copy. Create at least 3 materially different hooks and 2 formats, not cosmetic variants.
- Confirm destination URLs, CTA, identity, tracking parameters, conversion event, and dataset on every ad.
- Leave PAUSED and report exact campaign/ad set/ad IDs.

PHASE 8 — GOOGLE SEARCH BUILD
- Build PAUSED with exact/phrase keywords only unless expansion is explicitly approved.
- Split ad groups by intent, not by trivial keyword variation. Recommended starting structure:
  A. Company/provider intent → homepage or trust page.
  B. Price/estimate/demo/trial intent → primary conversion landing page.
- Add precise service areas and exclusions. Use town names where Google does not recognize a required ZIP.
- Add negative keywords for jobs, salary, DIY, free materials, training, wholesale, unrelated services, and other client-specific waste.
- Write responsive search ads that match each intent and landing page.
- Budget remains PAUSED and at $0 spend until explicit launch approval.

PHASE 9 — OPTIONAL NATIVE LEAD CHANNELS
- For TikTok or Meta native lead forms, use native forms when that is the approved strategy.
- Route native form submissions into the same normalized intake webhook and downstream workflow.
- Do not install an unused pixel merely because a code snippet exists.
- Preserve channel-specific consent, click IDs, campaign/ad IDs, and source attribution.

PHASE 10 — CONTENT MACHINE
- Create an approved content library with permanent client-owned URLs.
- Store caption, theme, image/video URL, platform variants, approval status, used_at, and first_comment.
- Schedule only the approved cadence and timezone.
- Post to Facebook, Instagram, and other approved channels through official APIs or the selected publisher.
- Put hashtags and the conversion link in one first comment when approved; never auto-comment twice.
- Telegram confirmation must show the actual image/video preview, caption, platform post IDs, and status.
- Alert TIGRETALK when fewer than 4 approved unused posts remain.
- Use the cadence from the intake block. Never inherit Yeti's cadence or another client's cadence by accident.
- No public post is allowed until the first batch and brand voice are human-approved.

PHASE 11 — REPORTING, ECONOMICS, AND OPTIMIZER
- Build a daily heartbeat at 8:00 AM client-local time.
- Check production site, conversion endpoint, workflow status, credential expiry, payment/billing warnings, lead volume, yesterday spend, clicks, impressions, CTR, CPC, leads, CPL, appointments, sales, CAC, revenue, ROAS, and LTV:CAC when data exists.
- Alert only on failures or actionable thresholds; still send a concise daily digest.
- Use immutable platform IDs, never name matching, for automation actions.
- Add a broken-pipe tripwire: if meaningful spend continues for the approved observation window while CRM-qualified leads fall to zero, suspend optimizer pause/scale actions and raise a high-priority tracking/funnel alarm. Do not let an optimizer make decisions from a broken conversion pipe.
- Add a daily call-cadence enforcer that lists leads due for contact and flags violations of the 5-minute response SLA. It reports; it does not fabricate calls or move CRM stages.
- Default ad rules unless the intake block overrides them:
  review at the greater of 3 days or review_spend;
  target CPL = target_cpl;
  pause at kill_spend_zero_leads with zero qualified leads;
  never auto-scale without a human call;
  scale winners only 1.2–1.5x per change;
  review weekly after initial learning.
- A lead is not revenue. Reconcile platform leads to CRM-qualified leads, appointments, closed sales, collected revenue, gross profit, CAC, ROAS, and LTV.

PHASE 12 — END-TO-END ACCEPTANCE TEST
Use a fully realistic reserved identity with no junk-filter words and a never-before-used email alias and property/company identity.
Run the complete production path.
Acceptance requires all applicable receipts:
1. Landing page loads on production domain.
2. Conversion flow completes.
3. Provider record created.
4. n8n execution succeeds.
5. CRM record created once.
6. Telegram alert arrives once.
7. Branded transactional email arrives with correct values.
8. SMS arrives if enabled.
9. Meta Lead appears as Server on the correct dataset.
10. GA4 generate_lead appears.
11. Google Ads primary conversion is the imported GA4 event.
12. Follow-up sequence is scheduled.
13. Moving the reserved contact to LOST stops future follow-up.
14. A duplicate submission does not duplicate the CRM record, email sequence, or simultaneous alerts.

If a third-party native email duplicates our branded email, disable the native email only after our branded path passes with a realistic fresh identity. If the provider exposes no switch, keep the native email enabled until provider support confirms the change; never risk leaving real leads with no estimate or confirmation.

PHASE 13 — LAUNCH GATE
Before requesting launch approval, report:
- Production URLs.
- Asset registry and ownership.
- Workflow names and active status.
- Pixel/dataset and GA4 IDs (no secret values).
- Test receipts with timestamps.
- Campaign, ad set, and ad IDs.
- Budgets and payment owner.
- Exact active/paused state.
- Known limitations and open vendor tickets.
- Rollback instructions.

Ask the owner for one explicit word: LAUNCH.
Only after that word, enable the approved campaigns and verify delivery—not merely that toggles changed.

FINAL HANDOFF
Produce:
1. Client Asset Registry.
2. Architecture diagram.
3. Credential inventory by secret name and owner, never secret value.
4. Workflow inventory.
5. Campaign inventory.
6. Test Receipt Log.
7. Human SOP for answering leads within 5 minutes.
8. Failure and rollback runbook.
9. Weekly scorecard template.
10. Open Issues list with owner and next action.
11. A client-owned durability repository containing a redacted intake sheet, architecture, workflow/asset IDs, runbooks, and changelog. Never commit tokens, passwords, API secrets, customer PII, or unredacted exports.

Continue until every non-human item is complete or a specific external blocker is documented. Do not replace execution with generic advice.
```

---

## 3. Human-Only Actions

AI agents can drive most browser and API work, but the following normally require the client or account owner:

1. Password-manager login and MFA/passkey approval.
2. Meta, Google, TikTok, Instagram, and provider OAuth consent.
3. Accepting terms, business verification, identity verification, and security reviews.
4. Adding or changing payment methods and approving charges.
5. Approving public brand voice, regulated claims, legal disclaimers, and the first content/ad batch.
6. Choosing budgets, CPL/CAC limits, service areas, and the final launch word.
7. Calling leads and updating disposition, appointment, sale, revenue, and gross-profit data.

The agent should navigate to the exact screen and ask for only the smallest required human action.

---

## 4. Industry Adapter

Replace the roofing-specific conversion concept with the client's real conversion:

| Industry | Primary conversion flow | Primary event | Immediate customer delivery |
|---|---|---|---|
| Roofing/home services | Estimate or inspection request | `generate_lead` / Meta `Lead` | Estimate range + booking CTA |
| Chiropractic | New-patient appointment or exam offer | `generate_lead` / booked appointment | Appointment confirmation + intake instructions |
| SaaS/app | Demo request, trial signup, or activation | `generate_lead`, `sign_up`, or `start_trial` | Login/trial instructions + success milestone |
| Legal/professional services | Consultation request | `generate_lead` | Consultation confirmation + preparation checklist |
| Med spa/health | Consultation or approved offer | `generate_lead` / booked appointment | Appointment details + compliant expectations |
| Local retail/high-ticket | Quote, visit, or reservation | `generate_lead` | Quote/reservation details |

Regulated industries require a compliance pass before ads, emails, SMS, or public content. Avoid diagnoses, guarantees, protected-health-information leakage, prohibited targeting, before/after claims that violate policy, and unsupported outcomes.

The transferable offer doctrine is: sell the smallest valuable first step, not the entire service. The mechanism and promised customer delivery must be real. For roofing that may be an estimate; for chiropractic it may be a compliant booking or assessment; for an app it may be activation, a demo, or early access.

---

## 5. Clone Sequence — The Short Version

1. Duplicate this file and complete the Client Intake Block.
2. Create isolated client asset ownership and an Asset Registry.
3. Fix domain, DNS, mailbox authentication, and transactional sender.
4. Build/audit the branded funnel on the client's domain.
5. Normalize the provider payload and build the n8n intake workflow.
6. Connect CRM, Telegram, branded email, SMS, Meta CAPI, and GA4 Measurement Protocol.
7. Add dedupe, junk gate, repeat-lead handling, terminal-status checks, and error alerts.
8. Build paid campaigns paused and organic content queue unapproved.
9. Run the realistic end-to-end acceptance test.
10. Human approves voice, creative, budgets, billing, and LAUNCH.
11. Turn on only approved assets and verify delivery.
12. Daily heartbeat and weekly business scorecard monitor the system.

---

## 6. Definition of Done

The build is not done because a workflow is published or an ad exists. It is done when a new real lead can move from traffic to customer delivery and human response with verified receipts, exactly once, while failures surface automatically and business outcomes can be measured through revenue.

---

## 7. Four-Agent Fast Clone Mode

Use these four prompts when different agents are sharing the build. Paste the same completed Client Intake Block into every lane. The intake block is authoritative; agents never guess missing values or pass secrets through chat.

### Prompt A — Orchestrator / ChatGPT or Claude

```text
Act as the implementation orchestrator for the Tigre Client Lead Machine. Client Intake Block: [PASTE COMPLETED BLOCK]. Use CLIENT_LEAD_MACHINE_MASTER_PROMPT.md as the governing specification. Create the asset registry, phased plan, dependency map, human-only tap list, risk register, test receipt log, and launch checklist. Assign work to the Builder, Browser, and Code lanes without duplicating ownership. Reconcile their receipts. Do not mark any phase complete without its acceptance evidence. Never expose secret values, enable spend, delete records, or mix client assets.
```

### Prompt B — Builder / Claude or ChatGPT

```text
Build the application and automation lanes of the Tigre Client Lead Machine for this Client Intake Block: [PASTE COMPLETED BLOCK]. Implement the branded site/funnel, normalized CRM data contract, authenticated CRM API, production intake workflow, atomic lead claim, junk gate, repeat-lead handling, Meta CAPI, GA4 Measurement Protocol, Telegram alerts, branded transactional delivery, kill-switched follow-up, daily heartbeat, broken-pipe tripwire, call-cadence report, weekly money scoreboard, and approved-cadence content queue. Use secret references, never values. Keep paid campaigns paused. Return IDs, URLs, schemas, workflow state, and test receipts—not generic instructions.
```

### Prompt C — Browser Operator / Codex

```text
Complete the signed-in browser and platform lanes for this Client Intake Block: [PASTE COMPLETED BLOCK]. Follow CLIENT_LEAD_MACHINE_MASTER_PROMPT.md. Verify client-owned asset isolation; connect approved Meta Page/Instagram/ad account/dataset access; configure domain DNS and mail authentication without overwriting unrelated records; complete required OAuth and Zapier/provider bridges; build Meta and Google campaigns PAUSED with variable budgets and targeting; connect GA4/Search Console; and run the realistic end-to-end acceptance test. Navigate humans to the exact MFA, billing, legal, or publish approval screen when required. Never delete anything, never enable spend without LAUNCH, and restore every temporary filter.
```

### Prompt D — Code and Durability / Claude Code or Codex

```text
Create and maintain the durability repository named in this Client Intake Block: [PASTE COMPLETED BLOCK]. Commit only redacted configuration, architecture, schemas, workflow and asset IDs, setup/run/rollback SOPs, acceptance-test receipts with no customer PII, and CHANGELOG.md. Add automated checks for accidental secrets and PII before commit. Document the exact production version and known limitations after each build session. Never commit passwords, tokens, API secrets, cookies, raw lead exports, or private customer data.
```

### Conflict Rules

1. Client Intake Block values override examples and prior-client defaults.
2. The governing master prompt overrides agent convenience.
3. Existing client-owned assets are preserved; Tigre receives partner access rather than taking ownership when possible.
4. Budgets, cadence, casting, targeting, and compliance are per-client decisions—never hardcoded from Yeti.
5. A variable sheet stores secret names and owners, never raw secret values.
6. If two agents touch the same asset, the orchestrator assigns one writer and one reviewer before changes continue.
