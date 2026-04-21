#!/usr/bin/env python3
"""
Daily Summary Generator

Creates daily_summary.md. Jobs with a bundle folder already on disk (generated
by bundle_generator.py) get direct paths to the PDFs. Jobs without a bundle
get a manual-trigger hint (`make a Ruby CV for <company>`). Submitted jobs are
filtered out.
"""

import json
import os
import sys
from datetime import date
from pathlib import Path

try:
    from submit_log import submitted_links, today_count
except ImportError:
    def submitted_links():
        return set()
    def today_count():
        return 0


def find_bundle_folder(today: str, idx: int):
    base = Path(f"output/jobs_{today}")
    if not base.exists():
        return None
    prefix = f"job-{idx:03d}-"
    for sub in base.iterdir():
        if sub.is_dir() and sub.name.startswith(prefix):
            return sub
    return None


def run(relevant_file: str = None):
    today = date.today().isoformat()
    if not relevant_file:
        relevant_file = f"output/jobs_{today}_relevant.json"

    if not os.path.exists(relevant_file):
        print(f"Error: {relevant_file} not found.")
        sys.exit(1)

    with open(relevant_file, "r", encoding="utf-8") as f:
        all_jobs = json.load(f)

    submitted = submitted_links()
    jobs = [j for j in all_jobs if j.get("link") not in submitted]
    skipped = len(all_jobs) - len(jobs)

    jobs.sort(key=lambda j: j.get("analysis", {}).get("relevance_score", 0), reverse=True)
    todays_submits = today_count()

    # Pre-match bundles by rank
    with_bundle = []
    for i, job in enumerate(jobs, start=1):
        folder = find_bundle_folder(today, i)
        with_bundle.append((i, job, folder))

    auto_count = sum(1 for _, _, f in with_bundle if f is not None)

    lines = [
        f"# Daily Job Summary — {today}",
        f"**Ruby by Pocket CEO — Hong Kong**",
        f"**Relevant jobs:** {len(jobs)} open · {auto_count} bundles ready · "
        f"{skipped} already submitted · {todays_submits} submitted today",
        "",
        "> **HITL gate is SUBMIT.** Top-N bundles below already have branded PDFs.",
        "> Review, attach `ruby_cv.pdf` + `cover_letter.pdf`, fill from `easy_apply.md`, submit.",
        "> Lower-ranked jobs need a manual trigger: *\"make a Ruby CV for `<company>`\"*",
        "",
        "---",
        "",
        "## 🎯 Top — Bundles Ready",
        "",
    ]

    top_ready = [(i, j, f) for i, j, f in with_bundle if f is not None]
    if not top_ready:
        lines.append("_(no bundles generated — run `python run.py --bundles`)_\n")
    else:
        for i, job, folder in top_ready:
            score = job.get("analysis", {}).get("relevance_score", "?")
            easy = "⚡ Easy Apply" if job.get("easy_apply") else "form/email"
            lines.append(
                f"{i}. **{job['title']} @ {job['company']}** — Score: {score} — {easy}"
            )
            lines.append(f"   → [Open Job]({job.get('link', '#')})")
            lines.append(f"   → `{folder}/ruby_cv.pdf` · `{folder}/cover_letter.pdf` · `{folder}/easy_apply.md`")
        lines.append("")

    # Jobs without bundles
    no_bundle = [(i, j) for i, j, f in with_bundle if f is None]
    if no_bundle:
        lines += [
            "---",
            "",
            "## 🔧 Manual-Trigger Candidates",
            "",
            "Lower-ranked but still relevant. Trigger per job if you want the branded bundle:",
            "",
        ]
        for i, job in no_bundle[:10]:
            score = job.get("analysis", {}).get("relevance_score", "?")
            easy = "⚡ Easy Apply" if job.get("easy_apply") else "form/email"
            lines.append(
                f"{i}. **{job['title']} @ {job['company']}** — Score: {score} — {easy}"
            )
            lines.append(f"   → [Open Job]({job.get('link', '#')})")
            lines.append(f"   → To apply: `make a Ruby CV for {job['company']}`")
        lines.append("")

    lines += [
        "---",
        "",
        "## All Relevant Jobs",
        "",
        "| # | Score | Title | Company | Easy Apply | Bundle | Link |",
        "|---|-------|-------|---------|------------|--------|------|",
    ]

    for i, job, folder in with_bundle:
        score = job.get("analysis", {}).get("relevance_score", "?")
        easy = "✓" if job.get("easy_apply") else "—"
        bundle = "✓" if folder else "—"
        link = f"[Open]({job.get('link', '#')})" if job.get("link") else "—"
        lines.append(
            f"| {i} | {score} | {job['title']} | {job['company']} | {easy} | {bundle} | {link} |"
        )

    lines += [
        "",
        "---",
        "",
        "## After Submitting",
        "",
        "Log each manual submission so it drops out of tomorrow's summary:",
        "",
        "```bash",
        "python submit_log.py add <job-link> --by luka    # or --by varun",
        "python submit_log.py today                       # review today's submits",
        "```",
        "",
    ]

    output_path = f"output/daily_summary_{today}.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✓ Summary → {output_path}")
    print(f"  Open: {len(jobs)} · Bundles ready: {auto_count} · "
          f"Skipped: {skipped} · Submitted today: {todays_submits}")
    return output_path


if __name__ == "__main__":
    run()
