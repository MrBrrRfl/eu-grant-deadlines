#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blocking check for this repository's exported data (data/*.json).

Standard library only, no dependency on anything outside this repository:
it works from a checkout that contains nothing but this folder.

What it checks:

1. Schema sanity: every row of every data file has a non-empty source_url
   pointing at an official European Commission host, and changes.json rows
   have a valid ISO date.
2. Free/paid boundary (deadlines.json only): the paid digest sells
   eligibility analysis, consortium requirements and cross-call comparison.
   This export carries only scheduling facts (code, title, programme,
   deadline, status, verification date, official source link), so a fixed
   pattern of paid-content terms must find nothing here. changes.json is
   EXEMPT from this specific check: it mirrors grantline.org/changes/,
   which quotes the official portal's own changelog text verbatim (e.g.
   "the list of eligible countries is extended") — the words are the
   Commission's, not Grantline's analysis.

This script does NOT check for anonymity (no project-specific name pattern
lives in this published file by design — that check runs privately, before
this data is ever written here: see the private generator in the main
Grantline project).

A failing check prints "OPEN DATA CHECK FAILED" and exits non-zero.

Usage: python3 scripts/check_open_data.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

BOUNDARY_TERMS = re.compile(
    r"consortium|eligib|unlike |single company|apply alone|suitable for", re.IGNORECASE
)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

OFFICIAL_HOSTS = ("https://ec.europa.eu/", "https://eic.ec.europa.eu/")


def _is_official(url):
    return isinstance(url, str) and url.startswith(OFFICIAL_HOSTS)


def _walk_strings(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _walk_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _walk_strings(v)
    elif isinstance(obj, str):
        yield obj


def main():
    problems = []

    deadlines_file = DATA / "deadlines.json"
    changes_file = DATA / "changes.json"

    if deadlines_file.exists():
        raw = json.loads(deadlines_file.read_text(encoding="utf-8"))
        rows = raw.get("rows", [])
        if not rows:
            problems.append("deadlines.json: no rows (export did not run, or found nothing)")
        for i, row in enumerate(rows):
            for s in _walk_strings(row):
                m = BOUNDARY_TERMS.search(s)
                if m:
                    problems.append(
                        f"deadlines.json row {i} ({row.get('code', '?')}): "
                        f"paid-content term {m.group(0)!r} found in exported field — "
                        f"this export must carry scheduling facts only"
                    )
            if not _is_official(row.get("source_url")):
                problems.append(f"deadlines.json row {i}: missing or non-official source_url")
    else:
        problems.append("deadlines.json: file missing")

    if changes_file.exists():
        raw = json.loads(changes_file.read_text(encoding="utf-8"))
        rows = raw.get("rows", [])
        if not rows:
            problems.append("changes.json: no rows (export did not run, or found nothing)")
        for i, row in enumerate(rows):
            # BOUNDARY_TERMS deliberately NOT checked here — see module
            # docstring point 2. Only structural checks:
            if not DATE_RE.match(row.get("date", "")):
                problems.append(f"changes.json row {i}: invalid or missing date {row.get('date')!r}")
            if not row.get("programme_code"):
                problems.append(f"changes.json row {i}: missing programme_code")
            if not _is_official(row.get("source_url")):
                problems.append(f"changes.json row {i}: missing or non-official source_url")
    else:
        problems.append("changes.json: file missing")

    if problems:
        print("OPEN DATA CHECK FAILED")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)

    print(f"OK — {len(json.loads(deadlines_file.read_text(encoding='utf-8'))['rows'])} deadline rows, "
          f"{len(json.loads(changes_file.read_text(encoding='utf-8'))['rows'])} change rows, no issues")


if __name__ == "__main__":
    main()
