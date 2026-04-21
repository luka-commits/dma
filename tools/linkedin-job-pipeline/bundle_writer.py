#!/usr/bin/env python3
"""
Bundle Writer — pure template-filler. NO LLM calls.

Input: a `copy.json` file produced by Claude (in-session) plus a job row from
`jobs_YYYY-MM-DD_relevant.json`. Output: branded PDF bundle in
`output/jobs_YYYY-MM-DD/job-NNN-<slug>/`.

Responsibilities:
  1. extract_brand on the company website (logo + palette)
  2. Copy Ruby portrait
  3. Fill skill's cv.html + cover_letter.html + easy_apply.md templates
  4. Render HTML → PDF via skill's render.py

Usage:
  python bundle_writer.py --jobs output/jobs_2026-04-20_relevant.json \\
                          --copy /tmp/copy-001.json \\
                          --index 3

Where `--index 3` is the job's position in the relevant list (1-based, also
used for the `job-NNN-` folder prefix).

copy.json schema (Claude-produced):
{
  "company_name": "...",
  "company_name_short": "...",
  "company_website": "https://...",
  "hook_paragraph": "<p>...</p>",
  "task_1_name": "...", "task_1_desc": "...",
  "task_2_name": "...", "task_2_desc": "...",
  "task_3_name": "...", "task_3_desc": "...",
  "profile_second_paragraph": "<p>...</p>",
  "fit_table_rows": "<tr>...</tr>",
  "additional_info": "...",
  "submit_method": "LinkedIn Easy Apply | Company career portal | Email to HR"
}
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

SKILL_DIR = Path.home() / ".claude" / "skills" / "ruby-application"
TEMPLATES_DIR = SKILL_DIR / "templates"
LIB_DIR = SKILL_DIR / "lib"
PORTRAIT = SKILL_DIR / "assets" / "ruby-portrait.png"

DEFAULT_CAL_URL = "https://cal.com/pocket-ceo/intro"
DEFAULT_CAL_URL_DISPLAY = "cal.com/pocket-ceo/intro"
DEFAULT_CONTACT_EMAIL = "hello@pocketceo.ai"

FALLBACK_PALETTE = {"primary": "#2a2a2a", "accent": "#555555", "light": "#f0f0f0"}


def slugify(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return s[:50] or "job"


def extract_brand(url: str, out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(
            ["python3", str(LIB_DIR / "extract_brand.py"),
             "--url", url, "--out-dir", str(out_dir)],
            check=True, timeout=30, capture_output=True, text=True,
        )
    except Exception as e:
        print(f"    ! brand extraction failed ({e.__class__.__name__}) — using fallback palette")
    brand_json = out_dir / "brand.json"
    if brand_json.exists():
        return json.loads(brand_json.read_text())
    return {**FALLBACK_PALETTE, "fallback": True}


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        ["python3", str(LIB_DIR / "render.py"),
         "--html", str(html_path), "--pdf", str(pdf_path)],
        check=True, timeout=90,
    )


def fill(template: str, values: dict) -> str:
    out = template
    for k, v in values.items():
        out = out.replace("{{" + k + "}}", str(v))
    return out


def build(job: dict, copy: dict, base_dir: Path, idx: int) -> Path:
    short = copy.get("company_name_short") or job.get("company", "company")
    first_word = (job.get("title") or "role").split()[0]
    slug = slugify(f"{short}-{first_word}")
    folder = base_dir / f"job-{idx:03d}-{slug}"
    folder.mkdir(parents=True, exist_ok=True)
    assets_dir = folder / "assets"
    assets_dir.mkdir(exist_ok=True)

    (folder / "copy.json").write_text(json.dumps(copy, indent=2, ensure_ascii=False))

    website = copy.get("company_website") or copy.get("company_website_guess") or ""
    brand = extract_brand(website, assets_dir) if website.startswith("http") else {**FALLBACK_PALETTE, "fallback": True}

    if PORTRAIT.exists():
        shutil.copy(PORTRAIT, assets_dir / "ruby-portrait.png")

    today = date.today()
    values = {
        "COMPANY_NAME": copy.get("company_name", job.get("company", "")),
        "COMPANY_NAME_SHORT": copy.get("company_name_short", job.get("company", "")),
        "ROLE_TITLE": job.get("title", ""),
        "COLOR_PRIMARY": brand.get("primary", FALLBACK_PALETTE["primary"]),
        "COLOR_ACCENT": brand.get("accent", FALLBACK_PALETTE["accent"]),
        "COLOR_LIGHT": brand.get("light", FALLBACK_PALETTE["light"]),
        "DATE_LONG": today.strftime("%d %B %Y"),
        "DATE_SHORT": today.strftime("%B %Y"),
        "HOOK_PARAGRAPH": copy.get("hook_paragraph", ""),
        "TASK_1_NAME": copy.get("task_1_name", ""),
        "TASK_1_DESC": copy.get("task_1_desc", ""),
        "TASK_2_NAME": copy.get("task_2_name", ""),
        "TASK_2_DESC": copy.get("task_2_desc", ""),
        "TASK_3_NAME": copy.get("task_3_name", ""),
        "TASK_3_DESC": copy.get("task_3_desc", ""),
        "PROFILE_SECOND_PARAGRAPH": copy.get("profile_second_paragraph", ""),
        "FIT_TABLE_ROWS": copy.get("fit_table_rows", ""),
        "ADDITIONAL_INFO": copy.get("additional_info", ""),
        "SUBMIT_METHOD": copy.get("submit_method", "Manual submit"),
        "JOB_URL": job.get("link", ""),
        "SUBMITTER": "luka",
        "CAL_URL": DEFAULT_CAL_URL,
        "CAL_URL_DISPLAY": DEFAULT_CAL_URL_DISPLAY,
        "CONTACT_EMAIL": DEFAULT_CONTACT_EMAIL,
    }

    for tmpl_name, out_name in [
        ("cv.html", "ruby_cv.html"),
        ("cover_letter.html", "cover_letter.html"),
        ("easy_apply.md", "easy_apply.md"),
    ]:
        src = (TEMPLATES_DIR / tmpl_name).read_text()
        (folder / out_name).write_text(fill(src, values))

    render_pdf(folder / "ruby_cv.html", folder / "ruby_cv.pdf")
    render_pdf(folder / "cover_letter.html", folder / "cover_letter.pdf")

    return folder


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", required=True, help="Path to jobs_YYYY-MM-DD_relevant.json")
    ap.add_argument("--copy", required=True, help="Path to copy.json (Claude-produced)")
    ap.add_argument("--index", type=int, required=True, help="Job index in jobs file (1-based)")
    args = ap.parse_args()

    jobs_path = Path(args.jobs)
    copy_path = Path(args.copy)
    if not jobs_path.exists():
        print(f"! jobs file not found: {jobs_path}")
        return 1
    if not copy_path.exists():
        print(f"! copy file not found: {copy_path}")
        return 1

    all_jobs = json.loads(jobs_path.read_text())
    if args.index < 1 or args.index > len(all_jobs):
        print(f"! index {args.index} out of range (1..{len(all_jobs)})")
        return 1

    job = all_jobs[args.index - 1]
    copy = json.loads(copy_path.read_text())

    today = date.today().isoformat()
    base_dir = Path(f"output/jobs_{today}")
    base_dir.mkdir(parents=True, exist_ok=True)

    print(f"Building bundle for #{args.index}: {job['title']} @ {job['company']}")
    folder = build(job, copy, base_dir, args.index)
    print(f"  ✓ {folder}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
