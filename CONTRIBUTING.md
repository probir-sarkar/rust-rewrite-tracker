# Contributing to the Rust Rewrite Tracker

## What belongs here

A rewrite is an attempt to reimplement software that already exists in another
language, with the explicit goal of taking its place. We track:

- **Shipped replacements** — a Rust implementation is the default for real users
  (sudo-rs in Ubuntu, uutils coreutils, fish 4).
- **Production rewrites** — a company replaced something it ran (Pingora at
  Cloudflare, Figma's multiplayer core).
- **Partial adoption** — real components of a large system moved to Rust, even
  if the whole system is not being rewritten (Windows kernel, Chromium).
- **Organised initiatives** — with published releases and a responsible team
  (Arti, ntpd-rs, River), listed as `in-progress` until something ships by default.
- **Community CLI replacements** — widely used Rust alternatives to standard
  tools (ripgrep, bat, eza), listed as `community`.

We do **not** track:

- New tools written in Rust from scratch that are not replacements for an
  existing command (Zed, Helix, Firecracker — great projects, wrong list).
- "Company X uses Rust somewhere" without a specific replaced component.
- Frameworks, libraries or crates with no incumbent counterpart.

## The evidence bar

Every entry must carry at least one **primary** link:

- the project's own release notes, blog post or repository;
- the replacing organisation's announcement;
- official documentation (a distro's docs page, a vendor's pricing/feature page).

Secondary coverage (news articles, blogs about the news) may be added as extra
evidence but never as the only link. If we cannot find a primary source, the
entry does not go in — that bar is the whole point of the tracker.

## How to add or change an entry

1. Edit `data/tracker.json`. Fill every field; statuses must come from the
   legend, and `since` is the year the entry reached its current status.
2. Run `python3 scripts/validate.py` — it must exit clean.
3. Run `python3 scripts/build_readme.py` and commit the regenerated `README.md`.
4. Open a PR with a one-line note on where the claim came from.

## Keeping statuses honest

Statuses go down as well as up. If a rewrite stalls, gets reverted, or its
incumbent wins back the default, change the status and cite the source — a
tracker that only moves in one direction is a press release, not a tracker.
