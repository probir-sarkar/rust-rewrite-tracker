#!/usr/bin/env python3
"""Generate the procedural rust/metal textures for the site into public/textures/.

Deterministic: fixed seeds, so re-running produces byte-identical files.
Rust = SVG feTurbulence fractal noise colorised into oxide palettes through
feColorMatrix, masked into irregular blob shapes. Tools = flat silhouettes
(gear, wrench, hex bolt) that the CSS fills/stains with the same rust feel.

    python3 scripts/generate_textures.py
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "public" / "textures"
OUT.mkdir(parents=True, exist_ok=True)

RUST_FILTER_TEMPLATE = """<filter id="{fid}" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="{bf}" numOctaves="4" seed="{seed}" result="noise"/>
  <feColorMatrix in="noise" type="matrix"
    values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {b}  {ar} 0 0 0 {ab}"/>
  <feComposite operator="in" in2="SourceGraphic"/>
</filter>"""


def blob_path(cx: float, cy: float, rx: float, ry: float, points: int, rng: random.Random) -> str:
    """An irregular closed blob built from jittered polar points."""
    pts = []
    for i in range(points):
        a = 2 * math.pi * i / points
        j = 0.62 + rng.random() * 0.55
        pts.append((cx + math.cos(a) * rx * j, cy + math.sin(a) * ry * j))
    # smooth through midpoints (quadratic through jittered vertices)
    d = f"M {(pts[0][0] + pts[-1][0]) / 2:.1f} {(pts[0][1] + pts[-1][1]) / 2:.1f} "
    for i in range(points):
        x, y = pts[i]
        nx, ny = pts[(i + 1) % points]
        d += f"Q {x:.1f} {y:.1f} {(x + nx) / 2:.1f} {(y + ny) / 2:.1f} "
    return d + "Z"


def rust_svg(name: str, w: int, h: int, seed: int, layers: list[dict]) -> str:
    """A rust patch: several colourised turbulence layers over one blob mask."""
    rng = random.Random(seed)
    filters, shapes = [], []
    for i, layer in enumerate(layers):
        filters.append(
            RUST_FILTER_TEMPLATE.format(
                fid=f"f{i}", bf=layer["bf"], seed=seed + i * 13,
                r=layer["rgb"][0], g=layer["rgb"][1], b=layer["rgb"][2],
                ar=layer["ar"], ab=layer["ab"],
            )
        )
        d = blob_path(w * 0.45, h * 0.5, w * 0.46, h * 0.44, 11, rng)
        shapes.append(
            f'<path d="{d}" filter="url(#f{i})" opacity="{layer["op"]}" '
            f'transform="rotate({rng.randint(-14, 14)} {w * 0.45} {h * 0.5})"/>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'
        f"<defs>{''.join(filters)}</defs>{''.join(shapes)}</svg>"
    )


def crack_svg(name: str, w: int, h: int, seed: int) -> str:
    """A jagged crack in metal: stroked fissure lines with branches and a highlight."""
    rng = random.Random(seed)

    def jagged(x0: float, y0: float, direction: float, steps: int, length: float):
        pts = [(x0, y0)]
        x, y = x0, y0
        for _ in range(steps):
            a = direction + (rng.random() - 0.5) * 1.1
            x += math.cos(a) * length
            y += math.sin(a) * length * 0.35
            pts.append((x, y))
        return pts

    mid_y = h * 0.5
    main = jagged(w * 0.03, mid_y, 0.12, 9, w * 0.11)
    main_d = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in main)

    # branches springing off two points of the main fissure
    b1_start = main[3]
    b2_start = main[6]
    b1 = jagged(b1_start[0], b1_start[1], -0.9, 3, w * 0.07)
    b2 = jagged(b2_start[0], b2_start[1], 0.95, 3, w * 0.06)
    b1_d = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in b1)
    b2_d = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in b2)

    def layer(d: str, color: str, width: str, extra: str = "") -> str:
        return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
                f'stroke-linejoin="round" stroke-linecap="round"{extra}/>')

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">']
    # light chamfer catching the light, slightly offset from the dark fissure
    out.append(layer(main_d, "#b9a98f", "3.2", ' transform="translate(1.4,-1.1)" opacity="0.6"'))
    out.append(layer(b1_d, "#b9a98f", "1.8", ' transform="translate(1.2,-0.9)" opacity="0.5"'))
    out.append(layer(b2_d, "#b9a98f", "1.6", ' transform="translate(1.2,-0.9)" opacity="0.5"'))
    # the dark fissures
    out.append(layer(main_d, "#33241788", "3.4"))
    out.append(layer(main_d, "#241a12", "1.8"))
    out.append(layer(b1_d, "#241a12", "1.5"))
    out.append(layer(b2_d, "#241a12", "1.4"))
    out.append("</svg>")
    return "".join(out)


def gear_svg(seed: int) -> str:
    """A gear silhouette as one even-odd path (body + teeth + hole), rust-filled."""
    rng = random.Random(seed)
    teeth, r_out, r_in = 12, 100, 74
    subpaths = []
    body = "M " + " L ".join(
        f"{r_in * math.cos(2 * math.pi * i / 48):.1f},{r_in * math.sin(2 * math.pi * i / 48):.1f}"
        for i in range(49)
    ) + " Z"
    subpaths.append(body)
    for i in range(teeth):
        a0 = 2 * math.pi * i / teeth
        tw = 2 * math.pi / teeth
        pts = [
            (r_in * math.cos(a0), r_in * math.sin(a0)),
            (r_out * math.cos(a0 + tw * 0.18), r_out * math.sin(a0 + tw * 0.18)),
            (r_out * math.cos(a0 + tw * 0.52), r_out * math.sin(a0 + tw * 0.52)),
            (r_in * math.cos(a0 + tw * 0.70), r_in * math.sin(a0 + tw * 0.70)),
        ]
        subpaths.append(
            "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f" L {r_in * math.cos(a0 + tw):.1f},{r_in * math.sin(a0 + tw):.1f} Z"
        )
    subpaths.append("M " + " ".join(
        f"{'L ' if i else ''}{28 * math.cos(2 * math.pi * i / 32):.1f},{28 * math.sin(2 * math.pi * i / 32):.1f}"
        for i in range(33)
    ) + " Z")
    _ = rng
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-110 -110 220 220">'
        f'<path d="{" ".join(subpaths)}" fill-rule="evenodd" fill="#5e2f14"/>'
        "</svg>"
    )


def wrench_svg() -> str:
    """Open-end spanner silhouette: outline plus two punched openings, even-odd."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240">'
        '<g transform="rotate(38 120 120)">'
        '<path fill-rule="evenodd" fill="#5e2f14" d="'
        "M96 34 a30 30 0 1 0 24 0 l0 70 a12 12 0 0 1 0 32 l0 70 "
        "a30 30 0 1 0 -24 0 l0 -70 a12 12 0 0 1 0 -32 Z "
        "M108 29 a15 15 0 1 1 0 30 a15 15 0 1 1 0 -30 Z "
        "M108 181 a15 15 0 1 1 0 30 a15 15 0 1 1 0 -30 Z "
        '" />'
        "</g></svg>"
    )


def bolt_svg() -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
        '<path fill-rule="evenodd" fill="#5e2f14" d="'
        "M50 4 90 26 90 74 50 96 10 74 10 26 Z "
        "M50 26 a24 24 0 1 0 0 48 a24 24 0 1 0 0 -48 Z "
        '" />'
        "</svg>"
    )


PALETTES = {
    "fresh": [(0.78, 0.36, 0.12), (0.55, 0.22, 0.07), (0.90, 0.55, 0.20)],   # bright oxide orange
    "deep": [(0.45, 0.19, 0.08), (0.30, 0.13, 0.06), (0.62, 0.30, 0.12)],    # dark brown rust
    "patina": [(0.30, 0.52, 0.47), (0.20, 0.38, 0.35), (0.42, 0.63, 0.55)],  # oxidised copper teal
}

patches = [
    ("rust-1", 320, 220, 11, "fresh"),
    ("rust-2", 300, 260, 23, "deep"),
    ("rust-3", 380, 200, 37, "fresh"),
    ("rust-4", 260, 300, 53, "deep"),
    ("patina-1", 300, 220, 71, "patina"),
]
for name, w, h, seed, pal in patches:
    cols = PALETTES[pal]
    layers = [
        {"bf": "0.055 0.075", "rgb": cols[0], "ar": "1.1", "ab": "-0.18", "op": 0.95},
        {"bf": "0.16 0.11", "rgb": cols[1], "ar": "1.3", "ab": "-0.45", "op": 0.8},
        {"bf": "0.45 0.32", "rgb": cols[2], "ar": "1.6", "ab": "-1.05", "op": 0.6},
    ]
    (OUT / f"{name}.svg").write_text(rust_svg(name, w, h, seed, layers), encoding="utf-8")

for i, seed in enumerate((5, 19)):
    (OUT / f"crack-{i + 1}.svg").write_text(crack_svg(f"crack-{i + 1}", 420, 70, seed), encoding="utf-8")

(OUT / "gear.svg").write_text(gear_svg(3), encoding="utf-8")
(OUT / "wrench.svg").write_text(wrench_svg(), encoding="utf-8")
(OUT / "bolt.svg").write_text(bolt_svg(), encoding="utf-8")

for f in sorted(OUT.iterdir()):
    print(f.name, f.stat().st_size, "B")
