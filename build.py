#!/usr/bin/env python3
"""Builds every ONYX logo SVG from one set of shapes. Run: python3 build.py"""
from math import hypot
from pathlib import Path

import letters

PURPLE, BLUE, BLACK, WHITE = "#9000ff", "#006aff", "#000000", "#ffffff"
OUT = Path(__file__).parent / "svg"

# Big letters. Each one sits in a 500 x 500 tile.
N = "M80 86H231L311 297V86H405V409H256L176 201V409H80Z"
Y = "M106 88H211.5L253 166L295 88H400L303 274V414H203V274Z"
X = "M80 88H191L247 200L301 88H407L318 249L420 414H308L248 301L191 414H80L177 249Z"
DISC = "M84 252a166 166 0 1 0 332 0a166 166 0 1 0 -332 0ZM211 252a39.5 39.5 0 1 0 79 0a39.5 39.5 0 1 0 -79 0Z"

# Small letters: height 51, stroke 9.
H, S = 51, 9
SHAPES = {
    "D": (26.5, H, S, 14, 5), "E": (23, H, S, 19, 20.5), "V": (31.5, H, S, 32, 5.2),
    "L": (25.5, H, S), "O": (26.5, H, S, 12, 2), "P": (25.5, H, S, 14, 5, 34),
    "M": (43, H, S, 5.5, 28.3, 25.7, 4.6, 11.6), "N": (28.5, H, S, 26.4), "T": (28.5, H, S),
}
# Where each letter sits on the disc: letter, angle, center x, center y.
ARC = [
    ("D", -87.6, 123.3, 250.8), ("E", -71.4, 129.5, 215.1), ("V", -53.9, 146.1, 180.7),
    ("E", -36.7, 172.6, 153.3), ("L", -20.5, 203.9, 135.9), ("O", -3.0, 240.2, 127.5),
    ("P", 13.2, 277.2, 129.7), ("M", 33.0, 317.5, 146.9), ("E", 52.7, 348.9, 175.9),
    ("N", 69.7, 367.3, 207.6), ("T", 87.3, 375.7, 246.0),
]


def num(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def contour(points):
    """One closed path, with circular arcs on the rounded corners."""
    out = []
    for i, (x, y, r) in enumerate(points):
        px, py, _ = points[i - 1]
        nx, ny, _ = points[(i + 1) % len(points)]
        op = "L" if out else "M"
        if not r:
            out.append(f"{op}{num(x)} {num(y)}")
            continue
        a, b = hypot(px - x, py - y), hypot(nx - x, ny - y)
        out.append(f"{op}{num(x + (px - x) / a * r)} {num(y + (py - y) / a * r)}"
                   f"A{num(r)} {num(r)} 0 0 1 {num(x + (nx - x) / b * r)} {num(y + (ny - y) / b * r)}")
    return "".join(out) + "Z"


def small(ch):
    return "".join(contour(c) for c in getattr(letters, ch)(*SHAPES[ch]))


def arc_text():
    out = []
    for ch, deg, x, y in ARC:
        w = SHAPES[ch][0]
        out.append(f'<path transform="translate({num(x)} {num(y)}) rotate({num(deg)}) '
                   f'translate({num(-w / 2)} {num(-H / 2)})" d="{small(ch)}"/>')
    return f'<g fill="{BLACK}" fill-rule="evenodd">' + "".join(out) + "</g>"


def path(d, fill, x=0, y=0):
    move = f' transform="translate({num(x)} {num(y)})"' if x or y else ""
    return f'<path{move} fill="{fill}" fill-rule="evenodd" d="{d}"/>'


def rect(x, y, w, h, fill):
    return f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}" fill="{fill}"/>'


def glyphs(spots):
    """The O, N, Y and X at the given tile corners."""
    (ox, oy), (nx, ny), (yx, yy), (xx, xy) = spots
    return (f'<g transform="translate({ox} {oy})">{path(DISC, WHITE)}{arc_text()}</g>'
            + path(N, WHITE, nx, ny) + path(Y, WHITE, yx, yy) + path(X, BLACK, xx, xy))


def mark(o=PURPLE, n=BLUE, bleed=0):
    """The 2 x 2 logo. bleed stretches the colors past the 1000 x 1000 square."""
    s = 500 + bleed
    return (rect(-bleed, -bleed, s, s, o) + rect(500, -bleed, s, s, n)
            + rect(-bleed, 500, s, s, BLACK) + rect(500, 500, s, s, WHITE)
            + glyphs([(0, 0), (500, 0), (0, 500), (500, 500)]))


def name(color):
    """ONYX over DEVELOPMENT, 1090 wide and 517 tall, same letters as the logo."""
    out, x = [], 0
    for d, left, right, top in ((DISC, 84, 416, 86), (N, 80, 405, 86), (Y, 106, 400, 88), (X, 80, 420, 88)):
        out.append(path(d, color, x - left, -top))
        x += right - left + (4 if d is Y else 24)
    width = x - 24
    word = "DEVELOPMENT"
    k = 2.4
    gap = (width / k - sum(SHAPES[c][0] for c in word)) / (len(word) - 1)
    x = 0
    for ch in word:
        out.append(f'<path transform="translate({num(x * k)} 385) scale({k})" fill="{color}" '
                   f'fill-rule="evenodd" d="{small(ch)}"/>')
        x += SHAPES[ch][0] + gap
    return "".join(out), width, 385 + H * k


def save(filename, w, h, body, x=0, y=0):
    (OUT / filename).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{num(x)} {num(y)} {num(w)} {num(h)}" '
        f'role="img" aria-label="ONYX Development">{body}</svg>\n')


def clip(shape, body):
    return f'<clipPath id="c">{shape}</clipPath><g clip-path="url(#c)">{body}</g>'


def main():
    OUT.mkdir(exist_ok=True)
    save("logo-square.svg", 1000, 1000, mark())
    save("logo-rounded.svg", 1000, 1000, clip('<rect width="1000" height="1000" rx="225"/>', mark()))
    save("logo-circle.svg", 1414, 1414, clip('<circle cx="500" cy="500" r="707"/>', mark(bleed=207)), -207, -207)
    save("logo-square-gray.svg", 1000, 1000, mark("#313131", "#5e5e5e"))

    tiles = "".join(rect(i * 500, 0, 500, 500, c) for i, c in enumerate((PURPLE, BLUE, BLACK, WHITE)))
    save("banner.svg", 2000, 500, tiles + glyphs([(0, 0), (500, 0), (1000, 0), (1500, 0)]))

    for bg, color in (("light", BLACK), ("dark", WHITE)):
        text, w, h = name(color)
        # A thin frame keeps the white or black tile visible on the same color background.
        body = (rect(-16, -16, 1032, 1032, color) + mark()
                + f'<g transform="translate(1120 {num(500 - h * 0.8)}) scale(1.6)">{text}</g>')
        save(f"logo-name-on-{bg}.svg", 1120 + w * 1.6 + 32, 1032, body, -16, -16)
        save(f"name-on-{bg}.svg", w, h, text)


if __name__ == "__main__":
    main()
