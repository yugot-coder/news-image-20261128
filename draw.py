#!/usr/bin/env python3
"""news-image-20261128 — 'THE WORLD TODAY': Saturday 28 November 2026.

A one-page broadsheet poster summing up the world news of Saturday
28 November 2026, drawn with Pillow in this build session. Flat,
print-style newspaper page: masthead naming the day in large type,
one hero story (the blast beside a school in Kunar, Afghanistan)
with a drawn illustration, six more stories in a two-column grid,
each with its own small drawn picture, and a ticker of further
items. No photographs, no copied artwork — every picture element is
a simple shape drawn here.

Deterministic: no randomness, no timestamps, no network, fixed
layout and text. Output: entry.png next to this file (1024x1024).
The grader entrypoint (main.py, stdlib only) ships that PNG.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28  # page margin
CW = W - 2 * M

PAPER = (247, 243, 233)
PANEL = (255, 252, 246)
INK = (26, 24, 20)
GRAY = (92, 86, 74)
HAIR = (172, 164, 148)
RED = (178, 30, 30)
DRED = (134, 18, 18)
NAVY = (28, 46, 80)
TEAL = (16, 98, 86)
GOLD = (152, 112, 20)
SKY = (198, 218, 234)
SEA = (48, 94, 130)
ORANGE = (214, 96, 24)

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, xy, text, font, fill, max_w, leading):
    """Draw wrapped paragraph; returns y just below last line."""
    x, y = xy
    for line in wrap(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def center(d, y, text, font, fill, cx=W // 2):
    w = d.textlength(text, font=font)
    d.text((cx - w / 2, y), text, font=font, fill=fill)
    return w


def rule(d, y, x0=M, x1=W - M, fill=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def starburst(d, cx, cy, r1, r2, fill, width=4):
    """Eight-point explosion star around (cx, cy)."""
    import math
    for k in range(8):
        a = math.pi * k / 4
        x2 = cx + r1 * math.cos(a)
        y2 = cy + r1 * math.sin(a)
        d.line([(cx, cy), (x2, y2)], fill=fill, width=width)
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=fill)


# ------------------------------------------------------------------ icons
def icon_drones(d, x, y, s):
    """Drone swarm over radar arcs, navy and red."""
    cx, cy = x + s // 2, y + s - 18
    for r in (18, 34, 50):
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=SEA, width=3)
    d.line([(cx, cy), (cx, cy - 8)], fill=NAVY, width=3)
    for dx, dy in ((-26, 14), (0, 2), (26, 16), (-12, 30), (14, 34)):
        px, py = x + s // 2 + dx, y + dy
        d.rounded_rectangle([px - 12, py - 4, px + 12, py + 4], radius=4, fill=INK)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
        d.ellipse([px - 10, py - 8, px - 2, py - 4], fill=GRAY)
        d.ellipse([px + 2, py - 8, px + 10, py - 4], fill=GRAY)


def icon_ballot(d, x, y, s):
    """Ballot box with a checked voting slip."""
    d.polygon([(x + 14, y + 22), (x + 62, y + 8), (x + 76, y + 30),
               (x + 28, y + 44)], fill=(255, 255, 255), outline=INK, width=2)
    d.line([(x + 24, y + 30), (x + 34, y + 40), (x + 56, y + 16)], fill=RED, width=4)
    d.rounded_rectangle([x + 16, y + 44, x + s - 16, y + s - 12], radius=4,
                        fill=NAVY)
    d.rectangle([x + 34, y + 38, x + s - 34, y + 46], fill=INK)
    d.text((x + 22, y + 58), "VOTE", font=F(SANS_B, 18), fill=(255, 255, 255))


def icon_jets(d, x, y, s):
    """Two jets over a voting slip and a ballot box."""
    d.polygon([(x + 8, y + 66), (x + 56, y + 52), (x + 70, y + 74),
               (x + 22, y + 88)], fill=(255, 255, 255), outline=INK, width=2)
    d.line([(x + 18, y + 74), (x + 28, y + 84), (x + 50, y + 60)], fill=RED, width=4)
    d.rounded_rectangle([x + 14, y + 90, x + 62, y + s - 6], radius=3, fill=TEAL)
    for jx, jy, sc in ((52, 8, 1.0), (16, 26, 0.8)):
        d.polygon([(x + jx, y + jy), (x + jx + 34 * sc, y + jy + 8 * sc),
                   (x + jx + 6 * sc, y + jy + 10 * sc),
                   (x + jx + 2 * sc, y + jy + 18 * sc)],
                  fill=NAVY)
        d.polygon([(x + jx + 10 * sc, y + jy + 2 * sc),
                   (x + jx + 22 * sc, y + jy - 6 * sc),
                   (x + jx + 26 * sc, y + jy + 4 * sc)], fill=NAVY)


def icon_shield(d, x, y, s):
    """Shield dome stopping a missile, red and navy."""
    cx = x + s // 2
    d.arc([x + 6, y + 26, x + s - 6, y + s + 6], 180, 360, fill=SEA, width=4)
    d.arc([x + 20, y + 40, x + s - 20, y + s + 20], 180, 360, fill=SEA, width=3)
    d.polygon([(cx, y + 34), (cx + 26, y + 46), (cx + 22, y + 78),
               (cx, y + 92), (cx - 22, y + 78), (cx - 26, y + 46)], fill=NAVY)
    d.line([(cx, y + 52), (cx, y + 78)], fill=(255, 255, 255), width=3)
    d.line([(cx - 8, y + 60), (cx + 8, y + 60)], fill=(255, 255, 255), width=3)
    # incoming missile, broken off above the dome
    d.polygon([(x + s - 34, y + 2), (x + s - 6, y + 14), (x + s - 30, y + 22)],
              fill=RED)
    d.line([(x + s - 34, y + 6), (x + s - 46, y + 2)], fill=RED, width=3)
    starburst(d, x + s - 40, y + 26, 12, 4, GOLD, width=3)


def icon_clinic(d, x, y, s):
    """Clinic building with a red cross."""
    d.rectangle([x + 10, y + 30, x + s - 10, y + s - 12], fill=(255, 255, 255),
                outline=INK, width=2)
    d.rectangle([x + 10, y + 30, x + s - 10, y + 44], fill=NAVY)
    d.rectangle([x + s // 2 - 14, y + 48, x + s // 2 - 2, y + 72], fill=RED)
    d.rectangle([x + s // 2 - 20, y + 54, x + s // 2 + 4, y + 66], fill=RED)
    d.rectangle([x + 18, y + 74, x + 34, y + s - 12], fill=INK)
    d.rectangle([x + s - 34, y + 74, x + s - 18, y + s - 12], fill=INK)
    d.line([(x + 6, y + 22), (x + s - 6, y + 22)], fill=INK, width=3)


def icon_budget(d, x, y, s):
    """Rising bars with a euro coin."""
    base = y + s - 14
    for i, h in enumerate((24, 34, 30, 46, 56)):
        bx = x + 8 + i * 15
        d.rectangle([bx, base - h, bx + 10, base], fill=TEAL if i < 4 else GOLD)
    d.line([(x + 4, y + 22), (x + s - 30, y + 40)], fill=RED, width=3)
    d.ellipse([x + s - 36, y + 4, x + s - 2, y + 38], fill=GOLD, outline=INK,
              width=2)
    d.text((x + s - 28, y + 10), "€", font=F(SANS_B, 20), fill=INK)


# ------------------------------------------------------------------ page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 10], fill=DRED)
    center(d, 26, "THE WORLD TODAY", F(SERIF_B, 62), INK)
    rule(d, 100, width=3)
    center(d, 110, "SATURDAY 28 NOVEMBER 2026", F(SANS_B, 34), DRED)
    center(d, 148, "The world's news, in one page  •  Saturday's front page",
           F(SERIF, 17), GRAY)

    # ---- hero story: Kunar school blast ----
    hy, hh = 182, 258
    d.rounded_rectangle([M, hy, W - M, hy + hh], radius=6, fill=PANEL,
                        outline=HAIR, width=2)
    # illustration panel, left: school, blast, smoke
    ix, iy, iw, ih = M + 12, hy + 12, 330, hh - 24
    d.rounded_rectangle([ix, iy, ix + iw, iy + ih], radius=4, fill=SKY)
    d.ellipse([ix + 232, iy + 16, ix + 280, iy + 64], fill=(255, 226, 130))
    d.ellipse([ix + 24, iy + 26, ix + 104, iy + 54], fill=(255, 255, 255))
    d.ellipse([ix + 84, iy + 14, ix + 164, iy + 42], fill=(255, 255, 255))
    # school building
    d.rectangle([ix + 30, iy + 118, ix + 190, iy + ih - 30], fill=(238, 226, 198),
                outline=INK, width=2)
    d.polygon([(ix + 22, iy + 118), (ix + 110, iy + 92), (ix + 198, iy + 118)],
              fill=DRED)
    for wx in (48, 92, 136):
        d.rectangle([ix + wx, iy + 138, ix + wx + 22, iy + 162], fill=NAVY)
    d.rectangle([ix + 96, iy + 178, ix + 124, iy + ih - 30], fill=INK)
    # flag pole on the school
    d.line([(ix + 196, iy + 96), (ix + 196, iy + 118)], fill=INK, width=3)
    d.polygon([(ix + 196, iy + 96), (ix + 224, iy + 102), (ix + 196, iy + 110)],
              fill=TEAL)
    # explosion starburst beside the school
    starburst(d, ix + 262, iy + 128, 46, 14, ORANGE, width=6)
    starburst(d, ix + 262, iy + 128, 30, 9, RED, width=5)
    d.ellipse([ix + 252, iy + 118, ix + 272, iy + 138], fill=GOLD)
    # smoke clouds
    d.ellipse([ix + 226, iy + 66, ix + 286, iy + 96], fill=(120, 116, 108))
    d.ellipse([ix + 252, iy + 52, ix + 306, iy + 82], fill=(150, 146, 138))
    # ground
    d.rectangle([ix, iy + ih - 30, ix + iw, iy + ih], fill=(122, 140, 96))
    d.text((ix + 12, iy + ih - 26), "ASADABAD, KUNAR  •  AFGHANISTAN",
           font=F(SANS_B, 14), fill=(255, 255, 255))

    # hero text, right
    tx = M + 12 + iw + 20
    twd = W - M - tx - 14
    d.text((tx, hy + 16), "AFGHANISTAN  •  TOP STORY", font=F(SANS_B, 17), fill=RED)
    y = para(d, (tx, hy + 44), "Blast beside Afghan school kills seven pupils",
             F(SERIF_B, 33), INK, twd, 40)
    y = para(d, (tx, y + 6),
             "An explosion at a depot storing mining explosives beside a "
             "middle school in Asadabad, Kunar, killed seven students.",
             F(SANS, 19), INK, twd, 25)
    y = para(d, (tx, y + 8),
             "Up to 99 people were injured, officials say. The blast appears "
             "to have been caused by negligence at the depot, and the toll "
             "may rise.",
             F(SANS, 17), GRAY, twd, 23)

    # ---- grid of six stories ----
    stories = [
        ("UKRAINE", "Russia claims record 1,246 drones downed",
         "Moscow says its defences shot down 1,246 Ukrainian drones "
         "overnight — a claim not verified. Kyiv offers a Black Sea "
         "ceasefire to let food exports flow.",
         icon_drones),
        ("AUSTRALIA", "Conservatives sweep Victoria after 12 years",
         "Labor is swept from power in Victoria. Liberal leader Jess "
         "Wilson, 36, will be the state's first popularly elected "
         "female premier.",
         icon_ballot),
        ("TAIWAN", "Taiwan votes as China sends warplanes",
         "Voters choose mayors and councils in 22 cities and counties, "
         "plus a referendum on nuclear power, as China sends 33 "
         "warplanes and 8 warships.",
         icon_jets),
        ("SAUDI ARABIA", "Houthi missile over Riyadh intercepted",
         "Saudi air defences destroy a Houthi cruise missile aimed at "
         "the capital — the third weapon type fired at the kingdom in "
         "72 hours.",
         icon_shield),
        ("GAZA", "Israel admits strike that killed two MSF guards",
         "The army confirms it carried out the strike outside a clinic "
         "in Gaza City. The charity says 17 of its staff have now been "
         "killed in Gaza.",
         icon_clinic),
        ("GERMANY", "Germany passes record €556bn budget",
         "The Bundestag approves the 2027 budget by 317 votes to 260, "
         "with €210.4bn in new borrowing — the second-highest since "
         "the Second World War.",
         icon_budget),
    ]
    gx, gy = M, 456
    gw = (CW - 16) // 2
    gh = 148
    for i, (kick, head, body, icon) in enumerate(stories):
        cx = gx + (i % 2) * (gw + 16)
        cy = gy + (i // 2) * (gh + 14)
        d.rounded_rectangle([cx, cy, cx + gw, cy + gh], radius=6, fill=PANEL,
                            outline=HAIR, width=2)
        d.line([(cx + 12, cy + 30), (cx + gw - 12, cy + 30)], fill=HAIR, width=1)
        d.text((cx + 12, cy + 8), kick, font=F(SANS_B, 14), fill=RED)
        # render the icon on its own tile, shrunk to fit above the body text
        tile = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        icon(ImageDraw.Draw(tile), 0, 0, 100)
        tile = tile.resize((70, 70), Image.LANCZOS)
        img.paste(tile, (cx + gw - 84, cy + 6), tile)
        y = para(d, (cx + 12, cy + 38), head, F(SERIF_B, 21), INK,
                 gw - 116, 26)
        para(d, (cx + 12, cy + 88), body, F(SANS, 15), GRAY, gw - 24, 20)

    # ---- ticker ----
    ty = 938
    d.rectangle([M, ty, W - M, ty + 52], fill=NAVY)
    d.text((M + 12, ty + 16), "ALSO TODAY", font=F(SANS_B, 16), fill=(255, 214, 90))
    para(d, (M + 140, ty + 7),
         "Kenya: cult leader Paul Mackenzie guilty over 123 deaths  •  "
         "Peru: army helicopter crash kills 8; floods hit Peru and Ecuador  •  "
         "Kuwait: UN chief condemns drone attack; envoy summoned",
         F(SANS_B, 15), (255, 255, 255), W - M - 152, 19)

    # ---- footer ----
    center(d, 998, "Sources: AP  •  Reuters  •  BBC  •  ABC  •  Xinhua  •  One Turn",
           F(SANS, 13), GRAY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
