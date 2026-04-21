#!/usr/bin/env python3
"""
Job Scraper — LinkedIn HK via Apify
No login required, no bot detection issues.
Output: output/jobs_YYYY-MM-DD.json
"""

import json
import os
import time
from datetime import date
from urllib.parse import quote

import requests
from dotenv import load_dotenv
load_dotenv()

# --- Config ---
APIFY_TOKEN = os.environ.get("APIFY_API_TOKEN") or os.environ.get("APIFY_TOKEN", "")
ACTOR_ID = "curious_coder~linkedin-jobs-scraper"

SEARCH_QUERIES = [
    "receptionist",
    "admin assistant",
    "administrative assistant",
    "data entry",
    "customer service",
    "front desk",
    "office administrator",
    "secretary",
    "customer support clerk",
]

LOCATION = "Hong Kong"
MAX_JOBS_PER_QUERY = 15
OUTPUT_FILE = f"output/jobs_{date.today().isoformat()}.json"


def build_search_url(query: str) -> str:
    return f"https://www.linkedin.com/jobs/search/?keywords={quote(query)}&location={quote(LOCATION)}"


def run_apify_actor(query: str) -> list[dict]:
    """Trigger Apify LinkedIn Jobs Scraper and wait for result"""
    if not APIFY_TOKEN:
        raise ValueError("APIFY_API_TOKEN not set. Add to .env: APIFY_API_TOKEN=apify_api_...")

    print(f"  → Scraping: '{query}' in {LOCATION}")

    headers = {"Authorization": f"Bearer {APIFY_TOKEN}", "Content-Type": "application/json"}

    # Start actor run. Actor schema: urls[] (required), count (>=10), scrapeCompany.
    start_url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/runs"
    payload = {
        "urls": [build_search_url(query)],
        "count": max(MAX_JOBS_PER_QUERY, 10),
        "scrapeCompany": False,
        "minDelay": 2,
        "maxDelay": 5,
    }

    resp = requests.post(start_url, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    run_id = resp.json()["data"]["id"]

    # Poll until finished
    status_url = f"https://api.apify.com/v2/actor-runs/{run_id}"
    for attempt in range(30):  # max 5 minutes
        time.sleep(10)
        status_resp = requests.get(status_url, headers=headers, timeout=15)
        status = status_resp.json()["data"]["status"]
        if status == "SUCCEEDED":
            break
        elif status in ("FAILED", "ABORTED", "TIMED-OUT"):
            print(f"    ✗ Actor {status}")
            return []
        print(f"    ... waiting ({attempt+1}/30, status: {status})")

    # Fetch results
    dataset_id = status_resp.json()["data"]["defaultDatasetId"]
    results_url = f"https://api.apify.com/v2/datasets/{dataset_id}/items"
    results_resp = requests.get(results_url, headers=headers, timeout=30)
    items = results_resp.json()

    # Normalize to our schema
    jobs = []
    for item in items:
        description = item.get("descriptionText") or item.get("descriptionHtml", "")
        jobs.append({
            "source": "linkedin",
            "title": item.get("title", ""),
            "company": item.get("companyName", ""),
            "location": item.get("location", LOCATION),
            "link": item.get("link", ""),
            "easy_apply": item.get("applyMethod") == "EasyApply",
            "apply_url": item.get("applyUrl", ""),
            "keyword": query,
            "description": description[:3000],
            "posted_at": item.get("postedAt", ""),
            "seniority": item.get("seniorityLevel", ""),
            "employment_type": item.get("employmentType", ""),
        })

    print(f"    ✓ {len(jobs)} jobs found")
    return jobs


def is_hk_location(loc: str) -> bool:
    """Accept only explicit Hong Kong locations. Drop Shenzhen/Macau/Remote/empty."""
    if not loc:
        return False
    loc_lower = loc.lower()
    if "hong kong" in loc_lower or "hk sar" in loc_lower:
        return True
    return False


def run(queries: list[str] = None):
    os.makedirs("output", exist_ok=True)

    queries = queries or SEARCH_QUERIES
    all_jobs = []
    seen = set()
    dropped_non_hk = 0

    for query in queries:
        try:
            jobs = run_apify_actor(query)
            for job in jobs:
                if not is_hk_location(job.get("location", "")):
                    dropped_non_hk += 1
                    continue
                key = f"{job['title'].lower()}_{job['company'].lower()}"
                if key not in seen and job["title"] and job["company"]:
                    seen.add(key)
                    all_jobs.append(job)
        except Exception as e:
            print(f"  ✗ Error for '{query}': {e}")

    # Save
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_jobs, f, ensure_ascii=False, indent=2)

    print(f"\n✓ {len(all_jobs)} unique HK jobs saved → {OUTPUT_FILE}")
    if dropped_non_hk:
        print(f"  (dropped {dropped_non_hk} non-HK / remote / empty-location jobs)")
    return all_jobs


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="LinkedIn HK Job Scraper (Apify)")
    parser.add_argument(
        "--query",
        action="append",
        help="Override SEARCH_QUERIES (repeatable). E.g. --query receptionist. "
             "Use for dry-runs before burning credits on all 9 keywords.",
    )
    args = parser.parse_args()
    run(queries=args.query)
