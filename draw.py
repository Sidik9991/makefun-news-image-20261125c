#!/usr/bin/env python3
"""The World in One Day — Wednesday 25 November 2026.

Draws entry.png (1024x1024): a pictured broadsheet built to the winner
archetype from the top-1 study — giant serif date masthead, red sub-headline
naming the three leads, a six-number KPI ticker, three big pictured leads
taking a third of the page, twelve small pictured panels, a numbered pin
map plus a dense digest in the bottom band, a DATE CHECK box, and the
certainty key once in the footer. Every text placement is measured; any
overflow is collected and fails the build.
"""

from PIL import Image, ImageDraw, ImageFont

W = 1024
M = 24
CW = W - 2 * M

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (248, 243, 230)
CARD = (255, 253, 246)
INK = (26, 25, 22)
RED = (178, 32, 24)
NAVY = (20, 45, 74)
GOLD = (176, 138, 32)
MUTE = (104, 95, 78)
RULE = (60, 55, 45)

_fonts = {}


def F(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


OVERFLOWS = []


def tw(d, text, font):
    return d.textlength(text, font=font)


def fit_size(d, text, path, max_w, start, floor=8):
    """Largest size <= start whose width fits max_w; records overflow."""
    size = start
    while size > floor and tw(d, text, F(path, size)) > max_w:
        size -= 1
    if tw(d, text, F(path, size)) > max_w:
        OVERFLOWS.append(f"fit: {text!r} still wide at {size}px")
    return size


def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = f"{cur} {w_}".strip()
        if tw(d, trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
            if tw(d, cur, font) > max_w:
                OVERFLOWS.append(f"wrap: word {w_!r} wider than {max_w}")
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, max_w, lh, fill=INK, max_lines=None):
    lines = wrap(d, text, font, max_w)
    if max_lines and len(lines) > max_lines:
        OVERFLOWS.append(f"block: {text!r} needs {len(lines)} lines > {max_lines}")
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh


# ---------------------------------------------------------------- scenes
# Each scene draws into its own image of (w, h) and returns it.

def _grad(w, h, top, bot):
    img = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(img)
    for i in range(h):
        t = i / max(1, h - 1)
        d.line([(0, i), (w, i)], fill=tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3)))
    return img, d


def _stars(d, w, h, n=40, seed=7):
    import random
    rng = random.Random(seed)
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h * 0.7)
        d.point((x, y), fill=(230, 235, 245))


def sc_shenzhou(w, h):
    img, d = _grad(w, h, (8, 14, 38), (30, 52, 96))
    _stars(d, w, h)
    # Earth arc along the bottom
    d.ellipse([-w * 0.3, h * 0.72, w * 1.3, h * 1.75], fill=(38, 92, 158))
    d.arc([-w * 0.3, h * 0.72, w * 1.3, h * 1.75], 180, 360, fill=(140, 190, 235), width=3)
    # Station, upper right: core module + two panel wings
    sx, sy = w * 0.60, h * 0.20
    d.rectangle([sx, sy, sx + w * 0.26, sy + h * 0.09], fill=(205, 210, 218), outline=(120, 128, 140))
    d.rectangle([sx - w * 0.13, sy - h * 0.02, sx - w * 0.02, sy + h * 0.13], fill=(38, 70, 165))
    d.rectangle([sx + w * 0.28, sy - h * 0.02, sx + w * 0.39, sy + h * 0.13], fill=(38, 70, 165))
    d.ellipse([sx + w * 0.10, sy + h * 0.015, sx + w * 0.16, sy + h * 0.075], fill=(240, 200, 90))
    # Capsule approaching from lower left, dotted path to the station
    cx, cy = w * 0.30, h * 0.52
    for t in range(0, 101, 7):
        tt = t / 100
        px = cx + (sx - cx) * tt
        py = cy + (sy + 6 - cy) * tt - 26 * tt * (1 - tt) * 2
        d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=(170, 200, 240))
    d.polygon([(cx - 18, cy + 16), (cx + 18, cy + 16), (cx + 9, cy - 19), (cx - 9, cy - 19)], fill=(225, 228, 233), outline=(130, 138, 150))
    d.ellipse([cx - 6, cy - 8, cx + 6, cy + 4], fill=(90, 140, 200))
    # Pakistan flag chip: green field, white band, crescent
    fx, fy, fw, fh = w * 0.06, h * 0.10, 44, 30
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(1, 102, 51), outline=(240, 240, 240))
    d.rectangle([fx, fy, fx + fw * 0.25, fy + fh], fill=(245, 245, 245))
    d.ellipse([fx + fw * 0.42, fy + fh * 0.22, fx + fw * 0.78, fy + fh * 0.78], fill=(245, 245, 245))
    d.ellipse([fx + fw * 0.52, fy + fh * 0.18, fx + fw * 0.84, fy + fh * 0.74], fill=(1, 102, 51))
    return img


def sc_tariffs(w, h):
    img, d = _grad(w, h, (168, 198, 220), (226, 232, 226))
    # Sea
    d.rectangle([0, h * 0.68, w, h], fill=(44, 96, 138))
    for i in range(4):
        yy = h * (0.76 + i * 0.07)
        d.arc([w * (0.04 + i * 0.05), yy, w * (0.30 + i * 0.05), yy + 7], 0, 180, fill=(150, 195, 225), width=2)
    # Container ship: hull + stacked boxes
    hx, hy = w * 0.10, h * 0.60
    d.polygon([(hx, hy), (hx + w * 0.62, hy), (hx + w * 0.55, hy + h * 0.13), (hx + w * 0.06, hy + h * 0.13)], fill=(38, 42, 52))
    cols = [(196, 70, 52), (52, 110, 178), (228, 158, 44), (66, 148, 96), (150, 84, 160)]
    bw, bh = w * 0.115, h * 0.105
    for r in range(3):
        for c in range(5):
            x0 = hx + w * 0.05 + c * (bw + 2)
            y0 = hy - (r + 1) * (bh + 2)
            d.rectangle([x0, y0, x0 + bw, y0 + bh], fill=cols[(r * 5 + c) % 5], outline=(30, 30, 30))
    d.rectangle([hx + w * 0.50, hy - 4 * (bh + 2), hx + w * 0.575, hy], fill=(215, 218, 222), outline=(90, 90, 90))
    # Crane silhouette at right
    gx = w * 0.82
    d.line([(gx, h * 0.68), (gx, h * 0.16)], fill=(40, 44, 54), width=5)
    d.line([(gx, h * 0.16), (gx + w * 0.15, h * 0.16)], fill=(40, 44, 54), width=5)
    d.line([(gx + w * 0.10, h * 0.16), (gx + w * 0.10, h * 0.30)], fill=(40, 44, 54), width=2)
    # Tariff stamp, bottom-left over the water, clear of chip and hull
    d.rectangle([w * 0.03, h * 0.76, w * 0.45, h * 0.97], outline=RED, width=4)
    f = F(SANS_B, int(h * 0.115))
    label = "+TARIFF"
    d.text((w * 0.24 - tw(d, label, f) / 2, h * 0.815), label, font=f, fill=RED)
    return img


def _chart_scene(w, h, points, color, bg_top, bg_bot, label=None):
    img, d = _grad(w, h, bg_top, bg_bot)
    for i in range(1, 4):
        yy = h * i / 4
        d.line([(0, yy), (w, yy)], fill=(255, 255, 255), width=1)
    pts = [(w * px, h * py) for px, py in points]
    d.line(pts, fill=color, width=max(3, h // 28), joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex - 12, ey - 7), (ex - 10, ey + 8)], fill=color)
    if label:
        f = F(SANS_B, int(h * 0.20))
        d.text((w * 0.05, h * 0.74), label, font=f, fill=color)
    return img


def sc_kospi(w, h):
    pts = [(0.03, 0.18), (0.22, 0.26), (0.40, 0.22), (0.55, 0.44), (0.72, 0.58), (0.86, 0.74), (0.96, 0.88)]
    return _chart_scene(w, h, pts, (232, 60, 44), (26, 26, 34), (52, 40, 44), label="-6.2%")


def sc_wallst(w, h):
    img, d = _grad(w, h, (30, 44, 66), (96, 116, 140))
    # Skyline
    import random
    rng = random.Random(11)
    x = 0
    while x < w:
        bw = rng.uniform(w * 0.05, w * 0.10)
        bh = rng.uniform(h * 0.28, h * 0.55)
        d.rectangle([x, h - bh, x + bw, h], fill=(16, 22, 34))
        for wy in range(int(h - bh) + 5, h - 6, 9):
            for wx in range(int(x) + 4, int(x + bw) - 4, 8):
                if rng.random() < 0.5:
                    d.point((wx, wy), fill=(240, 205, 110))
        x += bw + 2
    # Whipsaw line: plunge, then recovery above the start
    pts = [(w * 0.03, h * 0.34), (w * 0.30, h * 0.40), (w * 0.52, h * 0.80), (w * 0.70, h * 0.62), (w * 0.96, h * 0.22)]
    d.line(pts, fill=(74, 210, 120), width=max(3, h // 26), joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex - 13, ey + 2), (ex - 6, ey + 12)], fill=(74, 210, 120))
    return img


def sc_factory(w, h):
    img, d = _grad(w, h, (196, 214, 226), (232, 228, 208))
    gy = h * 0.86
    d.rectangle([0, gy, w, h], fill=(150, 138, 112))
    # Factory block + chimneys
    d.rectangle([w * 0.10, h * 0.42, w * 0.66, gy], fill=(148, 120, 96), outline=(90, 74, 56))
    for cx in (0.20, 0.34):
        d.rectangle([w * cx, h * 0.16, w * cx + w * 0.07, h * 0.42], fill=(120, 96, 74), outline=(90, 74, 56))
        d.ellipse([w * cx - 2, h * 0.06, w * cx + w * 0.10, h * 0.18], fill=(225, 225, 225))
    for r in range(2):
        for c in range(5):
            d.rectangle([w * (0.14 + c * 0.10), h * (0.50 + r * 0.16), w * (0.20 + c * 0.10), h * (0.60 + r * 0.16)], fill=(250, 226, 150))
    # Rising wage arrow + tag
    d.line([(w * 0.70, h * 0.74), (w * 0.93, h * 0.30)], fill=(30, 140, 70), width=max(3, h // 22))
    d.polygon([(w * 0.93, h * 0.30), (w * 0.845, h * 0.315), (w * 0.915, h * 0.40)], fill=(30, 140, 70))
    f = F(SANS_B, int(h * 0.16))
    d.text((w * 0.68, h * 0.80), "+36%", font=f, fill=(30, 120, 62))
    return img


def sc_gaza(w, h):
    img, d = _grad(w, h, (214, 150, 96), (120, 84, 84))
    d.ellipse([w * 0.78, h * 0.08, w * 0.94, h * 0.30], fill=(246, 214, 150))
    # Apartment blocks
    for (bx, bw_, bh) in [(0.04, 0.20, 0.52), (0.27, 0.16, 0.40), (0.55, 0.22, 0.58), (0.80, 0.17, 0.44)]:
        d.rectangle([w * bx, h - h * bh, w * (bx + bw_), h], fill=(52, 44, 44))
        for wy in range(int(h - h * bh) + 5, h - 7, 10):
            for wx in range(int(w * bx) + 4, int(w * (bx + bw_)) - 4, 9):
                d.point((wx, wy), fill=(238, 200, 130))
    # Smoke plume over the third block
    for i, (px, py, r) in enumerate([(0.62, 0.30, 16), (0.68, 0.20, 22), (0.76, 0.12, 27)]):
        d.ellipse([w * px - r, h * py - r * 0.6, w * px + r, h * py + r * 0.6], fill=(88, 82, 84))
    return img


def sc_port(w, h):
    img, d = _grad(w, h, (30, 40, 58), (86, 92, 104))
    d.rectangle([0, h * 0.74, w, h], fill=(18, 34, 52))
    # Ship hull
    d.polygon([(w * 0.06, h * 0.70), (w * 0.52, h * 0.70), (w * 0.46, h * 0.80), (w * 0.12, h * 0.80)], fill=(24, 26, 32))
    d.rectangle([w * 0.30, h * 0.56, w * 0.40, h * 0.70], fill=(52, 56, 66))
    # Gantry cranes
    for gx in (0.60, 0.80):
        d.line([(w * gx, h * 0.74), (w * gx, h * 0.14)], fill=(12, 14, 18), width=5)
        d.line([(w * gx, h * 0.14), (w * (gx + 0.17), h * 0.14)], fill=(12, 14, 18), width=5)
        d.line([(w * (gx + 0.12), h * 0.14), (w * (gx + 0.12), h * 0.34)], fill=(12, 14, 18), width=2)
    # Smoke column
    for i, (px, py, r) in enumerate([(0.36, 0.44, 12), (0.40, 0.32, 17), (0.45, 0.20, 22)]):
        d.ellipse([w * px - r, h * py - r * 0.6, w * px + r, h * py + r * 0.6], fill=(70, 68, 72))
    return img


def sc_sudan(w, h):
    img, d = _grad(w, h, (170, 200, 228), (238, 214, 160))
    d.rectangle([0, h * 0.70, w, h], fill=(206, 168, 96))
    d.ellipse([w * 0.84, h * 0.06, w * 0.97, h * 0.24], fill=(250, 226, 140))
    # Acacia tree
    tx = w * 0.16
    d.line([(tx, h * 0.98), (tx, h * 0.52)], fill=(96, 70, 40), width=5)
    d.line([(tx, h * 0.66), (tx - w * 0.07, h * 0.52)], fill=(96, 70, 40), width=3)
    d.line([(tx, h * 0.66), (tx + w * 0.07, h * 0.52)], fill=(96, 70, 40), width=3)
    d.ellipse([tx - w * 0.15, h * 0.38, tx + w * 0.15, h * 0.55], fill=(86, 120, 60))
    # Two drones
    for (dx, dy, s) in [(0.58, 0.26, 1.0), (0.78, 0.40, 0.7)]:
        cx, cy = w * dx, h * dy
        d.line([(cx - 16 * s, cy), (cx + 16 * s, cy)], fill=(30, 32, 38), width=3)
        d.line([(cx, cy - 8 * s), (cx, cy + 10 * s)], fill=(30, 32, 38), width=3)
        for ex in (-16, 16):
            d.ellipse([cx + ex * s - 5, cy - 8 * s, cx + ex * s + 5, cy - 3 * s], outline=(30, 32, 38), width=2)
        d.ellipse([cx - 4 * s, cy - 3 * s, cx + 4 * s, cy + 4 * s], fill=(30, 32, 38))
    return img


def sc_libya(w, h):
    img, d = _grad(w, h, (140, 178, 205), (70, 120, 160))
    d.rectangle([0, h * 0.55, w, h], fill=(36, 84, 128))
    for i in range(3):
        yy = h * (0.66 + i * 0.11)
        d.arc([w * (0.05 + i * 0.07), yy, w * (0.30 + i * 0.07), yy + 8], 0, 180, fill=(150, 200, 235), width=2)
    # Corvette silhouette
    hx, hy = w * 0.30, h * 0.52
    d.polygon([(hx, hy), (hx + w * 0.44, hy), (hx + w * 0.38, hy + h * 0.10), (hx + w * 0.05, hy + h * 0.10)], fill=(40, 46, 56))
    d.rectangle([hx + w * 0.16, hy - h * 0.10, hx + w * 0.30, hy], fill=(40, 46, 56))
    d.line([(hx + w * 0.34, hy), (hx + w * 0.34, hy - h * 0.20)], fill=(40, 46, 56), width=3)
    d.line([(hx + w * 0.06, hy - h * 0.02), (hx - w * 0.02, hy - h * 0.08)], fill=(40, 46, 56), width=3)
    # Three sea drones closing in, with wakes
    for (dx, dy) in [(0.10, 0.78), (0.20, 0.88), (0.60, 0.84)]:
        cx, cy = w * dx, h * dy
        d.polygon([(cx - 12, cy), (cx + 12, cy), (cx + 5, cy - 6), (cx - 5, cy - 6)], fill=(20, 24, 30))
        d.line([(cx - 16, cy + 4), (cx + 16, cy + 4)], fill=(190, 220, 245), width=2)
    return img


def sc_ebola(w, h):
    img, d = _grad(w, h, (186, 210, 224), (226, 232, 220))
    # Hospital
    d.rectangle([w * 0.14, h * 0.36, w * 0.58, h * 0.94], fill=(242, 242, 240), outline=(120, 124, 128))
    d.rectangle([w * 0.10, h * 0.28, w * 0.62, h * 0.36], fill=(198, 70, 56))
    cx, cy = w * 0.36, h * 0.60
    d.rectangle([cx - 5, cy - 16, cx + 5, cy + 16], fill=RED)
    d.rectangle([cx - 16, cy - 5, cx + 16, cy + 5], fill=RED)
    for r in range(2):
        for c in range(3):
            d.rectangle([w * (0.19 + c * 0.11), h * (0.42 + r * 0.36), w * (0.25 + c * 0.11), h * (0.52 + r * 0.36)], outline=(120, 124, 128))
    # Helicopter
    hx, hy = w * 0.76, h * 0.26
    d.ellipse([hx - 20, hy - 9, hx + 22, hy + 10], fill=(52, 84, 120))
    d.polygon([(hx + 20, hy), (hx + 44, hy - 5), (hx + 44, hy + 3), (hx + 20, hy + 5)], fill=(52, 84, 120))
    d.line([(hx - 30, hy - 14), (hx + 30, hy - 14)], fill=(30, 34, 40), width=3)
    d.line([(hx + 44, hy - 12), (hx + 44, hy + 2)], fill=(30, 34, 40), width=2)
    d.line([(hx - 12, hy + 12), (hx + 12, hy + 12)], fill=(30, 34, 40), width=2)
    return img


def sc_pope(w, h):
    img, d = _grad(w, h, (196, 206, 224), (236, 228, 204))
    cx = w * 0.5
    # Dome of St Peter's
    d.pieslice([cx - w * 0.20, h * 0.16, cx + w * 0.20, h * 0.86], 180, 360, fill=(120, 128, 138))
    for i in range(-2, 3):
        d.line([(cx + i * w * 0.07, h * 0.24), (cx + i * w * 0.085, h * 0.52)], fill=(90, 98, 110), width=2)
    d.rectangle([cx - w * 0.035, h * 0.10, cx + w * 0.035, h * 0.20], fill=(120, 128, 138))
    d.line([(cx, h * 0.02), (cx, h * 0.11)], fill=(70, 74, 82), width=3)
    d.line([(cx - 5, h * 0.05), (cx + 5, h * 0.05)], fill=(70, 74, 82), width=3)
    # Facade + colonnade arms
    d.rectangle([cx - w * 0.30, h * 0.52, cx + w * 0.30, h * 0.94], fill=(206, 192, 168), outline=(150, 138, 116))
    for i in range(6):
        x0 = cx - w * 0.27 + i * w * 0.10
        d.rectangle([x0, h * 0.58, x0 + w * 0.035, h * 0.94], fill=(226, 214, 192), outline=(150, 138, 116))
    return img


def sc_ucl(w, h):
    img, d = _grad(w, h, (16, 26, 54), (30, 90, 52))
    d.rectangle([0, h * 0.62, w, h], fill=(34, 118, 58))
    d.line([(0, h * 0.62), (w, h * 0.62)], fill=(230, 240, 230), width=2)
    d.ellipse([w * 0.36, h * 0.55, w * 0.64, h * 0.80], outline=(230, 240, 230), width=2)
    # Starball ring
    import math
    cx, cy, R = w * 0.5, h * 0.30, w * 0.20
    for i in range(8):
        a = 2 * math.pi * i / 8
        sx, sy = cx + R * math.cos(a), cy + R * 0.62 * math.sin(a)
        d.polygon([(sx, sy - 6), (sx + 2, sy - 1), (sx + 6, sy - 1), (sx + 3, sy + 2), (sx + 4, sy + 6), (sx, sy + 3), (sx - 4, sy + 6), (sx - 3, sy + 2), (sx - 6, sy - 1), (sx - 2, sy - 1)], fill=(240, 244, 250))
    # Ball
    bx, by, br = w * 0.5, h * 0.70, h * 0.13
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(245, 245, 245), outline=(40, 40, 40))
    d.polygon([(bx - 5, by - 5), (bx + 5, by - 5), (bx + 8, by + 3), (bx, by + 8), (bx - 8, by + 3)], fill=(30, 30, 34))
    return img


def sc_solomon(w, h):
    img, d = _grad(w, h, (150, 200, 226), (70, 140, 180))
    d.rectangle([0, h * 0.66, w, h], fill=(40, 110, 158))
    # Island
    d.ellipse([w * 0.16, h * 0.52, w * 0.84, h * 0.80], fill=(238, 220, 160))
    d.ellipse([w * 0.24, h * 0.46, w * 0.76, h * 0.70], fill=(86, 148, 84))
    # Palm
    px, py = w * 0.62, h * 0.56
    d.line([(px, py + h * 0.16), (px + 4, py)], fill=(110, 84, 50), width=4)
    import math
    for a in (200, 250, 300, 340):
        ex = px + 4 + 20 * math.cos(math.radians(a))
        ey = py + 12 * math.sin(math.radians(a))
        d.line([(px + 4, py), (ex, ey)], fill=(52, 120, 60), width=3)
    # Two flags on poles
    for (fx, cols) in [(0.16, None), (0.30, None)]:
        x0 = w * fx
        d.line([(x0, h * 0.60), (x0, h * 0.16)], fill=(60, 56, 50), width=3)
    # Australia: blue field, white dots
    d.rectangle([w * 0.16, h * 0.16, w * 0.28, h * 0.32], fill=(24, 44, 124))
    for (dx, dy) in [(0.03, 0.04), (0.08, 0.10), (0.05, 0.12), (0.10, 0.03)]:
        d.ellipse([w * (0.16 + dx) - 2, h * (0.16 + dy) - 2, w * (0.16 + dx) + 2, h * (0.16 + dy) + 2], fill=(245, 245, 245))
    # Solomon Islands: diagonal yellow band on green/blue
    d.polygon([(w * 0.30, h * 0.16), (w * 0.42, h * 0.16), (w * 0.30, h * 0.32)], fill=(40, 130, 76))
    d.polygon([(w * 0.42, h * 0.16), (w * 0.42, h * 0.32), (w * 0.30, h * 0.32)], fill=(36, 84, 150))
    d.line([(w * 0.30, h * 0.32), (w * 0.42, h * 0.16)], fill=(250, 205, 40), width=3)
    return img


def sc_lakers(w, h):
    img, d = _grad(w, h, (52, 32, 92), (88, 56, 130))
    # Backboard + hoop
    d.rectangle([w * 0.36, h * 0.10, w * 0.64, h * 0.34], fill=(238, 240, 244), outline=(30, 30, 36), width=2)
    d.rectangle([w * 0.44, h * 0.18, w * 0.56, h * 0.32], outline=RED, width=2)
    d.ellipse([w * 0.44, h * 0.32, w * 0.56, h * 0.38], outline=(240, 130, 40), width=3)
    for i in range(4):
        x0 = w * (0.45 + i * 0.03)
        d.line([(x0, h * 0.36), (x0 + 2, h * 0.48)], fill=(230, 230, 235), width=1)
    # Ball dropping in
    bx, by, br = w * 0.5, h * 0.30, h * 0.085
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(232, 126, 44), outline=(120, 60, 20))
    d.arc([bx - br, by - br, bx + br, by + br], 0, 360, fill=(120, 60, 20))
    d.line([(bx - br, by), (bx + br, by)], fill=(120, 60, 20), width=1)
    # Court floor + LA gold band
    d.rectangle([0, h * 0.78, w, h], fill=(196, 148, 84))
    d.rectangle([0, h * 0.78, w, h * 0.84], fill=(250, 190, 40))
    f = F(SANS_B, int(h * 0.15))
    d.text((w * 0.06, h * 0.82), "LA", font=f, fill=(52, 32, 92))
    return img


def sc_iraq(w, h):
    img, d = _grad(w, h, (204, 196, 168), (232, 222, 196))
    cx = w * 0.5
    # Pediment + columns (courthouse)
    d.polygon([(cx - w * 0.34, h * 0.30), (cx + w * 0.34, h * 0.30), (cx, h * 0.10)], fill=(168, 152, 120), outline=(110, 98, 72))
    d.rectangle([cx - w * 0.34, h * 0.30, cx + w * 0.34, h * 0.36], fill=(188, 172, 138))
    for i in range(5):
        x0 = cx - w * 0.28 + i * w * 0.13
        d.rectangle([x0, h * 0.36, x0 + w * 0.05, h * 0.78], fill=(222, 210, 182), outline=(140, 126, 96))
    d.rectangle([cx - w * 0.36, h * 0.78, cx + w * 0.36, h * 0.84], fill=(168, 152, 120))
    d.rectangle([cx - w * 0.40, h * 0.84, cx + w * 0.40, h * 0.90], fill=(188, 172, 138))
    # Scales above the pediment
    d.line([(cx, h * 0.015), (cx, h * 0.075)], fill=(90, 80, 60), width=2)
    d.line([(cx - 12, h * 0.03), (cx + 12, h * 0.03)], fill=(90, 80, 60), width=2)
    for sgn in (-1, 1):
        px = cx + sgn * 12
        d.polygon([(px - 6, h * 0.055), (px + 6, h * 0.055), (px, h * 0.035)], outline=(90, 80, 60))
    return img


# ---------------------------------------------------------------- pin map
# Coarse world landmass spans on a 56 x 17 cell grid (row, first, last cell).
LAND = [
    (0, [(6, 11), (30, 33), (38, 52)]),
    (1, [(2, 5), (7, 15), (28, 30), (31, 52)]),
    (2, [(7, 16), (26, 31), (32, 52)]),
    (3, [(8, 17), (26, 32), (33, 51)]),
    (4, [(8, 17), (26, 33), (34, 48), (50, 51)]),
    (5, [(8, 16), (27, 33), (35, 49)]),
    (6, [(8, 15), (26, 34), (37, 42), (43, 49)]),
    (7, [(9, 13), (26, 35), (38, 41), (44, 47)]),
    (8, [(17, 19), (26, 35), (38, 40), (44, 46)]),
    (9, [(17, 20), (27, 35), (44, 47)]),
    (10, [(17, 21), (27, 34), (45, 50)]),
    (11, [(18, 22), (28, 34), (45, 51)]),
    (12, [(18, 22), (28, 33)]),
    (13, [(19, 22), (29, 33), (46, 50)]),
    (14, [(19, 21), (29, 32), (45, 51)]),
    (15, [(19, 21), (30, 32), (46, 50)]),
    (16, [(20, 21), (53, 54)]),
]
# (number, lon, lat, dx_px, dy_px)
PINS = [
    (1, 100, 41, 0, 0), (2, -77, 39, -4, 5), (3, -74, 41, 6, -6),
    (4, 127, 37, 0, 0), (5, 90, 24, 0, 0), (6, 34, 31, -3, 0),
    (7, 43, 15, 3, -2), (8, 34, 12, -5, 4), (9, 20, 32, 0, 0),
    (10, 29, 2, 0, 0), (11, 12.5, 42, 5, 5), (12, 11.6, 48, -6, -5),
    (13, 160, -9.6, 0, 0), (14, -118, 34, 0, 0), (15, 44, 33, 4, 0),
]


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(228, 233, 226), outline=RULE)
    cols, rows = 56, 17
    cw_, ch_ = w / cols, h / rows
    for r, spans in LAND:
        for a, b in spans:
            for c in range(a, b + 1):
                cx = x0 + (c + 0.5) * cw_
                cy = y0 + (r + 0.5) * ch_
                d.ellipse([cx - 2.7, cy - 2.7, cx + 2.7, cy + 2.7], fill=(110, 128, 108))
    f = F(SANS_B, 9)
    for num, lon, lat, dx, dy in PINS:
        px = x0 + (lon + 170) / 360 * w + dx
        py = y0 + (75 - lat) / 130 * h + dy
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 253, 246), width=1)
        label = str(num)
        d.text((px - tw(d, label, f) / 2, py - 5.5), label, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- page

def chip(d, x, y, text, fill_bg, fill_fg, font):
    w_ = tw(d, text, font) + 12
    d.rectangle([x, y, x + w_, y + 17], fill=fill_bg)
    d.text((x + 6, y + 2.5), text, font=font, fill=fill_fg)
    return w_


def main():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.line([(M, 10), (W - M, 10)], fill=INK, width=3)
    brand = "T H E   W O R L D   I N   O N E   D A Y"
    fb = F(SANS_B, 15)
    d.text(((W - tw(d, brand, fb)) / 2, 16), brand, font=fb, fill=NAVY)
    date = "Wednesday 25 November 2026"
    ds = fit_size(d, date, SERIF_B, CW, 62)
    fd = F(SERIF_B, ds)
    d.text(((W - tw(d, date, fd)) / 2, 38), date, font=fd, fill=INK)
    sub = "SHENZHOU-24 DOCKS WITH PAKISTAN'S FIRST ASTRONAUT  ·  US PROPOSES TARIFFS ON 14 PARTNERS  ·  KOSPI CRASHES 6.2%"
    fs = F(SERIF_B, 16)
    y = text_block(d, M, 108, sub, fs, CW, 21, fill=RED, max_lines=2)
    d.line([(M, 146), (W - M, 146)], fill=INK, width=2)

    # ---- KPI ticker (six checkable numbers)
    d.rectangle([M, 152, W - M, 184], fill=NAVY)
    kpi = "KOSPI -6.2% · 4,697.51   |   DOW 50,182.95 +0.33%   |   S&P 500 7,182.78   |   NASDAQ 23,585.80   |   WTI $84.08 +2.47%   |   EBOLA 11,955 CASES"
    fk = F(SANS_B, fit_size(d, kpi, SANS_B, CW - 20, 15))
    d.text(((W - tw(d, kpi, fk)) / 2, 160), kpi, font=fk, fill=(245, 240, 225))

    # ---- leads: band 192..520 = 328px = 32.0% of the page
    leads = [
        (sc_shenzhou, "1", "EAST ASIA", "Shenzhou-24 docks at Tiangong",
         "Launched 00:18 UTC, docked 03:56; Ali is the first Pakistani in orbit."),
        (sc_tariffs, "2", "NORTH AMERICA", "US proposes tariffs on 14 partners",
         "Section 301 'excess capacity' duties: China +20%; EU, Japan, Korea 15%."),
        (sc_kospi, "3", "EAST ASIA", "Kospi crashes 6.2% in chip rout",
         "Samsung -9.9%, SK Hynix -11.1%; Nikkei -2.78%, Shanghai -2.03%."),
    ]
    lead_geo = [(M, 388), (420, 290), (718, 282)]
    LY, LH, SCENE_H = 192, 328, 188
    for (fn, num, region, head, line), (x, w_) in zip(leads, lead_geo):
        d.rectangle([x, LY, x + w_, LY + LH], fill=CARD, outline=RULE)
        img.paste(fn(w_ - 2, SCENE_H), (x + 1, LY + 1))
        chip(d, x + 8, LY + 8, region, NAVY, (245, 240, 225), F(SANS_B, 10))
        d.ellipse([x + w_ - 30, LY + 8, x + w_ - 8, LY + 30], fill=RED)
        fn9 = F(SANS_B, 12)
        d.text((x + w_ - 19 - tw(d, num, fn9) / 2, LY + 13), num, font=fn9, fill=(255, 255, 255))
        y2 = text_block(d, x + 10, LY + SCENE_H + 10, head, F(SERIF_B, 24), w_ - 20, 28.5, max_lines=2)
        text_block(d, x + 10, y2 + 4, line, F(SANS, 14), w_ - 20, 19, fill=(52, 48, 42), max_lines=3)

    # ---- small panels: 2 rows x 6, band 528..776
    panels = [
        (sc_wallst, "4", "WALL ST WHIPSAW CLOSE", "Dow erases 1,100-pt plunge to end +0.33%"),
        (sc_factory, "5", "GARMENT WAGE UP 36%", "Minimum pay rises to 17,000 taka a month"),
        (sc_gaza, "6", "GAZA STRIKE KILLS HAMAS CHIEF", "Abuelouf dies with wife, two children in Shati"),
        (sc_port, "7", "COALITION STRIKES HODEIDAH", "Port hit overnight; 4 drones downed at Ras Tanura"),
        (sc_sudan, "8", "RSF DRONES KILL 19 IN SUDAN", "Damazin strike; Roseires dam power targeted"),
        (sc_libya, "9", "UKRAINE SINKS RUSSIAN CORVETTE", "Sea drones off Benghazi; Libya vows retaliation"),
        (sc_ebola, "10", "EBOLA MEDICS FLOWN OUT", "UN evacuates 10 from Ituri; 11,955 cases"),
        (sc_pope, "11", "POPE LAMENTS COP31 FAILURE", "Leo XIV addresses his Wednesday audience"),
        (sc_ucl, "12", "LILLE STUN BAYERN 2-1", "PSG held 2-2 by Roma on matchday five"),
        (sc_solomon, "13", "SOLOMONS TREATY SIGNED", "Pact bars any foreign base in the islands"),
        (sc_lakers, "14", "LAKERS BEAT THE JAZZ", "Doncic scores 28 in LA's 11th win"),
        (sc_iraq, "15", "IRAQ COURT BACKS BAGHDAD", "Federal troops, oil audit allowed in Kurdistan"),
    ]
    GY, PH, PGAP = 528, 120, 8
    pw = (CW - 5 * PGAP) // 6
    for i, (fn, num, head, line) in enumerate(panels):
        r, c = divmod(i, 6)
        x = M + c * (pw + PGAP)
        y0 = GY + r * (PH + PGAP)
        d.rectangle([x, y0, x + pw, y0 + PH], fill=CARD, outline=RULE)
        img.paste(fn(pw - 2, 44), (x + 1, y0 + 1))
        d.ellipse([x + pw - 20, y0 + 4, x + pw - 4, y0 + 20], fill=RED)
        fn8 = F(SANS_B, 9)
        d.text((x + pw - 12 - tw(d, num, fn8) / 2, y0 + 7), num, font=fn8, fill=(255, 255, 255))
        y2 = text_block(d, x + 6, y0 + 49, head, F(SANS_B, 12), pw - 12, 14.5, max_lines=2)
        text_block(d, x + 6, y2 + 2, line, F(SANS, 10.5 if False else 10), pw - 12, 12.5, fill=(52, 48, 42), max_lines=3)

    # ---- bottom band 784..950: pin map left, digest right
    BY = 784
    draw_map(d, M, BY, 380, 166)
    fm = F(SANS_B, 10)
    cap = "WHERE IT HAPPENED - pins match the pictured stories"
    d.rectangle([M + 3, BY + 148, M + 9 + tw(d, cap, fm), BY + 164], fill=(228, 233, 226))
    d.text((M + 6, BY + 150), cap, font=fm, fill=NAVY)
    DX = 416
    d.text((DX, BY), "THE REST OF THE DAY - 20 MORE DATED STORIES", font=F(SANS_B, 13), fill=NAVY)
    d.text((DX, BY + 18), "N AMERICA 9 · EUROPE 8 · M EAST 4 · E ASIA 4 · S ASIA 4 · AFRICA 3 · OCEANIA 2 · S AMERICA 1", font=F(SANS_B, 10), fill=MUTE)
    digest = [
        ("N.AM", "US charges 800+ in anti-scam sweep"), ("EUR", "Hungary-Ukraine 'fresh start' talks"),
        ("N.AM", "Army destroys last lead-azide stocks"), ("EUR", "Drone kills 1 on Kharkiv minibus"),
        ("N.AM", "Coast Guard recovers 6 from crash"), ("EUR", "London Museum reopens in market hall"),
        ("N.AM", "HP +10.79%, S&P 500's best of day"), ("EUR", "Atletico 2-0 Viking; Villarreal win"),
        ("N.AM", "Core PCE inflation prints 3.3%"), ("EUR", "Sporting 2-2 Man United, UCL card"),
        ("N.AM", "WTI $84.08; VIX closes at 28.29"), ("M.E", "Houthis claim Saudi refinery attack"),
        ("S.AM", "Brazil listed: Embraer jets, sugar"), ("S.AS", "Pakistan fetes first astronaut"),
        ("EUR", "Hungary PM visits Mukachevo"), ("S.AS", "India-Malaysia joint field drills"),
        ("S.AS", "Nifty +1.85%, Asia's only riser"), ("E.AS", "Shenzhou-23 crew to ride 24 home"),
        ("E.AS", "Hong Kong: year since deadly fire"), ("OCE", "Australia CPI 4.9% dashes cut hopes"),
    ]
    fdg, fdgb = F(SANS, 11), F(SANS_B, 11)
    col_w = (W - M - DX - 12) // 2
    for i, (tag, line) in enumerate(digest):
        col, row = divmod(i, 10)
        x = DX + col * (col_w + 12)
        y0 = BY + 40 + row * 13.2
        d.text((x, y0), tag, font=fdgb, fill=RED)
        tx = x + tw(d, tag, fdgb) + 5
        if tx + tw(d, line, fdg) > x + col_w:
            OVERFLOWS.append(f"digest: {line!r} too wide")
        d.text((tx, y0), line, font=fdg, fill=INK)

    # ---- DATE CHECK box 958..994
    d.rectangle([M, 958, W - M, 994], fill=(250, 246, 232), outline=RED, width=2)
    dc = ("DATE CHECK - held back as other days' news: Chen Jining probe & Baghdad takeover order (24 Nov) · "
          "Villavicencio car bomb (23 Nov) · Fiji disaster declaration (18 Nov) · Hormuz tanker claims (23-24 Nov) · "
          "COP31 collapse itself (22 Nov) · Real Madrid 5-1 PSV (24 Nov)")
    text_block(d, M + 10, 964, dc, F(SANS, 11), CW - 20, 14, fill=(70, 40, 30), max_lines=2)

    # ---- footer: certainty key once + sources
    foot = "CERTAINTY KEY - every story dated Wed 25 Nov 2026 and checked against that day's reporting; claims attributed in line."
    ff = F(SANS, 10)
    if tw(d, foot, ff) > CW:
        OVERFLOWS.append("footer too wide")
    d.text((M, 1002), foot, font=ff, fill=MUTE)
    src = "Sources: Reuters · AP · CNBC · Xinhua · WSJ · Yonhap · UEFA · ABS"
    d.text((W - M - tw(d, src, ff), 1002), src, font=ff, fill=MUTE)

    if OVERFLOWS:
        print("OVERFLOW WARNINGS:")
        for o in OVERFLOWS:
            print(" -", o)
        raise SystemExit(1)
    img.save("entry.png")
    print("entry.png written, zero overflow warnings")


if __name__ == "__main__":
    main()
