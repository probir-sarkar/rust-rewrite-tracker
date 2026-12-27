#!/usr/bin/env python3
"""Validate data/tracker.jsonl against the tracker's schema.

Data lives as JSONL — one entry per line — plus data/meta.json for the
version, last-updated date and status legend. One entry per line means git
diffs show exactly which rewrite changed, and this validator can name the
offending line number.

Checks: required fields, allowed statuses/domains, well-formed URLs, unique
ids, sane years. Exit code 0 = clean, 1 = problems.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["id", "name", "replaces", "domain", "status", "since", "org", "repo", "evidence", "note"]
STATUSES = {"shipped", "production", "partial", "in-progress", "community"}
DOMAINS = {"os", "infra", "security", "cli"}
URL_RE = re.compile(r"^https?://[^\s]+$")


def main() -> int:
    problems = []

    meta = json.loads((ROOT / "data" / "meta.json").read_text(encoding="utf-8"))
    for key in ("version", "updated", "statuses"):
        if key not in meta:
            problems.append(f"meta.json: missing key {key}")
    if set(meta.get("statuses", {})) != STATUSES:
        problems.append("meta.json: statuses legend must define exactly: " + ", ".join(sorted(STATUSES)))

    lines = (ROOT / "data" / "tracker.jsonl").read_text(encoding="utf-8").splitlines()
    ids = set()
    n_entries = 0
    for n, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        n_entries += 1
        try:
            e = json.loads(line)
        except json.JSONDecodeError as err:
            problems.append(f"line {n}: invalid JSON — {err}")
            continue
        label = f"{e.get('id', f'<line {n}>')} (line {n})"
        for field in REQUIRED:
            if field not in e or e[field] in (None, "", []):
                problems.append(f"{label}: missing/empty field {field}")
        if e.get("id") in ids:
            problems.append(f"{label}: duplicate id")
        ids.add(e.get("id"))
        if e.get("status") not in STATUSES:
            problems.append(f"{label}: unknown status {e.get('status')!r}")
        if e.get("domain") not in DOMAINS:
            problems.append(f"{label}: unknown domain {e.get('domain')!r}")
        year = e.get("since")
        if not isinstance(year, int) or not (2000 <= year <= 2035):
            problems.append(f"{label}: bad since year {year!r}")
        for url_field in [e.get("repo"), *e.get("evidence", [])]:
            if not URL_RE.match(str(url_field)):
                problems.append(f"{label}: not a URL: {url_field!r}")

    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"OK: {n_entries} entries, all fields, statuses, domains and URLs valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
