#!/usr/bin/env python3
"""
Submit Log — track manual LinkedIn Easy Apply submissions.

Usage:
  python submit_log.py add <job-link> --by varun       # mark submitted
  python submit_log.py list                             # show all
  python submit_log.py today                            # show today's submissions
  python submit_log.py note <job-link> <response-text>  # add response note

Output: output/submitted_jobs.json (append-only).
"""

import argparse
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

LOG_PATH = Path("output/submitted_jobs.json")
HKT = timezone(timedelta(hours=8))


def load() -> dict:
    if not LOG_PATH.exists():
        return {"jobs": []}
    with LOG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def save(data: dict):
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add(link: str, by: str):
    data = load()
    for entry in data["jobs"]:
        if entry["link"] == link:
            print(f"✗ Already logged: {link}")
            print(f"  submitted_at: {entry['submitted_at']}, by: {entry['submitted_by']}")
            sys.exit(1)
    data["jobs"].append({
        "link": link,
        "submitted_at": datetime.now(HKT).isoformat(timespec="seconds"),
        "submitted_by": by,
        "response": None,
    })
    save(data)
    print(f"✓ Logged — {by} submitted {link}")
    today_count = sum(1 for e in data["jobs"] if e["submitted_at"].startswith(datetime.now(HKT).date().isoformat()))
    print(f"  Submitted today: {today_count}")


def list_all():
    data = load()
    if not data["jobs"]:
        print("(no submissions logged)")
        return
    for entry in data["jobs"]:
        marker = "●" if entry.get("response") else "○"
        print(f"{marker} [{entry['submitted_at']}] {entry['submitted_by']} — {entry['link']}")
        if entry.get("response"):
            print(f"    ↳ {entry['response']}")


def today():
    data = load()
    today_str = datetime.now(HKT).date().isoformat()
    entries = [e for e in data["jobs"] if e["submitted_at"].startswith(today_str)]
    if not entries:
        print(f"(no submissions on {today_str})")
        return
    print(f"Submissions on {today_str} (HKT): {len(entries)}")
    for entry in entries:
        print(f"  • {entry['submitted_by']} — {entry['link']}")


def note(link: str, response: str):
    data = load()
    for entry in data["jobs"]:
        if entry["link"] == link:
            entry["response"] = response
            save(data)
            print(f"✓ Note added for {link}")
            return
    print(f"✗ Not found: {link}")
    sys.exit(1)


def submitted_links() -> set:
    """Used by summary_generator to dedupe."""
    return {e["link"] for e in load()["jobs"]}


def today_count() -> int:
    today_str = datetime.now(HKT).date().isoformat()
    return sum(1 for e in load()["jobs"] if e["submitted_at"].startswith(today_str))


def main():
    parser = argparse.ArgumentParser(description="Manual submission log")
    sub = parser.add_subparsers(dest="cmd")

    p_add = sub.add_parser("add", help="Mark a job as submitted")
    p_add.add_argument("link")
    p_add.add_argument("--by", required=True, choices=["luka", "varun"])

    sub.add_parser("list", help="List all submissions")
    sub.add_parser("today", help="Show today's submissions")

    p_note = sub.add_parser("note", help="Add response note to a submission")
    p_note.add_argument("link")
    p_note.add_argument("response")

    args = parser.parse_args()

    if args.cmd == "add":
        add(args.link, args.by)
    elif args.cmd == "list":
        list_all()
    elif args.cmd == "today":
        today()
    elif args.cmd == "note":
        note(args.link, args.response)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
