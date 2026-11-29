#!/usr/bin/env python3
"""Draw entry.png for news-image-20261129 (Sunday 29 November 2026).

Fresh implementation of the locked winner-template concept
(CONCEPT.md + winners-study-2026-11-25.md): giant date masthead,
numbers strip, region chips, UTC strip, 3 lead + 10 medium
illustrated cards, world map with numbered pins, ALSO ON 14-33,
BY THE NUMBERS, DATE CHECK. 33 stories, all numbered 1..33.

Facts: research-v1.md (verified 29 Nov ~07:15 WIB from Reuters,
BBC, AP, Guardian, USA Today, Adobe, Japan Times, TNT Sports,
The Hindu). Deterministic: fixed seed, no network, no clock.
Writes /output/entry.png when /output exists, else entry.png
next to this file.
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (22, 22, 22)
GREY = (110, 105, 92)
CARD = (255, 255, 255)
BORDER = (198, 190, 170)
RED = (139, 30, 30)
NAVY = (26, 38, 66)
GOLD = (201, 162, 39)
GREEN = (34, 139, 60)
AMBER = (176, 124, 10)
ORANGE = (198, 88, 18)
BLUE = (40, 90, 160)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_block(d, x, y, lines, fnt, fill, leading, limit_y=None):
    """Draw text lines; RAISE if any glyph bottom comes within 8px
    of limit_y (the card's outer bottom edge)."""
    for ln in lines:
        if limit_y is not None and y + fnt.size > limit_y - 8:
            raise AssertionError(
                f"OVERFLOW: {ln!r} glyph bottom {y + fnt.size} "
                f"within 8px of card bottom {limit_y}")
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def scene(w, h, bg):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)


def star4(d, cx, cy, r, fill):
    d.polygon([(cx, cy - r), (cx + 3, cy - 3), (cx + r, cy),
               (cx + 3, cy + 3), (cx, cy + r), (cx - 3, cy + 3),
               (cx - r, cy), (cx - 3, cy - 3)], fill=fill)


def banner(d, w, y, text, size, bg, fg=(255, 255, 255)):
    """Centred label banner; width measured, never guessed."""
    f = font(SANS_B, size)
    tw = f.getlength(text)
    bw = int(tw + 14)
    x0 = (w - bw) // 2
    d.rectangle([x0, y, x0 + bw, y + size + 7], fill=bg)
    d.text((x0 + 7, y + 3), text, font=f, fill=fg)
    return y + size + 7


BADGE = {"CONFIRMED": GREEN, "OFFICIAL": AMBER,
         "CLAIM": ORANGE, "REPORTED": BLUE}


def badge_w(status, size=9):
    return int(font(SANS_B, size).getlength(status) + 10)


def badge(d, x, y, status, size=9):
    f = font(SANS_B, size)
    bw = badge_w(status, size)
    d.rounded_rectangle([x, y, x + bw, y + size + 6], radius=3,
                        fill=BADGE[status])
    d.text((x + 5, y + 3), status, font=f, fill=(255, 255, 255))
    return bw


# ---------------- illustrated scenes (relative coords) ----------------
# Each takes (w, h, big) and returns an Image. `big` = lead card.

def sc_spain(w, h, big):
    im, d = scene(w, h, (200, 60, 50))
    # Spanish flag bands as sky
    d.rectangle([0, 0, w, int(h * 0.30)], fill=(198, 48, 48))
    d.rectangle([0, int(h * 0.30), w, int(h * 0.72)], fill=(245, 200, 40))
    d.rectangle([0, int(h * 0.72), w, h], fill=(198, 48, 48))
    # ballot box, left (clear of the centred top banner)
    bx, bw = int(w * 0.07), int(w * 0.22)
    by = int(h * 0.44)
    d.rectangle([int(w * 0.10), int(h * 0.18), int(w * 0.24),
                 int(h * 0.34)], fill=(255, 255, 255),
                outline=(26, 38, 66), width=1)
    d.line([(int(w * 0.125), int(h * 0.27)), (int(w * 0.145),
             int(h * 0.31)), (int(w * 0.20), int(h * 0.21))],
           fill=(34, 139, 60), width=3)
    d.rectangle([bx, by, bx + bw, int(h * 0.92)], fill=(255, 255, 255),
                outline=(120, 30, 30), width=2)
    d.rectangle([bx - 5, by - 7, bx + bw + 5, by], fill=(26, 38, 66))
    d.rectangle([int(w * 0.155), by - 5, int(w * 0.185), by - 1],
                fill=(255, 255, 255))
    d.text((bx + 5, int(h * 0.62)), "VOTA", font=font(SANS_B, 12),
           fill=(26, 38, 66))
    # poll bars, right, below the top banner (banner ends ~y=23);
    # 8px font on 10px rows so labels never overlap
    bars = [("PP", 31, (40, 90, 160)), ("PSOE", 29, (198, 48, 48)),
            ("VOX", 18, (34, 139, 60))]
    bf = font(SANS_B, 8)
    for i, (lab, val, col) in enumerate(bars):
        byy = 24 + i * 8
        d.text((int(w * 0.38), byy), lab, font=bf, fill=(22, 22, 22))
        bl = int(w * 0.38) + 34
        bw2 = int((val / 35) * int(w * 0.30))
        d.rectangle([bl, byy + 1, bl + bw2, byy + 6], fill=col,
                    outline=(255, 255, 255), width=1)
        d.text((bl + bw2 + 4, byy), f"{val}%", font=bf,
               fill=(22, 22, 22))
    banner(d, w, 4, "VOTES TODAY", 12 if big else 10, (26, 38, 66))
    return im


def sc_taiwan(w, h, big):
    import math
    im, d = scene(w, h, (16, 90, 90))
    # sun, top-left corner (clear of the centred banner)
    d.ellipse([6, 6, 22, 22], fill=(255, 210, 90))
    # island silhouette, right
    d.polygon([(int(w * 0.60), int(h * 0.30)), (int(w * 0.72),
               int(h * 0.38)), (int(w * 0.68), int(h * 0.62)),
               (int(w * 0.74), int(h * 0.88)), (int(w * 0.63),
               int(h * 0.96)), (int(w * 0.58), int(h * 0.66)),
               (int(w * 0.59), int(h * 0.44))], fill=(30, 140, 120),
              outline=(220, 240, 230))
    # nuclear trefoil on the island (small, stays on land)
    cx, cy, r = int(w * 0.66), int(h * 0.60), 5
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 210, 90))
    for ang in (90, 210, 330):
        a = math.radians(ang)
        ex = cx + int(r * 1.7 * math.cos(a))
        ey = cy - int(r * 1.7 * math.sin(a))
        d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4],
                  fill=(255, 210, 90))
    # ballot box, bottom-left, with ticked ballot above it
    d.rectangle([int(w * 0.10), int(h * 0.30), int(w * 0.24),
                 int(h * 0.46)], fill=(255, 255, 255),
                outline=(26, 38, 66), width=1)
    d.line([(int(w * 0.125), int(h * 0.39)), (int(w * 0.145),
             int(h * 0.43)), (int(w * 0.20), int(h * 0.33))],
           fill=(34, 139, 60), width=3)
    d.rectangle([int(w * 0.07), int(h * 0.52), int(w * 0.30),
                 int(h * 0.94)], fill=(255, 255, 255))
    d.rectangle([int(w * 0.05), int(h * 0.46), int(w * 0.32),
                 int(h * 0.52)], fill=(198, 48, 48))
    d.text((int(w * 0.10), int(h * 0.68)), "YES", font=font(SANS_B, 13),
           fill=(198, 48, 48))
    banner(d, w, 4, "62% YES", 12 if big else 10, (198, 48, 48))
    return im


def sc_kunar(w, h, big):
    im, d = scene(w, h, (150, 160, 185))
    # mountains, school, blast burst
    d.polygon([(0, h), (int(w * 0.22), int(h * 0.25)),
               (int(w * 0.45), h)], fill=(110, 120, 135))
    d.polygon([(int(w * 0.35), h), (int(w * 0.62), int(h * 0.15)),
               (int(w * 0.90), h)], fill=(95, 105, 120))
    d.polygon([(int(w * 0.18), int(h * 0.28)), (int(w * 0.22),
               int(h * 0.25)), (int(w * 0.26), int(h * 0.28))],
              fill=(255, 255, 255))
    # school building
    d.rectangle([int(w * 0.08), int(h * 0.55), int(w * 0.42), h],
                fill=(240, 230, 210))
    d.polygon([(int(w * 0.06), int(h * 0.55)), (int(w * 0.25),
               int(h * 0.38)), (int(w * 0.44), int(h * 0.55))],
              fill=(170, 40, 40))
    for wx in (0.13, 0.22, 0.31):
        d.rectangle([int(w * wx), int(h * 0.66), int(w * wx) + 10,
                     int(h * 0.66) + 12], fill=(40, 60, 90))
    # blast burst, right
    bx, by = int(w * 0.78), int(h * 0.38)
    star4(d, bx, by, 22, (255, 180, 40))
    star4(d, bx, by, 13, (255, 90, 30))
    d.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=(255, 240, 200))
    banner(d, w, 4, "10 KILLED", 12 if big else 10, (170, 40, 40))
    return im


def sc_myanmar(w, h, big):
    im, d = scene(w, h, (210, 170, 120))
    # dusk sky, pagoda, jets, smoke
    d.rectangle([0, int(h * 0.62), w, h], fill=(90, 110, 70))
    d.polygon([(int(w * 0.42), int(h * 0.62)), (int(w * 0.50),
               int(h * 0.18)), (int(w * 0.58), int(h * 0.62))],
              fill=(200, 170, 60))
    d.rectangle([int(w * 0.44), int(h * 0.62), int(w * 0.56), h],
                fill=(180, 150, 55))
    d.ellipse([int(w * 0.50) - 2, int(h * 0.14), int(w * 0.50) + 2,
               int(h * 0.14) + 4], fill=(255, 220, 120))
    # jets
    for jx, jy in ((0.16, 0.22), (0.30, 0.14), (0.78, 0.18)):
        d.polygon([(int(w * jx), int(h * jy)),
                   (int(w * jx) + 16, int(h * jy) + 3),
                   (int(w * jx), int(h * jy) + 6)], fill=(40, 40, 45))
        d.line([(int(w * jx), int(h * jy) + 3),
                (int(w * jx) - 10, int(h * jy) + 3)],
               fill=(255, 255, 255), width=1)
    # smoke columns
    for sx, sy, sr in ((0.68, 0.45, 9), (0.74, 0.55, 11),
                       (0.86, 0.50, 8)):
        d.ellipse([int(w * sx) - sr, int(h * sy) - sr,
                   int(w * sx) + sr, int(h * sy) + sr],
                  fill=(120, 115, 105))
    banner(d, w, 4, "21 AT WEDDING", 12 if big else 10, (170, 40, 40))
    return im


def sc_riyadh(w, h, big):
    im, d = scene(w, h, (12, 22, 48))
    # night skyline + interceptor burst + missile trail
    for bx, bw, bh in ((0.02, 0.10, 0.55), (0.14, 0.08, 0.75),
                       (0.24, 0.12, 0.60), (0.38, 0.09, 0.85),
                       (0.49, 0.11, 0.65), (0.62, 0.08, 0.80),
                       (0.72, 0.12, 0.58), (0.86, 0.10, 0.70)):
        x0, wt = int(w * bx), int(w * bw)
        d.rectangle([x0, int(h * (1 - bh)), x0 + wt, h],
                    fill=(30, 45, 80))
        for wy in range(int(h * (1 - bh)) + 6, h - 4, 10):
            for wx in range(x0 + 4, x0 + wt - 3, 9):
                d.rectangle([wx, wy, wx + 2, wy + 3],
                            fill=(255, 210, 120))
    # missile trail + burst
    d.line([(int(w * 0.05), int(h * 0.15)), (int(w * 0.55),
             int(h * 0.42))], fill=(255, 200, 120), width=2)
    star4(d, int(w * 0.58), int(h * 0.44), 16, (255, 200, 60))
    star4(d, int(w * 0.58), int(h * 0.44), 8, (255, 255, 255))
    d.ellipse([int(w * 0.90), int(h * 0.08), int(w * 0.90) + 14,
               int(h * 0.08) + 14], fill=(235, 230, 210))
    banner(d, w, 4, "INTERCEPTED", 12 if big else 10, (34, 139, 60))
    return im


def sc_macys(w, h, big):
    im, d = scene(w, h, (150, 190, 230))
    # sky, buildings, giant balloon, confetti
    d.rectangle([0, int(h * 0.55), w, h], fill=(90, 110, 140))
    for bx, bw, bh in ((0.0, 0.12, 0.45), (0.14, 0.10, 0.60),
                       (0.76, 0.12, 0.55), (0.90, 0.10, 0.42)):
        d.rectangle([int(w * bx), int(h * (1 - bh)), int(w * bx) +
                     int(w * bw), h], fill=(60, 75, 105))
    # balloon: big round character balloon
    cx, cy = int(w * 0.50), int(h * 0.42)
    d.ellipse([cx - 26, cy - 20, cx + 26, cy + 20],
              fill=(255, 120, 60))
    d.ellipse([cx - 8, cy - 14, cx - 2, cy - 6], fill=(255, 255, 255))
    d.ellipse([cx + 4, cy - 14, cx + 10, cy - 6], fill=(255, 255, 255))
    d.arc([cx - 10, cy - 2, cx + 10, cy + 12], 0, 180,
          fill=(120, 40, 20), width=2)
    # strings + handlers
    d.line([(cx - 14, cy + 20), (cx - 20, h)], fill=(255, 255, 255),
           width=1)
    d.line([(cx + 14, cy + 20), (cx + 20, h)], fill=(255, 255, 255),
           width=1)
    # confetti
    for fx, fy, fc in ((0.08, 0.12, (255, 210, 90)),
                       (0.20, 0.08, (255, 120, 120)),
                       (0.82, 0.10, (255, 255, 255)),
                       (0.92, 0.22, (255, 210, 90)),
                       (0.30, 0.30, (255, 255, 255))):
        d.rectangle([int(w * fx), int(h * fy), int(w * fx) + 4,
                     int(h * fy) + 3], fill=fc)
    banner(d, w, 4, "100TH PARADE", 12 if big else 10, (139, 30, 30))
    return im


def sc_markets(w, h, big):
    im, d = scene(w, h, (14, 64, 44))
    # rising chart + bars + shopping bag
    for gy in (0.30, 0.50, 0.70):
        d.line([(0, int(h * gy)), (w, int(h * gy))],
               fill=(30, 92, 66), width=1)
    pts = [(int(w * 0.05), int(h * 0.80)), (int(w * 0.25),
            int(h * 0.68)), (int(w * 0.45), int(h * 0.72)),
           (int(w * 0.62), int(h * 0.48)), (int(w * 0.80),
            int(h * 0.34)), (int(w * 0.95), int(h * 0.18))]
    d.polygon(pts + [(int(w * 0.95), h), (int(w * 0.05), h)],
              fill=(26, 116, 74))
    d.line(pts, fill=(255, 210, 90), width=3, joint="curve")
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3],
                  fill=(255, 255, 255))
    # shopping bag, left
    d.rectangle([int(w * 0.06), int(h * 0.55), int(w * 0.16),
                 int(h * 0.85)], fill=(255, 255, 255))
    d.arc([int(w * 0.08), int(h * 0.45), int(w * 0.14),
           int(h * 0.60)], 180, 360, fill=(255, 255, 255), width=2)
    banner(d, w, 4, "$13.1BN", 12 if big else 10, (34, 139, 60))
    return im


def sc_kyiv(w, h, big):
    im, d = scene(w, h, (24, 38, 66))
    # night sky, drone swarm, tracers, city
    for sx, sy in ((0.08, 0.12), (0.22, 0.08), (0.55, 0.10),
                   (0.85, 0.14), (0.92, 0.30), (0.05, 0.35)):
        d.ellipse([int(w * sx), int(h * sy), int(w * sx) + 2,
                   int(h * sy) + 2], fill=(255, 255, 255))
    d.rectangle([0, int(h * 0.72), w, h], fill=(16, 24, 44))
    for bx, bw, bh in ((0.05, 0.10, 0.28), (0.20, 0.08, 0.40),
                       (0.70, 0.12, 0.34), (0.86, 0.10, 0.26)):
        d.rectangle([int(w * bx), int(h * (1 - bh)), int(w * bx) +
                     int(w * bw), h], fill=(40, 55, 90))
    # drones with red lights
    for dx, dy in ((0.30, 0.25), (0.48, 0.18), (0.62, 0.32),
                   (0.78, 0.22)):
        d.rectangle([int(w * dx), int(h * dy), int(w * dx) + 10,
                     int(h * dy) + 4], fill=(20, 20, 25))
        d.ellipse([int(w * dx) + 4, int(h * dy) + 1, int(w * dx) + 6,
                   int(h * dy) + 3], fill=(255, 60, 60))
    # interceptor tracers
    d.line([(int(w * 0.10), h), (int(w * 0.48), int(h * 0.20))],
           fill=(255, 200, 90), width=2)
    d.line([(int(w * 0.90), h), (int(w * 0.62), int(h * 0.34))],
           fill=(255, 200, 90), width=2)
    banner(d, w, 4, "1,246 DOWNED", 12 if big else 10, (198, 88, 18))
    return im


def sc_gaza(w, h, big):
    im, d = scene(w, h, (72, 46, 68))
    d.rectangle([0, int(h * 0.45), w, int(h * 0.60)],
                fill=(198, 118, 80))
    # clinic building with red cross
    d.rectangle([int(w * 0.30), int(h * 0.30), int(w * 0.70), h],
                fill=(240, 235, 220))
    d.rectangle([int(w * 0.44), int(h * 0.34), int(w * 0.56),
                 int(h * 0.34) + 26], fill=(255, 255, 255),
                outline=(170, 40, 40), width=2)
    d.rectangle([int(w * 0.485), int(h * 0.34) + 6, int(w * 0.515),
                 int(h * 0.34) + 20], fill=(200, 40, 40))
    d.rectangle([int(w * 0.465), int(h * 0.34) + 11, int(w * 0.535),
                 int(h * 0.34) + 15], fill=(200, 40, 40))
    for wx in (0.33, 0.60):
        d.rectangle([int(w * wx), int(h * 0.55), int(w * wx) + 8,
                     int(h * 0.55) + 10], fill=(60, 70, 100))
    # neighbouring blocks + smoke
    d.rectangle([0, int(h * 0.55), int(w * 0.26), h],
                fill=(50, 42, 58))
    d.rectangle([int(w * 0.74), int(h * 0.48), w, h],
                fill=(50, 42, 58))
    for sx, sy, sr in ((0.82, 0.30, 8), (0.87, 0.38, 10)):
        d.ellipse([int(w * sx) - sr, int(h * sy) - sr,
                   int(w * sx) + sr, int(h * sy) + sr],
                  fill=(150, 145, 140))
    banner(d, w, 4, "2 MSF DEAD", 12 if big else 10, (170, 40, 40))
    return im


def sc_quake(w, h, big):
    im, d = scene(w, h, (110, 130, 150))
    # cracked ground, leaning buildings, seismo line
    d.polygon([(0, int(h * 0.38)), (int(w * 0.46), int(h * 0.34)),
               (int(w * 0.44), h), (0, h)], fill=(122, 106, 84))
    d.polygon([(int(w * 0.54), int(h * 0.34)), (w, int(h * 0.38)),
               (w, h), (int(w * 0.56), h)], fill=(112, 96, 76))
    d.polygon([(int(w * 0.46), int(h * 0.34)), (int(w * 0.44),
               int(h * 0.50)), (int(w * 0.48), int(h * 0.65)),
               (int(w * 0.46), int(h * 0.80)), (int(w * 0.50), h),
               (int(w * 0.56), h), (int(w * 0.52), int(h * 0.80)),
               (int(w * 0.54), int(h * 0.65)), (int(w * 0.50),
               int(h * 0.50)), (int(w * 0.54), int(h * 0.34))],
              fill=(24, 18, 12))
    # leaning buildings
    d.polygon([(int(w * 0.06), int(h * 0.62)), (int(w * 0.22),
               int(h * 0.52)), (int(w * 0.26), h), (int(w * 0.10), h)],
              fill=(150, 135, 110))
    d.polygon([(int(w * 0.70), int(h * 0.55)), (int(w * 0.86),
               int(h * 0.62)), (int(w * 0.88), h), (int(w * 0.72), h)],
              fill=(140, 125, 100))
    # seismic rings
    ecx, ecy = int(w * 0.60), int(h * 0.75)
    for r, col in ((6, (255, 255, 255)), (11, (255, 255, 255)),
                   (16, (220, 60, 50))):
        d.ellipse([ecx - r, ecy - r, ecx + r, ecy + r], outline=col,
                  width=2)
    # red seismograph zigzag along bottom
    pts = []
    for i in range(17):
        x = int(w * i / 16)
        y = int(h * 0.90) + (0 if i % 4 else -6 if i % 8 == 4 else 4)
        pts.append((x, y))
    d.line(pts, fill=(220, 50, 40), width=2)
    banner(d, w, 4, "M5.0", 12 if big else 10, (170, 40, 40))
    return im


def sc_f1(w, h, big):
    im, d = scene(w, h, (16, 24, 48))
    # floodlit circuit, race car, chequered flag
    d.ellipse([int(w * 0.85), int(h * 0.08), int(w * 0.85) + 16,
               int(h * 0.08) + 16], fill=(235, 230, 210))
    d.rectangle([0, int(h * 0.62), w, h], fill=(40, 40, 46))
    d.line([(0, int(h * 0.62)), (w, int(h * 0.62))],
           fill=(255, 255, 255), width=2)
    for gx in range(0, w, 18):
        d.line([(gx, int(h * 0.80)), (gx + 9, int(h * 0.80))],
               fill=(255, 210, 90), width=2)
    # race car
    cx, cy = int(w * 0.45), int(h * 0.48)
    d.polygon([(cx - 34, cy + 6), (cx - 20, cy - 6), (cx + 14, cy - 6),
               (cx + 30, cy + 2), (cx + 30, cy + 8), (cx - 34, cy + 8)],
              fill=(200, 30, 40))
    d.polygon([(cx - 6, cy - 6), (cx + 8, cy - 6), (cx + 12, cy + 2),
               (cx - 6, cy + 2)], fill=(20, 20, 30))
    for wx in (-26, 20):
        d.ellipse([cx + wx - 7, cy + 2, cx + wx + 7, cy + 16],
                  fill=(15, 15, 15))
        d.ellipse([cx + wx - 3, cy + 6, cx + wx + 3, cy + 12],
                  fill=(120, 120, 120))
    # chequered flag
    fx, fy = int(w * 0.82), int(h * 0.22)
    for r in range(2):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([fx + c * 6, fy + r * 6, fx + c * 6 + 6,
                             fy + r * 6 + 6], fill=(20, 20, 20))
            else:
                d.rectangle([fx + c * 6, fy + r * 6, fx + c * 6 + 6,
                             fy + r * 6 + 6], fill=(255, 255, 255))
    d.line([(fx, fy), (fx, fy + 22)], fill=(200, 200, 200), width=2)
    banner(d, w, 4, "POLE 1:21.695", 12 if big else 10, (26, 38, 66))
    return im


def sc_davis(w, h, big):
    im, d = scene(w, h, (40, 110, 70))
    # tennis court, net, ball, crowd
    d.rectangle([0, 0, w, int(h * 0.30)], fill=(30, 80, 55))
    for cx in range(6, w - 4, 12):
        d.rectangle([cx, 6, cx + 4, 9], fill=(255, 210, 90))
    d.rectangle([0, int(h * 0.30), w, h], fill=(60, 140, 90))
    d.line([(0, int(h * 0.30)), (w, int(h * 0.30))],
           fill=(255, 255, 255), width=2)
    d.line([(int(w * 0.50), int(h * 0.30)), (int(w * 0.50), h)],
           fill=(255, 255, 255), width=2)
    # net
    d.rectangle([int(w * 0.30), int(h * 0.55), int(w * 0.70),
                 int(h * 0.55) + 8], fill=(240, 240, 240))
    # ball
    d.ellipse([int(w * 0.62), int(h * 0.36), int(w * 0.62) + 14,
               int(h * 0.36) + 14], fill=(220, 240, 60))
    d.arc([int(w * 0.62), int(h * 0.36), int(w * 0.62) + 14,
           int(h * 0.36) + 14], 300, 60, fill=(255, 255, 255), width=2)
    # racket
    d.ellipse([int(w * 0.16), int(h * 0.62), int(w * 0.16) + 22,
               int(h * 0.62) + 26], outline=(255, 255, 255), width=3)
    d.line([(int(w * 0.27), int(h * 0.62) + 26),
            (int(w * 0.33), h)], fill=(200, 140, 60), width=3)
    banner(d, w, 4, "SPAIN 2–0", 12 if big else 10, (139, 30, 30))
    return im


def sc_brentford(w, h, big):
    im, d = scene(w, h, (16, 74, 42))
    # pitch, goal, ball in net, scoreboard
    d.rectangle([0, 0, w, h], fill=(26, 112, 64))
    for i in range(6):
        if i % 2 == 0:
            d.rectangle([int(w * i / 6), 0, int(w * (i + 1) / 6), h],
                        fill=(30, 124, 72))
    d.ellipse([int(w * 0.50) - 30, int(h * 0.30),
               int(w * 0.50) + 30, int(h * 0.30) + 40],
              outline=(255, 255, 255), width=2)
    # goal, right
    gx0, gy0 = int(w * 0.74), int(h * 0.18)
    d.rectangle([gx0, gy0, gx0 + 40, gy0 + 26], outline=(255, 255, 255),
                width=2)
    for lx in range(gx0 + 6, gx0 + 40, 8):
        d.line([(lx, gy0), (lx, gy0 + 26)], fill=(255, 255, 255),
               width=1)
    # ball in the net
    d.ellipse([gx0 + 14, gy0 + 8, gx0 + 26, gy0 + 20],
              fill=(255, 255, 255))
    d.polygon([(gx0 + 20, gy0 + 10), (gx0 + 24, gy0 + 13),
               (gx0 + 22, gy0 + 18), (gx0 + 17, gy0 + 17),
               (gx0 + 16, gy0 + 12)], fill=(30, 30, 30))
    banner(d, w, 4, "4–0", 12 if big else 10, (139, 30, 30))
    return im


SCENES = {1: sc_spain, 2: sc_taiwan, 3: sc_kunar, 4: sc_myanmar,
          5: sc_riyadh, 6: sc_macys, 7: sc_markets, 8: sc_kyiv,
          9: sc_gaza, 10: sc_quake, 11: sc_f1, 12: sc_davis,
          13: sc_brentford}


# ---------------- world map ----------------

CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-120, 72), (-95, 80),
                  (-80, 73), (-60, 60), (-55, 47), (-70, 42),
                  (-75, 35), (-80, 25), (-90, 20), (-105, 20),
                  (-115, 28), (-125, 40), (-125, 48), (-150, 60)],
    "S America": [(-80, 10), (-60, 10), (-50, 0), (-35, -8),
                  (-40, -20), (-48, -28), (-58, -35), (-65, -45),
                  (-70, -55), (-73, -40), (-72, -20), (-80, -5)],
    "Europe": [(-10, 36), (-9, 43), (0, 46), (-2, 50), (5, 53),
               (8, 57), (18, 56), (21, 60), (25, 65), (30, 70),
               (40, 68), (45, 60), (40, 50), (30, 45), (23, 40),
               (19, 42), (12, 44), (3, 43), (-2, 37)],
    "Africa": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32),
               (32, 31), (35, 28), (43, 12), (51, 11), (48, 0),
               (40, -10), (35, -20), (32, -28), (20, -35), (15, -30),
               (12, -18), (9, -5), (9, 4), (-8, 5)],
    "Asia": [(40, 68), (60, 70), (80, 73), (110, 75), (140, 72),
             (160, 70), (178, 66), (170, 60), (162, 55), (158, 50),
             (142, 45), (135, 35), (127, 33), (122, 30), (120, 22),
             (110, 20), (105, 10), (100, 8), (95, 15), (90, 22),
             (80, 15), (77, 8), (72, 20), (66, 25), (58, 25),
             (52, 28), (48, 30), (44, 30), (40, 36), (40, 45),
             (40, 60)],
    "Australia": [(113, -22), (114, -30), (115, -35), (124, -33),
                  (130, -32), (137, -35), (140, -38), (147, -39),
                  (150, -37), (153, -27), (146, -19), (142, -11),
                  (135, -12), (130, -13), (122, -17), (115, -20)],
}

# story number -> (lon, lat); pins 1-13 only
PINS = {1: (-3.7, 40.4), 2: (121.6, 25.0), 3: (71.0, 34.9),
        4: (97.0, 21.5), 5: (46.7, 24.6), 6: (-74.5, 41.6),
        7: (-72.5, 39.6), 8: (30.5, 50.4), 9: (34.5, 31.5),
        10: (-118.4, 33.9), 11: (51.5, 25.4), 12: (11.3, 44.5),
        13: (-2.2, 53.5)}
# display offsets (lon, lat) for pins that would overlap their
# neighbour; a thin leader line joins pin to its true spot
PIN_DISPLAY = {7: (-66.0, 36.0), 11: (57.0, 19.5)}


def draw_map(d, x0, y0, mw, mh):
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(205, 222, 235),
                outline=BORDER, width=1)
    # continents: equirectangular lon -180..180, lat 75..-55
    def px(lon, lat):
        return (x0 + (lon + 180) / 360 * mw,
                y0 + (75 - lat) / 130 * mh)
    for pts in CONTINENTS.values():
        d.polygon([px(lon, lat) for lon, lat in pts],
                  fill=(224, 210, 178), outline=(150, 138, 110))
    # graticule
    for lon in (-120, -60, 0, 60, 120):
        gx = x0 + (lon + 180) / 360 * mw
        d.line([(gx, y0), (gx, y0 + mh)], fill=(190, 205, 220), width=1)
    pf = font(SANS_B, 9)
    for n, (lon, lat) in PINS.items():
        dlon, dlat = PIN_DISPLAY.get(n, (lon, lat))
        cx, cy = px(dlon, dlat)
        if (dlon, dlat) != (lon, lat):
            tx, ty = px(lon, lat)
            d.line([(tx, ty), (cx, cy)], fill=RED, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(n)
        tw = pf.getlength(t)
        d.text((cx - tw / 2, cy - 5), t, font=pf,
               fill=(255, 255, 255))


# ---------------- data ----------------

LEADS = [
    (1, "1 MADRID, SPAIN", "REPORTED",
     "Spain votes today in snap election",
     "Polls open 09:00–20:00 CET; 38.7m vote for 350 seats. "
     "PP leads at ~31%, PSOE ~29%, Vox ~18%; PP+Vox tipped "
     "for ~190 seats. (Guardian, UPI)"),
    (2, "2 TAIPEI, TAIWAN", "CONFIRMED",
     "Taiwan backs nuclear power in referendum",
     "KMT wins 11 of 22 local posts to the DPP's 10. Nuclear "
     "vote passes 62%: 7.43m yes to 4.56m no. "
     "(Japan Times, France 24)"),
    (3, "3 ASADABAD, AFGHANISTAN", "CONFIRMED",
     "Blast beside school kills 10 pupils",
     "Explosion at a mining-explosives depot wounds ~110, "
     "most of them children. (AP, BBC)"),
]

MEDIUMS = [
    (4, "4 SHAN, MYANMAR", "REPORTED",
     "Airstrikes kill dozens in Myanmar",
     "Wedding hit in Moe Bye: 21 dead incl 5 children; ~60 in "
     "3 days. (Guardian)"),
    (5, "5 RIYADH", "CONFIRMED",
     "Houthi missile at Riyadh shot down",
     "Saudi defences stop a cruise missile; Houthis claim "
     "airport hits. (S. Times)"),
    (6, "6 NEW YORK", "CONFIRMED",
     "Macy's 100th parade steps off at last",
     "First-ever postponement ends: 100 balloons, 2.5 miles, "
     "LL Cool J. (USA Today)"),
    (7, "7 NEW YORK", "CONFIRMED",
     "Black Friday sales hit $13.1bn record",
     "S&P +1.6% to 7,297; Nasdaq +2.31%; best week since "
     "April 2025. (Reuters)"),
    (8, "8 KYIV", "CLAIM",
     "Russia claims 1,246 drones downed",
     "Record claim, unverified; 10 civilians killed, 7 in "
     "Nizhyn. (Reuters, CBS)"),
    (9, "9 GAZA CITY", "REPORTED",
     "Funerals held for 2 MSF watchmen",
     "MSF staff killed in Gaza now 17; Hamas says al-Hayya "
     "survived. (BBC, CBS)"),
    (10, "10 LOS ANGELES", "CONFIRMED",
     "M5.0 quake shakes Los Angeles",
     "Tremor off Manhattan Beach; a plane aborts landing; "
     "no damage. (Guardian)"),
    (11, "11 LUSAIL", "OFFICIAL",
     "Russell takes Qatar pole",
     "1:21.695 beats Antonelli by 0.128; race Sun 16:00 UTC. "
     "(Reuters)"),
    (12, "12 BOLOGNA", "OFFICIAL",
     "Spain reach Davis Cup final",
     "Jodar and Alcaraz win 2-0 over Great Britain in Bologna. "
     "(The Hindu)"),
    (13, "13 MANCHESTER", "CONFIRMED",
     "Brentford thrash Man Utd 4-0",
     "Wilson 19', 32'; Ajer 82'; Schade 90+1'. First win there "
     "since 1937. (TNT)"),
]

ALSO = [
    (14, "HORMUZ", "2 more tankers hit mines", "CLAIM"),
    (15, "JERUSALEM", "Netanyahu offers rotation", "REPORTED"),
    (16, "GENEVA", "Chess Game 4: 4th draw, 2–2", "OFFICIAL"),
    (17, "KARACHI", "Building collapse toll now 11", "CONFIRMED"),
    (18, "WASHINGTON", "USAF cloud hacked", "REPORTED"),
    (19, "FALKLANDS", "Tribunal rejects Argentina", "OFFICIAL"),
    (20, "SAN JOSE", "Bars UN rapporteur", "REPORTED"),
    (21, "GULF OF ADEN", "Ship hijack ends, crew safe", "CONFIRMED"),
    (22, "HORMUZ", "Iran claims drone downed", "CLAIM"),
    (23, "LONDON", "Pensions dept cyber-attack", "OFFICIAL"),
    (24, "NEW DELHI", "97 MPs' seats change hands", "REPORTED"),
    (25, "MUMBAI", "Pant passes Stokes, most sixes", "OFFICIAL"),
    (26, "TOKYO", "Japan plans ¥56.3tn defence", "REPORTED"),
    (27, "BEIJING", "Meituan swings to Q3 profit", "CONFIRMED"),
    (28, "BISSAU", "Junta delays vote to Nov 2028", "OFFICIAL"),
    (29, "NIAMEY", "IS attack kills 13 soldiers", "REPORTED"),
    (30, "JOHANNESBURG", "Mashaba elected mayor", "CONFIRMED"),
    (31, "ENTEBBE", "Uganda to pull troops out", "OFFICIAL"),
    (32, "KINSHASA", "DR Congo Ebola tops 12,000", "CONFIRMED"),
    (33, "JUBA", "Kiir lifts emergency in 4 states", "OFFICIAL"),
]

NUMBERS = [
    ("38.7M", "Spaniards eligible to vote"),
    ("62%", "Taiwan nuclear vote YES"),
    ("10", "pupils killed, Kunar blast"),
    ("$13.1BN", "Black Friday sales, record"),
    ("1,246", "drones Russia claims downed"),
    ("4–0", "Brentford stun Man Utd"),
]

UTC_ITEMS = [
    ("04:30", "Kunar blast"),
    ("08:00", "Spain polls open"),
    ("13:30", "Macy's parade off"),
    ("15:00", "Brentford kick-off"),
    ("16:00", "F1 Qatar race"),
    ("19:00", "Spain polls close"),
]

CHIPS = [("EUROPE", 6, NAVY), ("ASIA", 8, (16, 90, 90)),
         ("MIDDLE EAST", 7, RED), ("AMERICAS", 6, (34, 110, 60)),
         ("AFRICA", 6, (150, 110, 30))]


# ---------------- page ----------------

def build():
    random.seed(29)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 32

    # deterministic paper grain on cream areas only
    for _ in range(9000):
        gx = random.randint(0, W - 1)
        gy = random.randint(0, H - 1)
        if img.getpixel((gx, gy)) == PAPER:
            v = random.choice([(238, 232, 218), (252, 248, 238)])
            img.putpixel((gx, gy), v)
    d = ImageDraw.Draw(img)

    # header: count line + paper name + giant date masthead
    cf = font(SANS_B, 13)
    ct = "33 STORIES  •  5 REGIONS  •  ALL FROM THIS SUNDAY"
    d.text(((W - cf.getlength(ct)) / 2, 8), ct, font=cf, fill=RED)
    nf = font(SANS_B, 13)
    nt = "T H E   W O R L D   I N   O N E   D A Y"
    d.text(((W - nf.getlength(nt)) / 2, 26), nt, font=nf, fill=INK)
    mf = font(SERIF_B, 56)
    mt = "Sunday 29 November 2026"
    d.text(((W - mf.getlength(mt)) / 2, 42), mt, font=mf, fill=INK)
    tf = font(SERIF_I, 17)
    tt = "Spain votes today  •  Taiwan says yes to nuclear  •  " \
        "Kunar school blast kills 10"
    d.text(((W - tf.getlength(tt)) / 2, 104), tt, font=tf, fill=RED)
    d.line([(M, 128), (W - M, 128)], fill=INK, width=2)

    # numbers strip
    col_w = 960 / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = M + col_w * i + col_w / 2
        nf2 = font(SANS_B, 20)
        d.text((cx - nf2.getlength(num) / 2, 134), num, font=nf2,
               fill=NAVY)
        lf = font(SANS, 10)
        d.text((cx - lf.getlength(lab) / 2, 158), lab, font=lf,
               fill=GREY)
        if i:
            d.line([(M + col_w * i, 136),
                    (M + col_w * i, 168)], fill=BORDER, width=1)

    # region chips
    chip_w = 150
    total = chip_w * 5 + 12 * 4
    x = (W - total) / 2
    for name, n, col in CHIPS:
        d.rounded_rectangle([x, 174, x + chip_w, 194], radius=10,
                            fill=col)
        f = font(SANS_B, 11)
        t = f"{name} {n}"
        d.text((x + (chip_w - f.getlength(t)) / 2, 179), t, font=f,
               fill=(255, 255, 255))
        x += chip_w + 12

    # UTC strip
    d.rectangle([M, 200, W - M, 222], fill=NAVY)
    uf = font(SANS_B, 11)
    d.text((M + 10, 206), "THE DAY IN UTC", font=uf, fill=GOLD)
    x = M + 130
    for tm, lab in UTC_ITEMS:
        tf2 = font(SANS_B, 11)
        d.text((x, 206), tm, font=tf2, fill=GOLD)
        x += tf2.getlength(tm) + 5
        lf = font(SANS, 11)
        d.text((x, 206), lab, font=lf, fill=(235, 238, 245))
        x += lf.getlength(lab) + 12
    assert x <= W - M - 4, f"UTC strip overflows by {x - (W - M)}px"

    # ---------- lead cards: 3 x 312w, 174h ----------
    LW, LH = 312, 174
    LY = 228
    for i, (n, loc, status, headline, deck) in enumerate(LEADS):
        cx = M + i * (LW + 12)
        d.rectangle([cx, LY, cx + LW, LY + LH], fill=CARD,
                    outline=BORDER, width=2)
        sc = SCENES[n](LW - 12, 54, True)
        img.paste(sc, (cx + 6, LY + 6))
        y = LY + 66
        lf = font(SANS_B, 11)
        assert lf.getlength(loc) + 8 + badge_w(status) <= LW - 20, \
            f"lead {n} loc+badge too wide"
        d.text((cx + 10, y), loc, font=lf, fill=RED)
        badge(d, cx + LW - 10 - badge_w(status), y, status)
        y += 18
        hl = wrap(headline, font(SERIF_B, 16), LW - 20)
        assert len(hl) <= 2, f"lead {n} headline {len(hl)} lines"
        y = draw_block(d, cx + 10, y, hl, font(SERIF_B, 16), INK,
                       19, limit_y=LY + LH)
        y += 2
        dk = wrap(deck, font(SANS, 11), LW - 20)
        assert len(dk) <= 3, f"lead {n} deck {len(dk)} lines: {dk}"
        draw_block(d, cx + 10, y, dk, font(SANS, 11), (60, 58, 50),
                   13, limit_y=LY + LH)

    # ---------- medium cards: 5 x 184w, 144h, two rows ----------
    MW, MH = 184, 144
    for row, cards in enumerate((MEDIUMS[:5], MEDIUMS[5:])):
        MY = 408 + row * (MH + 6)
        for i, (n, loc, status, headline, deck) in enumerate(cards):
            cx = M + i * (MW + 10)
            d.rectangle([cx, MY, cx + MW, MY + MH], fill=CARD,
                        outline=BORDER, width=2)
            sc = SCENES[n](MW - 10, 40, False)
            img.paste(sc, (cx + 5, MY + 5))
            y = MY + 48
            lf = font(SANS_B, 9)
            assert lf.getlength(loc) + 8 + badge_w(status, 8) \
                <= MW - 16, f"med {n} loc+badge too wide"
            d.text((cx + 8, y), loc, font=lf, fill=RED)
            badge(d, cx + MW - 8 - badge_w(status, 8), y, status,
                  size=8)
            y += 15
            hl = wrap(headline, font(SERIF_B, 13), MW - 16)
            assert len(hl) <= 2, f"med {n} headline {len(hl)} lines"
            y = draw_block(d, cx + 8, y, hl, font(SERIF_B, 13), INK,
                           15, limit_y=MY + MH)
            y += 1
            dk = wrap(deck, font(SANS, 10), MW - 16)
            assert len(dk) <= 3, f"med {n} deck {len(dk)} lines: {dk}"
            draw_block(d, cx + 8, y, dk, font(SANS, 10),
                       (60, 58, 50), 12, limit_y=MY + MH)

    # ---------- bottom: map + ALSO ON ----------
    BY = 702
    d.text((M, BY), "WHERE IT HAPPENED", font=font(SANS_B, 13),
           fill=INK)
    d.text((M + 460, BY), "ALSO ON SUNDAY 29 NOVEMBER — 20 MORE "
           "DATED STORIES", font=font(SANS_B, 12), fill=INK)
    draw_map(d, M, BY + 18, 440, 132)
    d.text((M, BY + 154), "PINS 1–13 MATCH STORY NUMBERS",
           font=font(SANS, 9), fill=GREY)
    # ALSO ON: 2 columns x 10 rows
    af = font(SANS, 10)
    ab = font(SANS_B, 10)
    col_x = [M + 460, M + 460 + 244]
    for idx, (n, place, text, status) in enumerate(ALSO):
        col = idx // 10
        row = idx % 10
        x = col_x[col]
        y = BY + 20 + row * 13
        num = str(n)
        colr = BADGE[status]
        d.text((x, y), num, font=ab, fill=colr)
        nx = x + ab.getlength(num) + 4
        d.text((nx, y), place, font=ab, fill=INK)
        px = nx + ab.getlength(place) + 4
        # truncate text to column width
        max_w = col_x[col] + 244 - px
        t = text
        while t and af.getlength(t + "…") > max_w:
            t = t[:-1]
        if t != text:
            t += "…"
        d.text((px, y), t, font=af, fill=(60, 58, 50))

    # legend + date check + footer
    ly = 868
    d.text((M, ly), "HOW SURE:  CONFIRMED = 2+ outlets  •  OFFICIAL "
           "= authority's word  •  REPORTED = one outlet  •  CLAIM "
           "= one side", font=font(SANS, 10), fill=GREY)
    dy = 884
    d.rectangle([M, dy, W - M, dy + 68], fill=CARD, outline=BORDER,
                width=1)
    d.text((M + 10, dy + 6), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=font(SANS_B, 11), fill=RED)
    d.text((M + 10, dy + 22),
           "EU budget summit ends with no deal (Thu 26 Nov)  •  "
           "Kuwait drone kills 2 Italian technicians (Thu 26 Nov)  •  "
           "Thanksgiving storm: 900,000+ homes lose power (Thu 26 Nov)",
           font=font(SANS, 10), fill=(60, 58, 50))
    d.text((M + 10, dy + 36),
           "Poundland collapses, 11,000 jobs at risk (Wed 25 Nov)  •  "
           "Not yet: Spain result (polls close 20:00 CET Sun)  •  "
           "F1 Qatar race (16:00 UTC Sun)  •  Israel coalition talks",
           font=font(SANS, 10), fill=(60, 58, 50))
    d.text((M + 10, dy + 52),
           "Sources: Reuters, AP, BBC, Guardian, AFP, USA Today, "
           "Adobe, Japan Times, TNT Sports, The Hindu — Original "
           "drawings, not photographs",
           font=font(SANS, 9), fill=GREY)
    d.line([(M, 962), (W - M, 962)], fill=INK, width=2)
    ff = font(SANS, 12)
    ft = "33 stories in one picture  •  make.fun news-image-20261129"
    d.text(((W - ff.getlength(ft)) / 2, 970), ft, font=ff, fill=GREY)
    return img


def main():
    img = build()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not outdir:
        outdir = "/output" if os.path.isdir("/output") else \
            os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(outdir, "entry.png")
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
