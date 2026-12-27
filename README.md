# Rust Rewrite Tracker

A list of real software being rewritten in Rust — from GNU coreutils and the Windows kernel to NGINX proxies and `cat`. Every entry names what it replaces, where the work stands, and links to a primary source. Nothing is listed on reputation alone.

**29 tracked rewrites** · last updated 2026-12-27

6 shipped | 6 production | 4 partial | 4 in-progress | 9 community

**Live site:** [https://rust-rewrite-tracker.probir.workers.dev](https://rust-rewrite-tracker.probir.workers.dev) — served as static assets on Cloudflare Workers, rebuilt from the same data file.

## Status legend

- **shipped** — The Rust version is now the default for real users.
- **production** — The rewrite runs in production at the company that owned the original.
- **partial** — A big system is moving to Rust piece by piece.
- **in-progress** — A serious project with releases, not yet anyone's default.
- **community** — A popular replacement made by the community.

## Operating systems, distros and desktops

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **COSMIC Desktop** — System76 | GNOME desktop and GNOME apps in Pop!_OS | 2025 | shipped | [repo](https://github.com/pop-os/cosmic-epoch) · [evidence](https://system76.com/blog/post/pop-24-04-lts-upgrade/) · [evidence](https://system76.com/pop/download/) |
| ↳ Pop!_OS 24.04 LTS ships COSMIC Epoch 1, System76's own desktop written in Rust. It replaces GNOME, and COSMIC apps replace GNOME Files, Terminal, Text Editor and more. |  |  |  |  |
| **fish 4** — fish-shell project | fish's own C++ core | 2025 | shipped | [repo](https://github.com/fish-shell/fish-shell) · [evidence](https://fishshell.com/blog/new-in-40) |
| ↳ fish 4.0 came out on 27 February 2025. The shell's core moved from C++ to Rust across about 2,700 commits from more than 200 people. For users, almost nothing changed. |  |  |  |  |
| **sudo-rs** — Trifecta Tech Foundation / Canonical | sudo (sudo.ws) | 2025 | shipped | [repo](https://github.com/trifectatechfoundation/sudo-rs) · [evidence](https://discourse.ubuntu.com/t/adopting-sudo-rs-by-default-in-ubuntu-25-10/60583) · [evidence](https://ubuntu.com/os/docs/latest/reference/system-utilities/sudo-rs) |
| ↳ Ubuntu 25.10 made sudo-rs the default sudo — the first big Linux distro to do it. It skips some rare sudo features on purpose. The old sudo stays installed for anyone who needs it. |  |  |  |  |
| **uutils Coreutils** — uutils project / Canonical | GNU Coreutils | 2025 | shipped | [repo](https://github.com/uutils/coreutils) · [evidence](https://ubuntu.com/os/docs/latest/reference/system-utilities/sudo-rs) · [evidence](https://discourse.ubuntu.com/t/ubuntu-25-10-foundations-edition-what-s-coming-and-what-s-next/68147) |
| ↳ Ubuntu 25.10 ships uutils coreutils instead of GNU coreutils. A few commands (cp, mv, rm and others) stayed on GNU at first. Ubuntu 26.10 switched them all. GNU coreutils is still there if you want it. |  |  |  |  |
| **Loupe (and glycin)** — GNOME | Eye of GNOME | 2023 | shipped | [repo](https://apps.gnome.org/Loupe/) · [evidence](https://blogs.gnome.org/sophieh/2023/08/30/viewing-images-in-gnome-loupe-and-glycin/) |
| ↳ GNOME's default image viewer since GNOME 45 (2023). It is written in Rust, and image decoding runs in a sandbox through the glycin library. |  |  |  |  |
| **Rust in Chromium** — Google | C++ libraries inside Chrome | 2023 | partial | [repo](https://source.chromium.org/chromium/chromium/src) · [evidence](https://www.chromium.org/Home/chromium-security/memory-safety/) |
| ↳ Chrome started shipping Rust libraries in 2023, starting with a QR code generator, using tools that let Rust sit inside the existing C++ codebase. |  |  |  |  |
| **Rust in the Windows kernel** — Microsoft | C/C++ kernel components (win32k GDI regions, DirectWriteCore) | 2023 | partial | [repo](https://microsoft.github.io/windows-docs-rs/doc/windows/) · [evidence](https://blogs.windows.com/windows-insider/2023/07/12/announcing-windows-11-insider-preview-build-25905/) |
| ↳ Windows 11 ships win32kbase_rs.sys — GDI region code written in Rust. It first appeared in Insider Preview Build 25905 (July 2023). A separate Rust port covers the DWriteCore text engine. |  |  |  |  |
| **Rust in the Linux kernel** — Rust for Linux | C-only kernel development (adoption, not a rewrite) | 2022 | partial | [repo](https://github.com/Rust-for-Linux/linux) · [evidence](https://rust-for-linux.com/) · [evidence](https://www.theregister.com/software/2022/10/05/linux-61-rust-to-hit-mainline-kernel/705941) |
| ↳ Rust support merged into the mainline kernel in Linux 6.1 (2022). Real drivers are in the tree now, like NVIDIA's nova-core and Android's Binder driver. About 64,000 lines of first-party Rust by v7.4-rc2 — still under 1% of the kernel. |  |  |  |  |
| **Rust in Android** — Google | C/C++ for new Android native code | 2021 | partial | [repo](https://source.android.com/docs/security/memory-safety) · [evidence](https://source.android.com/docs/security/memory-safety) |
| ↳ Since 2021, new native code in Android is written in Rust. Google says memory-safety bugs fell from 76% of Android vulnerabilities in 2019 to 24% in 2024. |  |  |  |  |
| **Stylo (Quantum CSS)** — Mozilla | Gecko's C++ CSS engine | 2017 | shipped | [repo](https://github.com/servo/servo) · [evidence](https://hacks.mozilla.org/2017/08/inside-a-super-fast-css-engine-quantum-css-aka-stylo/) |
| ↳ Firefox 57 (2017) shipped this Rust CSS engine, built in the Servo project. It styles pages in parallel across CPU cores, and it was the first big Rust component to ship in a mainstream browser. |  |  |  |  |

## Infrastructure and services

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **Pingora** — Cloudflare | NGINX at Cloudflare | 2022 | production | [repo](https://github.com/cloudflare/pingora) · [evidence](https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet/) · [evidence](https://blog.cloudflare.com/pingora-open-source) |
| ↳ Cloudflare's Rust proxy serves over a trillion requests a day and uses about a third of the CPU and memory of the NGINX setup it replaced. Open sourced under Apache 2.0 in 2024. |  |  |  |  |
| **Sapling and Mononoke** — Meta | Mercurial version control at Meta | 2022 | production | [repo](https://github.com/facebook/sapling) · [evidence](https://github.com/facebook/sapling) |
| ↳ Meta's source control stack: Sapling is the client (open sourced 2022) and Mononoke is the server behind Meta's huge Mercurial repository. |  |  |  |  |
| **Tauri** — Tauri Programme (Commons Conservancy) | Electron (bundled-Chromium desktop apps) | 2022 | community | [repo](https://github.com/tauri-apps/tauri) · [evidence](https://v2.tauri.app/blog/tauri-20/) |
| ↳ Desktop and mobile apps that use the OS's own webview instead of bundling Chromium like Electron, so apps can be tiny. Tauri 2.0 went stable in October 2024 and added iOS and Android. |  |  |  |  |
| **SWC** — swc project / Vercel | Babel (transpiling) and Terser (minifying) | 2021 | production | [repo](https://github.com/swc-project/swc) · [evidence](https://nextjs.org/docs/architecture/nextjs-compiler) · [evidence](https://swc.rs/) |
| ↳ A TypeScript and JavaScript compiler written in Rust. Next.js uses it by default since version 12: 17x faster than Babel, and its minifier is 7x faster than Terser. Parcel and Deno use it too. |  |  |  |  |
| **Discord Read States** — Discord | Go service at Discord | 2020 | production | [repo](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) · [evidence](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) |
| ↳ Discord rewrote its Read States service from Go to Rust in 2020. The garbage-collection pauses went away and the service got faster and smaller. |  |  |  |  |
| **Figma multiplayer server (hot path)** — Figma | TypeScript multiplayer server core | 2018 | production | [repo](https://www.figma.com/blog/rust-in-production-at-figma/) · [evidence](https://www.figma.com/blog/rust-in-production-at-figma/) |
| ↳ Figma moved the slow parts of its multiplayer editing server from TypeScript to Rust in 2018. Serialization got more than 10x faster. The network layer is still Node.js. |  |  |  |  |
| **Firefox Sync Storage** — Mozilla | the old Firefox Sync storage server | 2018 | production | [repo](https://github.com/mozilla-services/syncstorage-rs) · [evidence](https://github.com/mozilla-services/syncstorage-rs) |
| ↳ The backend that stores Firefox Sync data is written in Rust (syncstorage-rs, repo started July 2018). It runs on Postgres, MySQL or Google Spanner. |  |  |  |  |

## Security and networking initiatives

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **River** — ISRG Prossimo, with Cloudflare, Shopify and Chainguard | NGINX (drop-in reverse proxy) | 2024 | in-progress | [repo](https://github.com/memorysafety/river) · [evidence](https://github.com/memorysafety/river) |
| ↳ A reverse proxy that wants to replace NGINX, built on Pingora by ISRG's Prossimo project. |  |  |  |  |
| **Turso (Project Limbo)** — Turso | SQLite | 2024 | in-progress | [repo](https://github.com/tursodatabase/turso) · [evidence](https://turso.tech/blog/introducing-limbo-a-complete-rewrite-of-sqlite-in-rust) · [evidence](https://turso.tech/blog/turso-the-next-evolution-of-sqlite) |
| ↳ A from-scratch rewrite of SQLite in Rust by the Turso team, who forked SQLite before (libSQL). It stays file- and SQL-compatible with SQLite. First alpha in July 2025, with a $1,000 bounty for data-corruption bugs their testing misses. |  |  |  |  |
| **ntpd-rs** — Project Pendulum / ISRG Prossimo | legacy NTP daemons | 2023 | in-progress | [repo](https://github.com/pendulum-project/ntpd-rs) · [evidence](https://github.com/pendulum-project/ntpd-rs) |
| ↳ A memory-safe NTP implementation from ISRG's Prossimo project, built by the Pendulum project. |  |  |  |  |
| **Arti** — The Tor Project | Tor's C implementation | 2021 | in-progress | [repo](https://gitlab.torproject.org/tpo/core/arti) · [evidence](https://gitlab.torproject.org/tpo/core/arti) |
| ↳ The Tor Project's rewrite of Tor in Rust. Arti 1.0 was announced in 2022. It is not the default yet. |  |  |  |  |
| **rustls** — rustls project / ISRG | OpenSSL (TLS) for projects that adopt it | 2016 | community | [repo](https://github.com/rustls/rustls) · [evidence](https://github.com/rustls/rustls) |
| ↳ A TLS library in Rust, maintained with ISRG (Prossimo) support since 2022. A growing set of tools use it instead of OpenSSL. |  |  |  |  |

## Command-line tools

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **uv** — Astral | pip, pip-tools, pipx, poetry, pyenv, twine, virtualenv | 2024 | community | [repo](https://github.com/astral-sh/uv) · [evidence](https://docs.astral.sh/uv/) |
| ↳ One Python tool that replaces pip, pip-tools, pipx, poetry, pyenv, twine and virtualenv. The docs claim 10-100x faster than pip, with a pip-compatible interface so you can switch without changing your workflow. |  |  |  |  |
| **eza** — eza-community | ls (and the unmaintained exa) | 2023 | community | [repo](https://github.com/eza-community/eza) · [evidence](https://github.com/eza-community/eza) |
| ↳ The community-maintained successor to exa, the Rust rewrite of ls. |  |  |  |  |
| **Ruff** — Astral | Flake8, Black, isort, pyupgrade and more | 2022 | community | [repo](https://github.com/astral-sh/ruff) · [evidence](https://docs.astral.sh/ruff/faq/) · [evidence](https://github.com/astral-sh/ruff) |
| ↳ One Python linter and formatter that replaces Flake8, Black, isort and dozens of plugins. The README claims 10-100x faster runs, with over 900 lint rules re-implemented in Rust. |  |  |  |  |
| **zoxide** — ajeetdsouza | cd (and z / z.lua) | 2020 | community | [repo](https://github.com/ajeetdsouza/zoxide) · [evidence](https://github.com/ajeetdsouza/zoxide) |
| ↳ A smarter cd that learns which folders you actually use. |  |  |  |  |
| **procs** — dalance | ps | 2019 | community | [repo](https://github.com/dalance/procs) · [evidence](https://github.com/dalance/procs) |
| ↳ A modern ps with colored, searchable output, written in Rust. |  |  |  |  |
| **bat** — sharkdp | cat | 2018 | community | [repo](https://github.com/sharkdp/bat) · [evidence](https://github.com/sharkdp/bat) |
| ↳ A cat clone with syntax highlighting and git integration. |  |  |  |  |
| **ripgrep** — BurntSushi | grep | 2016 | community | [repo](https://github.com/BurntSushi/ripgrep) · [evidence](https://github.com/BurntSushi/ripgrep) |
| ↳ The best-known Rust CLI replacement: recursive search that respects .gitignore and runs in parallel. |  |  |  |  |

## What counts as a rewrite

- A **rewrite** reimplements software that already exists in another language and is meant to take its place (fish 4, sudo-rs, Pingora).
- **Partial adoption** counts when a big system moves to Rust piece by piece (Windows kernel, Chromium, the Linux kernel itself).
- New tools written in Rust from scratch do **not** count unless they are explicit replacements for an existing command (ripgrep counts; Zed does not).
- Every entry needs at least one primary source: the project's own announcement, release notes, or documentation.

## Keeping it fresh

`data/tracker.jsonl` is the single source of truth — one entry per line, with the status legend in `data/meta.json`. It feeds the README, the Astro site, and CI. To add or update an entry:

1. Edit `data/tracker.jsonl` (append a line for a new rewrite).
2. Run `python3 scripts/validate.py`.
3. Push. CI regenerates this README automatically, checks every link, and proves the site still builds.

Hand-edits to this README get overwritten by the `build-readme` workflow.

## Build and deploy the site

```bash
npm install
npm run build        # Astro static build -> dist/
bunx wrangler deploy # serves dist/ as static assets on Cloudflare Workers
```

## Contributing

PRs welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) for the evidence bar and the definition of *rewrite* this tracker uses. If a claim changes (a rewrite ships, stalls, or gets reverted), update the entry and cite the new source.

## Design

The site is themed as an industrial patch board — every entry is a riveted metal plate with a rust stain, welded over old metal. Palette, texture pipeline and rationale: [DESIGN.md](DESIGN.md). Textures regenerate with `python3 scripts/generate_textures.py` (deterministic seeds, committed output).

## License

Data and code: MIT — see [LICENSE](LICENSE). Linked projects keep their own licenses.
