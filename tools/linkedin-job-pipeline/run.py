#!/usr/bin/env python3
"""
Ruby Job Pipeline — Main Runner

Scrapes LinkedIn HK jobs via Apify. Scoring + bundle generation happen in the
Claude Code session (no API calls — uses your subscription) so the only
Python-side work is scrape + summary rendering + submit logging.

Usage:
  python run.py              # scrape jobs → output/jobs_YYYY-MM-DD.json
  python run.py --summary    # rebuild daily_summary from existing _relevant.json
  python run.py --file path/to/jobs.json
"""

import argparse
from datetime import date
from dotenv import load_dotenv
load_dotenv()


def main():
    parser = argparse.ArgumentParser(description="Ruby Job Pipeline — scrape step")
    parser.add_argument("--summary", action="store_true", help="Skip scrape, rebuild summary")
    parser.add_argument("--file", type=str, help="Use specific jobs JSON file")
    args = parser.parse_args()

    today = date.today().isoformat()
    jobs_file = args.file or f"output/jobs_{today}.json"
    relevant_file = jobs_file.replace(".json", "_relevant.json")

    print("=" * 60)
    print(f"  RUBY JOB PIPELINE — {today}")
    print(f"  Agent: Ruby by Pocket CEO (Hong Kong)")
    print("=" * 60 + "\n")

    if not args.summary:
        print("STEP 1: Scraping jobs (LinkedIn HK via Apify)...")
        from scraper import run as scrape
        scrape()
        print()

        print("=" * 60)
        print(f"  SCRAPE DONE → {jobs_file}")
        print()
        print("  Next: ask Claude in chat:")
        print("    \"score today's jobs and generate bundles for the top 5\"")
        print()
        print("  Claude will:")
        print("    1. Read jobs_YYYY-MM-DD.json")
        print("    2. Score each job against Ruby's capabilities")
        print("    3. Write jobs_YYYY-MM-DD_relevant.json")
        print("    4. For each top-N, write /tmp/copy-NNN.json + run bundle_writer.py")
        print("    5. Re-run `python run.py --summary`")
        print("=" * 60)
        return

    from summary_generator import run as summarize
    summary_path = summarize(relevant_file)
    print(f"\n→ Summary: {summary_path}")


if __name__ == "__main__":
    main()
