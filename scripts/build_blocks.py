#!/usr/bin/env python3
"""Build the neo-brutalist SVG blocks for the profile README.

GitHub strips CSS from READMEs, so every styled block is an SVG image.
Edit the text below and re-run: python3 scripts/build_blocks.py
"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
INK, PAPER = "#0D0D0D", "#FFFFFF"
# Developer fonts; an <img> SVG can only use fonts installed on the viewer's machine.
FONT = BODY = "'JetBrains Mono','SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SHADOW = 8  # hard offset shadow, the neo-brutalist signature


def wrap(text, size, width, bold=False):
    """Greedy line wrap by an average glyph width; SVG has no text flow."""
    per = size * 0.62  # monospace: every glyph is ~0.6em
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if len(trial) * per > width and line:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line] if line else lines


def text(x, y, s, size, *, bold=False, fill=INK, anchor="start", lh=1.3, width=None):
    lines = wrap(s, size, width, bold) if width else [s]
    fam, weight = (FONT, 800) if bold else (BODY, 400)
    spans = "".join(
        f'<tspan x="{x}" dy="{0 if i == 0 else round(size * lh)}">{escape(l)}</tspan>'
        for i, l in enumerate(lines)
    )
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}">{spans}</text>'), len(lines)


def box(x, y, w, h, fill, r=4, sw=3):
    return (f'<rect x="{x + SHADOW}" y="{y + SHADOW}" width="{w}" height="{h}" rx="{r}" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>')


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{body}</svg>\n')


def hero():
    w, h = 900, 250
    avatar = base64.b64encode((ASSETS / "avatar-360.png").read_bytes()).decode()
    parts = [box(4, 4, w - 20, h - 20, PAPER),
             box(28, 28, 170, 170, PAPER, r=4, sw=3),
             f'<image x="31" y="31" width="164" height="164" href="data:image/png;base64,{avatar}"/>']
    t, _ = text(236, 104, "ANA DOLIVEIRA", 40, bold=True)
    parts.append(t)
    t, n = text(238, 146, "> marketer who builds the systems behind the marketing_", 16, width=600)
    parts.append(t)
    (ASSETS / "hero.svg").write_text(svg(w, h, "".join(parts), "Ana Doliveira, marketer who builds the systems behind the marketing"))


if __name__ == "__main__":
    hero()
    print("built", sorted(p.name for p in ASSETS.glob("*.svg")))
