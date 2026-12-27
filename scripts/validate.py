#!/usr/bin/env python3
"""Validate data/tracker.json against the tracker's schema.

Checks:
- required fields on every entry
- allowed status values and domains
- well-formed URLs on repo and evidence fields
- unique ids, years in a sane range
Exit code 0 = clean, 1 = problems.
"""
import json
import re
import sys
from pathlib import Path

REQUIRED = ["id", "name", "replaces", "domain", "status", "since", "org", "repo", "evidence", "note"]
STATUSES = {"shipped", "production", "partial", "in-progress", "community"}
DOMAINS = {"os", "infra", "security", "cli"}
URL_RE = re.compile(r"^https?://[^\s]+$")


def main() -> int:
    path = Path(__file__).resolve().parent.parent / "data" / "tracker.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    problems = []

    for key in ("version", "updated", "statuses", "entries"):
        if key not in data:
            problems.append(f"missing top-level key: {key}")
    if set(data.get("statuses", {})) != STATUSES:
        problems.append("statuses legend must define exactly: " + ", ".join(sorted(STATUSES)))

    ids = set()
    for i, e in enumerate(data.get("entries", [])):
        label = e.get("id", f"<entry {i}>")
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
    n = len(data["entries"])
    print(f"OK: {n} entries, all fields, statuses, domains and URLs valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
