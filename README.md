# B2B Website Contact Scraper Benchmark (2026): 55-Site Blind Holdout Audit

Why do so many cold email campaigns built from scraped website lists suffer **8%–15% bounce rates** and burned domains within a week?

We ran a **strictly blind 55-website out-of-sample benchmark** across real US/CA SMBs (law firms, CPAs, dental groups, HVAC/construction), 6 ecommerce platforms (Shopify Plus, WooCommerce, BigCommerce, Magento, Squarespace, Wix), 6 non-English EU/APAC markets (`.de`, `.fr`, `.nl`, `.es`, `.it`, `.co.jp`), B2B SaaS (Webflow, Framer, HubSpot, WordPress, Next.js), industrial/hospitality sites, Cloudflare WAF sites, and dead domains.

- **Try 3 domains free right now:** [https://leads.tavonilo.com/?src=gh_bench_top](https://leads.tavonilo.com/?src=gh_bench_top)
- **Run the MX-verified Actor on Apify ($1/1K, $5 free monthly credits):** [Website Contact, Email, Tech Stack & AI Lead Enricher](https://leads.tavonilo.com/go/apify?src=gh_bench_top)

---

## Key Finding: ~20% of Emails From Legacy Scrapers Are Toxic Outreach Traps

Across 55 real-world websites, legacy regex-first contact scrapers extracted **145 total emails**, of which **28 (19.3%)** were unusable or domain-burning traps:
- Compliance & legal trap mailboxes (`privacy@`, `gdpr@`, `compliance@`, `legal@`, `arbitration-opt-out@`, `contact.dataprivacy@`)
- Third-party government/regulator addresses scraped off EU `/impressum` and `/terms` pages (`poststelle@bafin.de`, `service@berlin.ihk.de`, `commercial@namadr.com`)
- UI demo placeholders and build/telemetry strings (`delivered@resend.dev`, `ava@yahoo.com`, `sentry@wixpress.com`)

## 55-Site Blind Holdout Results (Holdout #1: 30 sites + Holdout #2: 25 sites)

| Metric (55 Real Websites) | MX-Verified Lead Enricher (512 MB) | Legacy #1 Contact Scraper (2048 MB) |
|---|---:|---:|
| Reachable Sites Enriched | **47 / 55 (85.5%)** | 47 / 55 (85.5%) |
| **Toxic / Compliance / Junk Email Rate** | **2.3%** (2 / 88) | **19.3%** (28 / 145) |
| **Live DNS MX + Mail Provider Coverage** | **47 / 55 (100% of reachable)** | 31 / 55 (66%) |
| Sites with E.164 Phone | **26 / 55 (47.3%)** | 27 / 55 (49.1%) |
| `contactPage` Discovered | **34 / 55** | 35 / 55 |
| Backend SaaS via DNS TXT (HubSpot, Salesforce, SES, Postmark, DocuSign) | **352 tags (included at $0)** | Not included in base run |
| AI ICP Fit Score + Peer Cold Email Openers | **100% success (optional +$0.002/site)** | Not available |
| Apify Platform Compute (30-site Holdout #1) | **$0.00567** (3x lower compute) | $0.0171 |

## Reproduce the Hygiene Audit Yourself

```bash
python evaluate_benchmark.py --csv data/benchmark_55_summary.csv
```

See [`data/benchmark_55_summary.csv`](./data/benchmark_55_summary.csv) for the full 55-domain breakdown across every industry bucket.

---

## Try It Live or Automate in n8n / Python

- **Live 3-domain free lookup (no login):** [https://leads.tavonilo.com/?src=gh_bench_bottom](https://leads.tavonilo.com/?src=gh_bench_bottom)
- **Full Apify Actor ($1/1K reachable, dead sites $0):** [Launch on Apify Store](https://leads.tavonilo.com/go/apify?src=gh_bench_bottom)
