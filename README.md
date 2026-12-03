# Startup Funding, YC Founders & B2B Lead Gen — n8n Workflows, MCP & Sample Datasets

Production-ready **n8n workflow templates**, **real sample datasets (CSV/JSON)**, **Claude/Cursor MCP configs**, and **zero-browser Node.js / Python scripts** for automated B2B lead generation and buying-signal monitoring.

Built as a lightweight, transparent pay-as-you-go alternative to $500/mo Crunchbase / ZoomInfo / Clearbit seats — using direct official APIs, SEC XML filings, DNS X-Ray, and structured indexes (no brittle headless browsers, no residential proxies).

---

## What's Included

| Resource | File | What It Does |
| :--- | :--- | :--- |
| **n8n Workflow #1** | [`workflows/01-daily-sec-form-d-funded-startups-to-sheets.json`](./workflows/01-daily-sec-form-d-funded-startups-to-sheets.json) | Runs **daily at 8 AM** (4-day rolling overlap, `maxFilings: 200`) → pulls newly filed US **SEC Form D** equity raises → strips out VC/hedge funds (`excludeFunds: true`) → deduplicates by `accessionNumber`, scores & sorts by `totalAmountSold`, and upserts to **Google Sheets** |
| **n8n Workflow #2** | [`workflows/02-yc-founders-to-enriched-b2b-leads.json`](./workflows/02-yc-founders-to-enriched-b2b-leads.json) | Pulls active, hiring **Y Combinator** startups + **founder LinkedIn/X** → enriches company domains (DNS MX/TXT, 65+ tech stack tools, categorized emails, ATS) → exports merged rows to **Google Sheets** |
| **n8n Workflow #3** | [`workflows/03-tech-hiring-signal-monitor-slack.json`](./workflows/03-tech-hiring-signal-monitor-slack.json) | Monitors target accounts on **Greenhouse / Ashby / Lever** + EU/US tech startups on **Welcome to the Jungle** → deduplicates cross-run and posts full chunked hiring buying-signal digests (15 roles/message, zero dropped links) to **Slack** |
| **AI Agent / MCP** | [`mcp/claude-cursor-mcp.json`](./mcp/claude-cursor-mcp.json) | Drop-in MCP config for **Claude Desktop / Cursor** to query live SEC Form D raises, YC founders, domain tech stacks, and hiring boards directly inside your AI agent |
| **Sample Datasets** | [`samples/`](./samples/) | Real CSV & JSON exports generated from live runs (15 newly funded US tech startups from SEC Form D, 15 hiring YC AI startups with founders, 8 enriched SaaS domains) |
| **Quickstart Code** | [`scripts/sec-funding-quickstart.mjs`](./scripts/sec-funding-quickstart.mjs) · [`scripts/yc-enrich-pipeline.py`](./scripts/yc-enrich-pipeline.py) | Minimal Node.js (zero dependencies) & Python scripts calling the synchronous API endpoints |

---

## Why Use SEC Form D + Direct APIs Instead of Legacy Lead Databases?

1. **Beat Crunchbase by days or weeks**: US startups must file **Form D** with the SEC within 15 days of their first equity sale — often long before press releases hit Crunchbase or TechCrunch.
2. **Exclude VC / PE fund noise automatically**: Raw SEC Form D feeds are ~70% pooled investment funds. Setting `excludeFunds: true` parses each filing's `primary_doc.xml` and keeps only **operating startups**.
3. **DNS X-Ray works even behind Cloudflare**: Domain enrichment queries DNS `MX` + `TXT` records alongside `/contact`, `/pricing`, and `/careers` — identifying Google Workspace / Microsoft 365 and DNS-verified SaaS tools (HubSpot, Stripe, Salesforce, Linear, Notion, Amazon SES, etc.) even if a website blocks HTTP crawlers.
4. **Transparent pay-per-result pricing**: All underlying Actors run on Apify's Pay-Per-Event model ($0.90–$2.50 per 1,000 records, **$0 start fee**). Apify's free account includes $5/month in platform credit — enough to pull **2,000+ funded startups or enriched companies every month for free**.

---

## Live Sample Data Preview (Included in [`samples/`](./samples/))

### 1. Newly Funded US Operating Tech Startups (SEC Form D, VC Funds Excluded)
Full dataset: [`samples/sec_form_d_operating_startups_sample.csv`](./samples/sec_form_d_operating_startups_sample.csv) · [`.json`](./samples/sec_form_d_operating_startups_sample.json)

| Filing Date | Company (`entityName`) | State | Offering (USD) | Sold (USD) | Key Executives |
| :--- | :--- | :---: | :---: | :---: | :--- |
| 2026-12-02 | **Critical AI Research, Inc.** | IN | $12,040,478 | $12,040,478 | Alex Levinson, Daniel Borges |
| 2026-12-02 | **PooPoof, Inc.** | CT | $1,000,000 | $505,000 | Geneva Joi Hinkson, Isabella Milan Hinkson |
| 2026-12-02 | **GUDO INC.** | AL | $1,000,000 | $100,000 | Chase Morrow, Mike Mullen |
| 2026-12-02 | **Aethera House, Inc.** | TX | $870,000 | $870,000 | Gregory Brooks |
| 2026-12-02 | **AeroPerch Inc.** | TN | $500,000 | $40,000 | Jacob Callen Weber, Joseph Edward Martingale |

### 2. Active Hiring YC Startups + Founder LinkedIn Profiles
Full dataset: [`samples/yc_companies_founders_sample.csv`](./samples/yc_companies_founders_sample.csv) · [`.json`](./samples/yc_companies_founders_sample.json)

| Startup | Batch | Team | Founders | Website |
| :--- | :---: | :---: | :--- | :--- |
| **AiPrise** | Summer 2022 | 65 | Chaitanya Sarda, Rushabh Shah | https://aiprise.com/ |
| **AIVideo.com** | Summer 2023 | 12 | Justin Harvey, Eduardo Faraday | https://aivideo.com |
| **AirMyne** | Winter 2022 | 11 | Mark Cyffka, Sudip Mukhopadhyay | http://www.airmyne.com |
| **Airgoods** | Summer 2023 | 10 | Aaron Farr, Paolo Carroll | https://airgoods.com/ |
| **Airhart Aeronautics** | Summer 2022 | 9 | Nikita Ermoshkin | https://www.airhartaero.com/ |

### 3. B2B Domain Enrichment (DNS X-Ray + 65+ Tech Stack Fingerprints)
Full dataset: [`samples/b2b_domain_enrichment_sample.csv`](./samples/b2b_domain_enrichment_sample.csv) · [`.json`](./samples/b2b_domain_enrichment_sample.json)

| Domain | Email Provider (MX) | Detected Tech & DNS-Verified SaaS Tools |
| :--- | :--- | :--- |
| `raycast.com` | Google Workspace | Next.js, OpenAI, Stripe, Tailwind CSS, Apple Business |
| `resend.com` | Google Workspace | Linear, Next.js, Notion, PostHog, Apple Business |
| `posthog.com` | Google Workspace | HubSpot, Mailchimp, Amazon SES, Gatsby, Google Workspace |
| `vercel.com` | Google Workspace | Next.js, OpenAI, Amazon SES, DocuSign, Microsoft 365 |
| `stripe.com` | Google Workspace | Atlassian / Jira, DocuSign, Linear, Microsoft 365 |

---

## Quick Setup (n8n — 2 Minutes)

All 3 workflows use n8n's built-in **HTTP Request** node — **no community node installation required**.

1. Download any `.json` file from [`workflows/`](./workflows/).
2. In n8n, open a new workflow → click the **⋯** menu → **Import from File**.
3. Get a free Apify API Token from [Apify Console → Settings → Integrations](https://console.apify.com/settings/integrations) (free tier includes $5/month credit).
4. Set `APIFY_API_TOKEN` as an n8n environment variable (or paste it into the `token` query parameter in the HTTP Request node).
5. Connect your Google Sheets or Slack credential and click **Test Workflow**.

---

## Use with Claude Desktop / Cursor (MCP)

Copy [`mcp/claude-cursor-mcp.json`](./mcp/claude-cursor-mcp.json) into your Claude Desktop or Cursor MCP settings and replace `YOUR_APIFY_API_TOKEN`:

```json
{
  "mcpServers": {
    "apify-b2b-lead-gen": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "kidmankin/sec-edgar-funding-scraper,kidmankin/ycombinator-companies-scraper,kidmankin/b2b-company-enrichment-scraper,kidmankin/welcome-to-the-jungle-jobs-scraper,kidmankin/ats-jobs-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

Then ask your AI assistant directly:
> *"Find US technology startups that filed SEC Form D for over $2M in the past 7 days (excluding VC funds), and summarize their executives and offering size."*

---

## Underlying Apify Actors Used in These Templates

Every Actor below is pure HTTP / official API / DNS — runs on 128–512 MB RAM in 2–4 seconds with **$0 start fee**:

| Actor | Category | Transparent Pricing (PPE) | Best For |
| :--- | :--- | :---: | :--- |
| [**SEC EDGAR Form D Funding Scraper**](https://apify.com/kidmankin/sec-edgar-funding-scraper) | Finance / Leads | **$2.00 / 1K filings** | Catching newly funded US startups before Crunchbase (`excludeFunds: true`) |
| [**B2B Company & Domain Enrichment**](https://apify.com/kidmankin/b2b-company-enrichment-scraper) | Lead Gen / B2B | **$2.50 / 1K domains** | DNS X-Ray (MX/TXT), 65+ tech stack fingerprints, categorized emails & ATS signals |
| [**Y Combinator Companies & Founders**](https://apify.com/kidmankin/ycombinator-companies-scraper) | Lead Gen / VC | **$1.50 / 1K companies** | Filtering 6,400+ YC startups + one-click founder LinkedIn/X enrichment |
| [**Welcome to the Jungle Jobs Scraper**](https://apify.com/kidmankin/welcome-to-the-jungle-jobs-scraper) | Jobs / Recruiting | **$1.20 / 1K jobs** | EU & US tech job market search with salary ranges, remote policy & company size |
| [**Greenhouse, Ashby & Lever ATS Jobs**](https://apify.com/kidmankin/ats-jobs-scraper) | Jobs / Signals | **$0.90 / 1K jobs** | Monitoring target enterprise career boards with a unified schema |

---

## Run via CLI / Scripts (Zero Setup)

```bash
# Node.js (18+, zero npm dependencies)
export APIFY_API_TOKEN="apify_api_xxx"
node scripts/sec-funding-quickstart.mjs

# Python (requires `pip install requests`)
python scripts/yc-enrich-pipeline.py
```

---

## License

MIT — free to fork, customize, and embed into internal sales ops, agency pipelines, or client deliverables.
