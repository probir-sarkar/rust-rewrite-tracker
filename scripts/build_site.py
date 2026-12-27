#!/usr/bin/env python3
"""Build the Rust Rewrite Tracker site into site/ (wiped and rebuilt every run).

    python3 scripts/build_site.py

Deploy: ~/.bun/bin/bunx wrangler deploy   (after this script)
"""
import html
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = json.loads((ROOT / "data" / "tracker.json").read_text(encoding="utf-8"))

STATUS_LABEL = {
    "shipped": "shipped",
    "production": "production",
    "partial": "partial adoption",
    "in-progress": "in progress",
    "community": "community",
}
STATUS_COLOR = {
    "shipped": "#1a7f4b",
    "production": "#1f6feb",
    "partial": "#9a6700",
    "in-progress": "#8250df",
    "community": "#57606a",
}
DOMAIN_TITLES = {
    "os": "Operating systems, distros and desktops",
    "infra": "Infrastructure and services",
    "security": "Security and networking initiatives",
    "cli": "Command-line tools",
}
DOMAIN_ORDER = ["os", "infra", "security", "cli"]
STATUS_ORDER = list(DATA["statuses"].keys())

e = html.escape


def count_of(n: int, word: str) -> str:
    return f"{n} {word}" + ("s" if n != 1 else "")


def entry_card(entry: dict) -> str:
    ev = "".join(
        f'<a class="ev" href="{e(u)}" target="_blank" rel="noopener">evidence {i + 1}</a>'
        for i, u in enumerate(entry["evidence"])
    )
    return f"""
<article class="card" data-status="{entry['status']}" data-domain="{entry['domain']}">
  <div class="card-head">
    <h3>{e(entry['name'])}</h3>
    <span class="pill" style="--c:{STATUS_COLOR[entry['status']]}">{STATUS_LABEL[entry['status']]}</span>
  </div>
  <p class="replaces">replaces <strong>{e(entry['replaces'])}</strong></p>
  <p class="meta">{e(entry['org'])} · since {entry['since']}</p>
  <p class="note">{e(entry['note'])}</p>
  <p class="links">
    <a class="ev" href="{e(entry['repo'])}" target="_blank" rel="noopener">repository</a>
    {ev}
  </p>
</article>"""


def main() -> None:
    import shutil

    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "assets").mkdir(parents=True)

    by_domain = defaultdict(list)
    status_counts = defaultdict(int)
    for entry in DATA["entries"]:
        by_domain[entry["domain"]].append(entry)
        status_counts[entry["status"]] += 1
    total = len(DATA["entries"])

    filter_buttons = "".join(
        f'<button class="filter" data-filter="{s}" style="--c:{STATUS_COLOR[s]}">'
        f'{STATUS_LABEL[s]} <span class="n">{status_counts[s]}</span></button>'
        for s in STATUS_ORDER
    )

    sections = ""
    for domain in DOMAIN_ORDER:
        entries = sorted(by_domain.get(domain, []), key=lambda x: (-x["since"], x["name"].lower()))
        if not entries:
            continue
        cards = "".join(entry_card(entry) for entry in entries)
        h = e(DOMAIN_TITLES[domain])
        sections += f'<section id="{domain}"><h2>{h}</h2><div class="grid">{cards}</div></section>'

    legend = "".join(
        f'<li><strong>{e(s)}</strong> — {e(DATA["statuses"][s])}</li>' for s in STATUS_ORDER
    )

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rust Rewrite Tracker</title>
<meta name="description" content="Evidence-linked tracker of real software being rewritten in Rust — what shipped, what runs in production, and the primary source for every claim.">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header>
  <h1>Rust Rewrite Tracker</h1>
  <p class="tagline">Real software being rewritten in Rust — with the receipts for every claim.</p>
  <p class="stats">{count_of(total, 'tracked rewrite')} · <a href="{e('https://github.com/probir-sarkar/rust-rewrite-tracker')}" target="_blank" rel="noopener">source &amp; data on GitHub</a></p>
  <div class="filters" id="filters">
    <button class="filter active" data-filter="all">all <span class="n">{total}</span></button>
    {filter_buttons}
  </div>
</header>
<main>
{sections}
<section id="about">
  <h2>What counts as a rewrite</h2>
  <ul>
    <li>A <strong>rewrite</strong> reimplements existing software in Rust and is meant to take its place (fish 4, sudo-rs, Pingora).</li>
    <li><strong>Partial adoption</strong> counts when real components of a large system move to Rust (Windows kernel, Chromium, the Linux kernel itself).</li>
    <li>New Rust-native tools do not count unless they are explicit replacements (ripgrep counts; Zed does not).</li>
  </ul>
  <h2>Status legend</h2>
  <ul>{legend}</ul>
  <p class="contribute">Corrections and additions: <a href="https://github.com/probir-sarkar/rust-rewrite-tracker/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">read the evidence bar, then open a PR</a>. Every entry needs a primary source.</p>
</section>
</main>
<footer>Data: MIT · <a href="https://github.com/probir-sarkar/rust-rewrite-tracker" target="_blank" rel="noopener">probir-sarkar/rust-rewrite-tracker</a></footer>
<script>
const buttons = document.querySelectorAll('#filters .filter');
buttons.forEach(b => b.addEventListener('click', () => {{
  buttons.forEach(x => x.classList.toggle('active', x === b));
  const f = b.dataset.filter;
  document.querySelectorAll('.card').forEach(c => {{
    c.style.display = (f === 'all' || c.dataset.status === f) ? '' : 'none';
  }});
  document.querySelectorAll('main section[id]').forEach(s => {{
    if (s.id === 'about') return;
    const visible = [...s.querySelectorAll('.card')].some(c => c.style.display !== 'none');
    s.style.display = visible ? '' : 'none';
  }});
}}));
</script>
</body>
</html>
"""

    (SITE / "index.html").write_text(page, encoding="utf-8")
    css = """:root {
  --bg: #faf9f6; --ink: #1c1b18; --muted: #6b675f; --line: #e4e1da;
  --accent: #b7410e; --card: #ffffff;
}
* {{ box-sizing: border-box; margin: 0; }}
body {{
  font: 16px/1.6 Georgia, 'Times New Roman', serif;
  background: var(--bg); color: var(--ink);
  margin: 0 auto; padding: 48px 20px 64px; max-width: 880px;
}}
header h1 {{ font-size: 2rem; letter-spacing: -0.01em; }}
.tagline {{ color: var(--muted); margin-top: 4px; font-style: italic; }}
.stats {{ margin-top: 10px; font-family: ui-monospace, monospace; font-size: 0.85rem; }}
.stats a, .contribute a, footer a {{ color: var(--accent); }}
.filters {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; }}
.filter {{
  font: 13px ui-monospace, monospace; padding: 5px 12px; cursor: pointer;
  border: 1px solid var(--line); background: var(--card); color: var(--ink);
  border-radius: 999px;
}}
.filter .n {{ color: var(--muted); }}
.filter.active {{ border-color: var(--c, var(--accent)); color: var(--c, var(--accent)); font-weight: 600; }}
main section {{ margin-top: 44px; }}
h2 {{
  font-size: 1.15rem; text-transform: uppercase; letter-spacing: 0.06em;
  border-bottom: 1px solid var(--line); padding-bottom: 8px; margin-bottom: 16px;
}}
.grid {{ display: grid; gap: 14px; }}
.card {{
  background: var(--card); border: 1px solid var(--line); border-radius: 8px;
  padding: 16px 18px;
}}
.card-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }}
.card h3 {{ font-size: 1.05rem; }}
.pill {{
  font: 11px ui-monospace, monospace; white-space: nowrap;
  color: var(--c); border: 1px solid var(--c); border-radius: 999px; padding: 2px 9px;
}}
.replaces {{ margin-top: 6px; font-size: 0.95rem; }}
.replaces strong {{ color: var(--accent); }}
.meta {{ color: var(--muted); font-size: 0.85rem; font-family: ui-monospace, monospace; margin-top: 2px; }}
.note {{ margin-top: 8px; font-size: 0.95rem; }}
.links {{ margin-top: 10px; font-family: ui-monospace, monospace; font-size: 0.8rem; display: flex; flex-wrap: wrap; gap: 14px; }}
.links a {{ color: var(--muted); text-decoration: underline; text-underline-offset: 3px; }}
.links a:hover {{ color: var(--accent); }}
#about ul {{ margin: 10px 0 0 18px; }}
#about li {{ margin-bottom: 6px; }}
.contribute {{ margin-top: 16px; font-size: 0.95rem; }}
footer {{
  margin-top: 56px; padding-top: 14px; border-top: 1px solid var(--line);
  font-family: ui-monospace, monospace; font-size: 0.8rem; color: var(--muted);
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #14130f; --ink: #e8e5de; --muted: #98938a; --line: #2b2925; --card: #1c1a16; --accent: #e06a3c; }}
}}
"""
    (SITE / "assets" / "style.css").write_text(
        css.replace("{{", "{").replace("}}", "}"), encoding="utf-8"
    )
    print(f"built site/ -> index.html + assets ({total} entries)")


if __name__ == "__main__":
    main()
