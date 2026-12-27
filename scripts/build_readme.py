#!/usr/bin/env python3
"""Generate README.md from data/tracker.jsonl + data/meta.json.

The JSONL file is the single source of truth (one entry per line). CI
regenerates this README automatically on every push — hand-edits get
overwritten by the build-readme workflow.
"""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://rust-rewrite-tracker.probir.workers.dev"
META = json.loads((ROOT / "data" / "meta.json").read_text(encoding="utf-8"))
ENTRIES = [
    json.loads(line)
    for line in (ROOT / "data" / "tracker.jsonl").read_text(encoding="utf-8").splitlines()
    if line.strip()
]
STATUSES_LEGEND = META["statuses"]

DOMAIN_TITLES = {
    "os": "Operating systems, distros and desktops",
    "infra": "Infrastructure and services",
    "security": "Security and networking initiatives",
    "cli": "Command-line tools",
}
DOMAIN_ORDER = ["os", "infra", "security", "cli"]
STATUS_ORDER = ["shipped", "production", "partial", "in-progress", "community"]


def link(url: str, text: str) -> str:
    return f"[{text}]({url})"


def main() -> None:
    counts = defaultdict(int)
    for e in ENTRIES:
        counts[e["status"]] += 1

    lines = []
    lines.append("# Rust Rewrite Tracker")
    lines.append("")
    lines.append(
        "A curated, evidence-linked tracker of real software being rewritten in Rust — "
        "from GNU coreutils and the Windows kernel to NGINX proxies and `cat`."
    )
    lines.append("")
    lines.append(
        "The wave of Rust rewrites generates a lot of headlines and very few receipts. "
        "This repo tracks the ones that actually exist: each entry names what is being "
        "replaced, where the work stands, and links to primary evidence — an announcement, "
        "a release note, or the project itself. Nothing is listed on reputation alone."
    )
    lines.append("")
    lines.append(f"**{len(ENTRIES)} tracked rewrites** · last updated {META['updated']}")
    lines.append("")
    lines.append(" | ".join(f"{counts[s]} {s}" for s in STATUS_ORDER))
    lines.append("")
    lines.append(
        f"**Live site:** [{SITE_URL}]({SITE_URL}) — served as static assets on Cloudflare "
        "Workers, rebuilt from the same data file."
    )
    lines.append("")
    lines.append("## Status legend")
    lines.append("")
    for status, meaning in STATUSES_LEGEND.items():
        lines.append(f"- **{status}** — {meaning}")
    lines.append("")

    by_domain = defaultdict(list)
    for e in sorted(ENTRIES, key=lambda e: (-e["since"], e["name"].lower())):
        by_domain[e["domain"]].append(e)

    for domain in DOMAIN_ORDER:
        entries = by_domain.get(domain, [])
        if not entries:
            continue
        lines.append(f"## {DOMAIN_TITLES[domain]}")
        lines.append("")
        lines.append("| Project | Replaces | Since | Status | Links |")
        lines.append("|---|---|---|---|---|")
        for e in entries:
            links = " · ".join([link(e["repo"], "repo")] + [link(u, "evidence") for u in e["evidence"]])
            note = e["note"].replace("|", "/")
            lines.append(
                f"| **{e['name']}** — {e['org']} | {e['replaces']} | {e['since']} "
                f"| {e['status']} | {links} |"
            )
            lines.append(f"| ↳ {note} |  |  |  |  |")
        lines.append("")

    lines.append("## What counts as a rewrite")
    lines.append("")
    lines.append(
        "- A **rewrite** reimplements software that already exists in another language "
        "and is intended to take its place (fish 4, sudo-rs, Pingora)."
    )
    lines.append("- **Partial adoption** counts when an organisation moves real components "
    "of a larger system to Rust (Windows kernel, Chromium, the Linux kernel itself).")
    lines.append("- New tools written in Rust from scratch do **not** count unless they are "
    "explicit replacements for an existing command (ripgrep counts; Zed does not).")
    lines.append("- Every entry needs at least one primary source: the project's own "
    "announcement, release notes, or documentation.")
    lines.append("")
    lines.append("## Keeping it fresh")
    lines.append("")
    lines.append(
        "`data/tracker.jsonl` is the single source of truth — one entry per line, "
        "with the status legend in `data/meta.json`. It feeds the README, the Astro "
        "site, and CI. To add or update an entry:\n"
        "\n"
        "1. Edit `data/tracker.jsonl` (append a line for a new rewrite).\n"
        "2. Run `python3 scripts/validate.py`.\n"
        "3. Push. CI regenerates this README automatically, checks every link, "
        "and proves the site still builds.\n"
        "\n"
        "Hand-edits to this README get overwritten by the `build-readme` workflow."
    )
    lines.append("")
    lines.append("## Build and deploy the site")
    lines.append("")
    lines.append(
        "```bash\n"
        "npm install\n"
        "npm run build        # Astro static build -> dist/\n"
        "bunx wrangler deploy # serves dist/ as static assets on Cloudflare Workers\n"
        "```"
    )
    lines.append("")
    lines.append("## Contributing")
    lines.append("")
    lines.append("PRs welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) for the evidence bar "
    "and the definition of *rewrite* this tracker uses. If a claim changes "
    "(a rewrite ships, stalls, or gets reverted), update the entry and cite the new source.")
    lines.append("")
    lines.append("## Design")
    lines.append("")
    lines.append("The site is themed as an industrial patch board — every entry is a "
    "riveted metal plate with a rust stain, welded over old metal. Palette, texture "
    "pipeline and rationale: [DESIGN.md](DESIGN.md). Textures regenerate with "
    "`python3 scripts/generate_textures.py` (deterministic seeds, committed output).")
    lines.append("")
    lines.append("## License")
    lines.append("")
    lines.append("Data and code: MIT — see [LICENSE](LICENSE). Linked projects keep their own licenses.")
    lines.append("")

    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"README.md generated from {len(ENTRIES)} entries.")


if __name__ == "__main__":
    main()
