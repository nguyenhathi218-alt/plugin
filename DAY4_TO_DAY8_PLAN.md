# WebQuest AI Plugin Factory — Data-Verified Daily Plan (Day 4 → Day 8)

> Last updated: 2026-12-03  
> Rule: Run immediately after the daily `09:00` 2-pillar audit (3-platform indexing + affiliate clicks/sales). NEVER ship placeholder affiliate links; pause and ping the user only when passwords, CAPTCHAs, email verification codes, or sensitive payout/address fields are needed.

## Current Baseline (Days 1–3 Complete — 24 Active Plugins Live/In Review)
- **OpenAI Plugins (`platform.openai.com/plugins`, Org `Nguyen`)**: 24 active plugins (1 `Published`: `Handyman Bid & Quote Pro`; 23 `In review`; 24/24 `MCP: Configured`).
- **GLM / ZCode (`zai-org/zcode-plugins`)**: PR #373 (10), PR #375 (7), PR #378 (7) — all 3 `OPEN` and `✅ Internal validation passed`.
- **Grok Plugin Marketplace (`grok.com/marketplace/plugins`)**: `nguyenhathi218-alt/plugin` `main` has all 24 plugins (`e0f1073`); currently `0/24` indexed (in review).
- **Pending Earlier Affiliate Applications (auto-tracked in Gmail)**:
  - WordPress Hosting: **DreamHost**, **Hostinger**
  - Book Writing / KDP (3 plugins, `plan_book_kdp_specs`): **Shy Editor (Tolt)**, **Inkfluence AI (Tolt)**

## Priority Gate — Unified Affiliate Malls (Unlock First for Day 4–7)
1. **PartnerStack** (`$5` min payout, 90-day cookie) → unlocks **ElevenLabs**, **Kit (ConvertKit)**, **Surfer SEO**, **ActiveCampaign**, **GetResponse**.
2. **Impact** (`$10` min payout) → unlocks **Semrush** ($10 free-trial CPA + $50–$450 first sale, 120-day cookie), **Namecheap**, etc.
3. **Fast Standalone Additions**: **SiteGround** ($50–$100+ weekly no-minimum), **RackNerd** (high-converting VPS), **DataForSEO** (25% recurring recharges), **Beehiiv** (up to 60% for 12m).

## Verified Daily Queue (Ranked by Low Store Competition × High Real Brand Demand)

### Day 4 (Priority #1, S+): VPS & WordPress Hosting Sizing (`size_cloud_hosting`)
- **Market Validation**: ChatGPT `wordpress hosting` = 8 results (0 real WP hosting tools), `vps` dilutes at #2 (`NYC RSVPs`); Grok `hosting: 0, vps: 0, woocommerce: 0, ssl: 0`; ZCode = `0`.
- **Target Affiliates**: **Hostinger** / **DreamHost** (already applied) OR **SiteGround** / **Kinsta** / **RackNerd** / **DigitalOcean (CJ)** / **Namecheap (Impact/CJ)**.
- **Planned Plugins (4–5)**:
  1. `wp-hosting-advisor` — WordPress Hosting Sizing Advisor
  2. `woocommerce-speed-audit` — WooCommerce Hosting & Load Calc
  3. `wp-migration-checklist` — WP Migration & Downtime Planner
  4. `vps-ram-bandwidth-calc` — VPS RAM, vCPU & Bandwidth Sizer
  5. `domain-ssl-renewal-plan` — Domain, DNS & SSL Cost Planner

### Day 5 (Priority #2, S): Audiobook & Voiceover Production Math (`estimate_tts_production`)
- **Market Validation**: ChatGPT `audiobook` = 13 results (0 dedicated audiobook tools in top 5), `voiceover` dilutes after #2; Grok `audiobook: 0, voiceover: 0, podcast: 0`; ZCode = `0`.
- **Target Affiliate**: **ElevenLabs** (30–33M visits/mo, $600M ARR; up to 22% for 12m via **PartnerStack**).
- **Planned Plugins (3–4)**:
  1. `audiobook-production-calc` — Audiobook Length & ACX Budget
  2. `ai-voiceover-credit-calc` — AI Voiceover Char & Credit Calc
  3. `podcast-ad-read-timer` — Podcast Ad-Read & Script Timer
- *(Note: If **Shy Editor** or **Inkfluence AI** is approved by then, also ship the 3 Book Writing / KDP plugins using `plan_book_kdp_specs` alongside Day 5!)*

### Day 6 (Priority #3, A+): Technical SEO Audits (`audit_seo_onpage` — avoid broad `seo`)
- **Market Validation**: Avoid broad `seo` (45 crowded); ChatGPT `sitemap` has 0 dedicated sitemap/robots auditors in top 5, `semrush` = 3; Grok SEO total = 4 (`sitemap: 0, robots: 0, surfer: 0`); ZCode = `0`.
- **Target Affiliates**: **Semrush** (43–48M visits/mo; $10 trial + $50–$450 sale via **Impact**), **Surfer SEO** (75–125% first month via **PartnerStack**), **DataForSEO** (25% recurring recharges).
- **Planned Plugins (4)**:
  1. `serp-title-pixel-check` — SERP Title & Meta Pixel Audit
  2. `robots-sitemap-validator` — Robots.txt & Sitemap QA Check
  3. `seo-internal-link-audit` — Internal Link & Anchor Audit
  4. `seo-crawl-budget-calc` — Crawl Budget & API Cost Calc

### Day 7 (Priority #4, A): Newsletter Monetization & Email Deliverability (`audit_email_campaign` — avoid broad `email marketing`)
- **Market Validation**: Avoid broad `email marketing` (46 ESP senders); ChatGPT `newsletter` dilutes at #2, `deliverability` has only 2–3 real tools; Grok `dmarc: 0, dkim: 0, convertkit: 0, newsletter: 1`; ZCode = `0`.
- **Target Affiliates**: **Kit (ConvertKit)** (50% yr1 + 10% lifetime via **PartnerStack**), **Beehiiv** (up to 60% / 12m), **MailerLite** (30% lifetime), **ActiveCampaign** (30% / 12m via **PartnerStack**).
- **Planned Plugins (4)**:
  1. `newsletter-sponsor-calc` — Newsletter Sponsor CPM & Rate
  2. `email-dmarc-spf-audit` — SPF, DKIM & DMARC Record QA
  3. `email-spam-subject-qa` — Subject Line Spam & Length QA
  4. `newsletter-ltv-churn-calc` — Subscriber Churn & LTV Calc

### Day 8 (Optional Light Test, B+): Cron & Webhook Utilities (`validate_automation_ops`)
- **Market Validation**: Avoid broad `automation` (43); ChatGPT `cron` = 15 (2 real tools), `webhook` = 25 (2 real tools); Grok `cron: 1, webhook: 1`.
- **Target Affiliate**: **Make.com** (5–5.5M visits/mo; 35% for 12m via Wise).
- **Planned Plugins (3)**:
  1. `cron-schedule-validator` — Cron Expression & Run Preview
  2. `webhook-payload-mapper` — Webhook JSON Schema & Retry QA
  3. `automation-roi-ops-calc` — Workflow Ops & ROI Calculator

### Permanently Dropped (Crowded / Low ROI)
- ❌ **CRM / HubSpot** (Grok 29, ChatGPT 43 + official HubSpot dominance)
- ❌ **Website Builders (Wix / Elementor)** (Crowded + $200–$300 payout threshold)

## Mandatory Compliance Checklist for Every New Batch
- `CHATGPT_DEVELOPER_NAME="Yan Li"` (matches OpenAI Org `Nguyen` verified identity — Guideline 2.1).
- Update `~/coding/webquest/content/pages/privacy-policy.mdx` with explicit input fields, 0-second retention, and zero third-party sharing for every new MCP tool (Guideline 4.1).
- Keep `?source=chatgpt` returning clean non-commerce `documentation.guideUrl` (`https://webquest.site/plugins/<slug>`) while Grok/ZCode/WebQuest landing pages carry real disclosed affiliate links (Guidelines 5.1–5.2).
- Category `"Productivity"`, 5 positive tests + 3 negative tests, `readOnlyHint: true`, live MP4 walkthrough video in `public/demos/*.mp4`.
- Ship across all 3 platforms: OpenAI Plugins (`MCP: Configured` + `In review`), Grok (`nguyenhathi218-alt/plugin` `main`), and GLM/ZCode (`zai-org/zcode-plugins` PR passing `scripts/validate.py`).
