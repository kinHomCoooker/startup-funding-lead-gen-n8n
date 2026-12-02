"""
Quickstart: Pull active, hiring Y Combinator AI startups + Founder LinkedIn URLs,
then enrich their domains with DNS X-Ray (email provider + SaaS stack) and business emails.

Usage:
    pip install requests
    export APIFY_API_TOKEN="apify_api_xxx"
    python scripts/yc-enrich-pipeline.py
"""

import os
import sys
from urllib.parse import urlparse
import requests

TOKEN = os.getenv("APIFY_API_TOKEN")
if not TOKEN:
    print("Missing APIFY_API_TOKEN. Get a free token ($5/mo credit) at https://console.apify.com/settings/integrations")
    sys.exit(1)

BASE = "https://api.apify.com/v2/acts"


def run_actor(actor_id: str, payload: dict) -> list[dict]:
    url = f"{BASE}/{actor_id}/run-sync-get-dataset-items"
    resp = requests.post(url, params={"token": TOKEN}, json=payload, timeout=180)
    resp.raise_for_status()
    return resp.json()


def main():
    print("1/2 Fetching active hiring YC AI startups with founder LinkedIn profiles...")
    yc_companies = run_actor(
        "kidmankin~ycombinator-companies-scraper",
        {
            "queries": ["AI"],
            "statuses": ["Active"],
            "hiringOnly": True,
            "includeFounders": True,
            "maxCompanies": 10,
        },
    )

    domains = []
    for c in yc_companies:
        site = c.get("website") or ""
        if not site:
            continue
        host = urlparse(site if site.startswith("http") else f"https://{site}").hostname or ""
        host = host.lower().removeprefix("www.")
        if host and host not in domains:
            domains.append(host)

    print(f"2/2 Enriching {len(domains)} company domains (DNS X-Ray + tech stack + emails)...")
    enriched = run_actor(
        "kidmankin~b2b-company-enrichment-scraper",
        {
            "domains": domains,
            "includeSubpages": True,
            "maxPagesPerDomain": 3,
            "includeDns": True,
        },
    )
    enrich_map = {e.get("domain", "").lower(): e for e in enriched}

    print("\n=== Enriched YC Founder Leads ===")
    for c in yc_companies:
        site = c.get("website") or ""
        host = (urlparse(site if site.startswith("http") else f"https://{site}").hostname or "").lower().removeprefix("www.")
        en = enrich_map.get(host, {})
        founders = ", ".join(c.get("founderNames") or []) or "N/A"
        stack = ", ".join((en.get("techStack") or [])[:5]) or "N/A"
        print(
            f"- {c.get('name')} ({c.get('batch')}) | Founders: {founders} | "
            f"Mail: {en.get('emailProvider') or 'Unknown'} | Stack: {stack}"
        )


if __name__ == "__main__":
    main()
