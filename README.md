# Rust Rewrite Tracker

A curated, evidence-linked tracker of real software being rewritten in Rust — from GNU coreutils and the Windows kernel to NGINX proxies and `cat`.

The wave of Rust rewrites generates a lot of headlines and very few receipts. This repo tracks the ones that actually exist: each entry names what is being replaced, where the work stands, and links to primary evidence — an announcement, a release note, or the project itself. Nothing is listed on reputation alone.

**22 tracked rewrites** · last updated 2026-12-27

5 shipped | 4 production | 4 partial | 3 in-progress | 6 community

**Live site:** [https://rust-rewrite-tracker.probir.workers.dev](https://rust-rewrite-tracker.probir.workers.dev) — served as static assets on Cloudflare Workers, rebuilt from the same data file.

## Status legend

- **shipped** — The Rust implementation is the default, replacing the incumbent for users of a major distribution or product.
- **production** — The Rust rewrite serves production traffic or data at the organisation that owned the original.
- **partial** — Component-level Rust adoption inside a larger system that is not otherwise being rewritten.
- **in-progress** — An organised initiative with published releases that has not yet replaced the incumbent anywhere by default.
- **community** — A widely used community replacement with no incumbent organisation behind it.

## Operating systems, distros and desktops

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **fish 4** — fish-shell project | fish's own C++ core | 2025 | shipped | [repo](https://github.com/fish-shell/fish-shell) · [evidence](https://fishshell.com/blog/new-in-40) |
| ↳ The friendly interactive shell ported entirely from C++ to Rust and released as fish 4.0 on 27 February 2025, after roughly 2,700 commits by more than 200 people. |  |  |  |  |
| **sudo-rs** — Trifecta Tech Foundation / Canonical | sudo (sudo.ws) | 2025 | shipped | [repo](https://github.com/trifectatechfoundation/sudo-rs) · [evidence](https://discourse.ubuntu.com/t/adopting-sudo-rs-by-default-in-ubuntu-25-10/60583) · [evidence](https://ubuntu.com/os/docs/latest/reference/system-utilities/sudo-rs) |
| ↳ First major Linux distribution to ship a memory-safe sudo as the default. Deliberately omits niche features of the original; sudo.ws remains installable and supported alongside it. |  |  |  |  |
| **uutils Coreutils** — uutils project / Canonical | GNU Coreutils | 2025 | shipped | [repo](https://github.com/uutils/coreutils) · [evidence](https://ubuntu.com/os/docs/latest/reference/system-utilities/sudo-rs) · [evidence](https://discourse.ubuntu.com/t/ubuntu-25-10-foundations-edition-what-s-coming-and-what-s-next/68147) |
| ↳ Default coreutils provider in Ubuntu 25.10. A few commands (cp, mv, rm and others) stayed on GNU in 25.10 and 26.04 LTS for compatibility; Ubuntu 26.10 completed the switch. GNU Coreutils remains available as an alternative provider. |  |  |  |  |
| **Loupe (and glycin)** — GNOME | Eye of GNOME | 2023 | shipped | [repo](https://apps.gnome.org/Loupe/) · [evidence](https://blogs.gnome.org/sophieh/2023/08/30/viewing-images-in-gnome-loupe-and-glycin/) |
| ↳ GNOME's default image viewer since GNOME 45 (September 2023), written in Rust with image decoding sandboxed in the glycin library, whose decoders are largely Rust as well. |  |  |  |  |
| **Rust in Chromium** — Google | C++ libraries inside Chrome | 2023 | partial | [repo](https://source.chromium.org/chromium/chromium/src) · [evidence](https://www.chromium.org/Home/chromium-security/memory-safety/) |
| ↳ Chromium began shipping Rust libraries in production builds in 2023, starting with a Rust QR code generator, using tools that let Rust interoperate with the existing C++ tree. |  |  |  |  |
| **Rust in the Windows kernel** — Microsoft | C/C++ kernel components (win32k GDI regions, DirectWriteCore) | 2023 | partial | [repo](https://microsoft.github.io/windows-docs-rs/doc/windows/) · [evidence](https://blogs.windows.com/windows-insider/2023/07/12/announcing-windows-11-insider-preview-build-25905/) |
| ↳ win32kbase_rs.sys, a Rust implementation of Win32k GDI regions, first shipped in Insider Preview Build 25905 (July 2023) and ships in Windows 11 today. DWriteCore, the text-shaping engine, was ported from C++ in a separate user-mode effort. |  |  |  |  |
| **Rust in the Linux kernel** — Rust for Linux | C-only kernel development (adoption, not a rewrite) | 2022 | partial | [repo](https://github.com/Rust-for-Linux/linux) · [evidence](https://rust-for-linux.com/) · [evidence](https://www.theregister.com/software/2022/10/05/linux-61-rust-to-hit-mainline-kernel/705941) |
| ↳ Rust support merged into mainline in Linux 6.1 (December 2022). Real drivers now in tree include NVIDIA's nova-core and the Android Binder IPC driver; measured first-party Rust reached about 64,000 lines by v7.4-rc2, roughly 0.2% of the kernel. |  |  |  |  |
| **Rust in Android** — Google | C/C++ for new Android native code | 2021 | partial | [repo](https://source.android.com/docs/security/memory-safety) · [evidence](https://source.android.com/docs/security/memory-safety) |
| ↳ Google's policy since 2021 is that new native code in AOSP is written in Rust. Google reports the share of Android vulnerabilities that are memory-safety bugs falling from 76% in 2019 to 24% in 2024 as Rust adoption grew. |  |  |  |  |
| **Stylo (Quantum CSS)** — Mozilla | Gecko's C++ CSS engine | 2017 | shipped | [repo](https://github.com/servo/servo) · [evidence](https://hacks.mozilla.org/2017/08/inside-a-super-fast-css-engine-quantum-css-aka-stylo/) |
| ↳ The first major browser component written in Rust to ship to a mainstream audience, in Firefox 57. Born in Servo, integrated into Gecko, and the proof of concept for the whole memory-safety-in-browsers effort. |  |  |  |  |

## Infrastructure and services

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **Pingora** — Cloudflare | NGINX at Cloudflare | 2022 | production | [repo](https://github.com/cloudflare/pingora) · [evidence](https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet/) · [evidence](https://blog.cloudflare.com/pingora-open-source) |
| ↳ Rust proxy framework serving over a trillion requests a day at Cloudflare with roughly a third of the CPU and memory of the NGINX infrastructure it replaced. Open sourced under Apache 2.0 in 2024. |  |  |  |  |
| **Sapling and Mononoke** — Meta | Mercurial version control at Meta | 2022 | production | [repo](https://github.com/facebook/sapling) · [evidence](https://github.com/facebook/sapling) |
| ↳ Meta's source control stack: the Sapling client (open sourced 2022) and the Mononoke server that serves Meta's multi-million-file Mercurial repository are built in Rust. |  |  |  |  |
| **Discord Read States** — Discord | Go service at Discord | 2020 | production | [repo](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) · [evidence](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) |
| ↳ Discord's Read States service was rewritten from Go to Rust after garbage-collection pauses and latency spikes; the Rust version eliminated the large-timestamp spikes and cut memory use dramatically. |  |  |  |  |
| **Figma multiplayer server (hot path)** — Figma | TypeScript multiplayer server core | 2018 | production | [repo](https://www.figma.com/blog/rust-in-production-at-figma/) · [evidence](https://www.figma.com/blog/rust-in-production-at-figma/) |
| ↳ Figma rewrote the performance-sensitive core of its multiplayer editing server from TypeScript to Rust in 2018, improving serialization more than tenfold. The network layer stayed in Node.js. |  |  |  |  |

## Security and networking initiatives

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **River** — ISRG Prossimo, with Cloudflare, Shopify and Chainguard | NGINX (drop-in reverse proxy) | 2024 | in-progress | [repo](https://github.com/memorysafety/river) · [evidence](https://github.com/memorysafety/river) |
| ↳ A configurable, NGINX-replacing reverse proxy built on Pingora, developed with ISRG's Prossimo project to bring memory-safe proxies to critical infrastructure. |  |  |  |  |
| **ntpd-rs** — Project Pendulum / ISRG Prossimo | legacy NTP daemons | 2023 | in-progress | [repo](https://github.com/pendulum-project/ntpd-rs) · [evidence](https://github.com/pendulum-project/ntpd-rs) |
| ↳ A memory-safe NTP implementation from ISRG's Prossimo initiative, developed by the Pendulum project, targeting the network time infrastructure the internet depends on. |  |  |  |  |
| **Arti** — The Tor Project | Tor's C implementation | 2021 | in-progress | [repo](https://gitlab.torproject.org/tpo/core/arti) · [evidence](https://gitlab.torproject.org/tpo/core/arti) |
| ↳ The Tor Project's official rewrite of Tor in Rust. Arti 1.0.0 was announced in 2022 and development continues toward replacing the C codebase in production. |  |  |  |  |
| **rustls** — rustls project / ISRG | OpenSSL (TLS) for projects that adopt it | 2016 | community | [repo](https://github.com/rustls/rustls) · [evidence](https://github.com/rustls/rustls) |
| ↳ A TLS library in Rust, maintained with ISRG (Prossimo) support since 2022, used as the TLS backend in a growing set of tools that previously linked OpenSSL. |  |  |  |  |

## Command-line tools

| Project | Replaces | Since | Status | Links |
|---|---|---|---|---|
| **eza** — eza-community | ls (and the unmaintained exa) | 2023 | community | [repo](https://github.com/eza-community/eza) · [evidence](https://github.com/eza-community/eza) |
| ↳ Community-maintained successor to exa, the Rust rewrite of ls, after exa's original author stopped maintaining it. |  |  |  |  |
| **zoxide** — ajeetdsouza | cd (and z / z.lua) | 2020 | community | [repo](https://github.com/ajeetdsouza/zoxide) · [evidence](https://github.com/ajeetdsouza/zoxide) |
| ↳ A smarter cd that learns which directories you use; the standard Rust replacement for the z family of directory-jumpers. |  |  |  |  |
| **procs** — dalance | ps | 2019 | community | [repo](https://github.com/dalance/procs) · [evidence](https://github.com/dalance/procs) |
| ↳ A modern replacement for ps with coloured, searchable output, written in Rust. |  |  |  |  |
| **bat** — sharkdp | cat | 2018 | community | [repo](https://github.com/sharkdp/bat) · [evidence](https://github.com/sharkdp/bat) |
| ↳ A cat clone with syntax highlighting and git integration; one of the gateway tools that introduced most developers to the Rust CLI wave. |  |  |  |  |
| **ripgrep** — BurntSushi | grep | 2016 | community | [repo](https://github.com/BurntSushi/ripgrep) · [evidence](https://github.com/BurntSushi/ripgrep) |
| ↳ The most cited Rust CLI replacement: recursive search that respects .gitignore, with speed from parallelism and Rust's regex engine. |  |  |  |  |

## What counts as a rewrite

- A **rewrite** reimplements software that already exists in another language and is intended to take its place (fish 4, sudo-rs, Pingora).
- **Partial adoption** counts when an organisation moves real components of a larger system to Rust (Windows kernel, Chromium, the Linux kernel itself).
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
