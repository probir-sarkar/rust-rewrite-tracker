# DESIGN.md — how the Rust Rewrite Tracker looks, and why

## The concept: every rewrite is a patch over old metal

Rust rewrites don't replace software all at once — they get welded on, plate by
plate, over the C and C++ that came before. The site's visual language takes
that literally:

- The **board** is the dark, worn surface of old machinery.
- Each **entry is a riveted metal patch** — a plate with a cut corner, slightly
  tilted, slapped onto the board with four rivets and a rust stain already
  creeping over one edge.
- **Cracks run between sections** like seams in a welded hull; the headline is
  stamped in oxide, not ink.
- **Rusty tools** (gear, spanner, bolt heads) sit half-faded in the background,
  because somebody is clearly still working on this board.

The tone is deliberate: industrial, a little rough, but modern in its spacing,
type scale and restraint. Funky through texture, not through clutter — every
decorative layer sits at low opacity so the data stays the loudest thing on the
page.

## Palette

| Token | Value | Role |
|---|---|---|
| `--bg` | `#171210` | Burnt, darkened steel — the board itself |
| `--ink` | `#e8e0d4` | Bone-white text, warm not sterile |
| `--muted` | `#9a8f80` | Dusty labels and metadata |
| `--accent` | `#d1551e` | Fresh oxide orange — links, replaced-software names |
| `--plate` / `--plate-edge` | `#1e1712` / `#3d2c1e` | Card metal and its machined edge |

Status colours are oxide treatments, one hue per state:

- **shipped** — patina teal `#4f9a83`: the oxide that proves the metal aged well
- **production** — fresh oxide orange `#d1551e`: still burning hot
- **partial** — amber `#c98a2d`: surface rust, spreading
- **in-progress** — steel blue `#7a93c4`: unweathered metal, work in progress
- **community** — dust grey `#8a8378`: bare metal, no single owner

## Textures: generated, deterministic, committed

All textures come from `scripts/generate_textures.py`, which writes SVGs into
`public/textures/`. Fixed seeds make the output byte-identical on every run,
so the assets are committed and no build step or image editor is involved.

- **Rust** = SVG `feTurbulence` fractal noise, pushed through `feColorMatrix`
  into an oxide palette (three mottle layers per patch: broad blotch, medium
  grain, fine speckle), masked by an irregular blob path.
- **Patina** = the same turbulence through a copper-oxide teal palette.
- **Cracks** = jagged multi-segment polylines with a thin highlighted chamfer
  offset from the fissure — the light catching the rough edge.
- **Tools** = flat silhouettes (gear, open-end spanner, hex bolt head) as
  even-odd paths with punched openings, drawn in a dark rust tone and faded
  into the backdrop by CSS.

Regenerate at any time with:

```bash
python3 scripts/generate_textures.py
```

## Card anatomy

1. **Chamfered corner** (`clip-path`) — a plate cut to size, never a rounded
   rectangle.
2. **Four rivets** — corner-positioned radial gradients in `::before`.
3. **One rust stain** — a corner-positioned turbulence patch in `::after` at
   `mix-blend-mode: screen`, cycling through four generated shapes and four
   corners so no two adjacent cards corrode the same way.
4. **Tilt** — cards alternate ±0.4°, as if applied by hand; hovering squares
   the plate up.
5. **Deep shadow** — the plate sits above the board, literally.

The data stays primary: texture layers never exceed 55% opacity on cards
(35% on mobile), and contrast of body text exceeds WCAG AA on the plate.

## Type

- **Headline** — condensed heavy sans, uppercase, filled with the rust texture
  via `background-clip: text` over a dark scrim, with a hard drop shadow like
  a stamped plate.
- **UI chrome** (filters, pills, metadata, status tags) — monospace, uppercase,
  letterspaced: the stencilled-label voice.
- **Reading text** (notes, tagline, legend) — Georgia serif: long-form calm
  against the machine around it.

## Motion

Two transitions, nothing else: cards square up and lift on hover, and the
status filter chips swap which plates are visible. No parallax, no animation
loops — machinery doesn't wiggle.
