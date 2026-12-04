#!/usr/bin/env python3
"""Render a one-page newspaper front page summing up 4 December 2026.

Draws the poster with PIL and saves it as entry.png (1024x1024).
Standard library + Pillow only; no network; deterministic output.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (24, 64, 120)
GREY = (90, 90, 90)
RULE = (60, 60, 60)
PANEL = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill=INK, leading=None, align="left"):
    if leading is None:
        leading = fnt.size + 3
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        if align == "center":
            tw = draw.textlength(ln, font=fnt)
            draw.text((x + (max_w - tw) / 2, y), ln, font=fnt, fill=fill)
        else:
            draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def scene_base(draw, x, y, w, h, sky, ground):
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    draw.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=ground)


def draw_scene(draw, kind, x, y, w, h):
    """Small drawn illustration for one story. Simple flat shapes."""
    if kind == "kyiv":
        scene_base(draw, x, y, w, h, (52, 68, 96), (38, 38, 44))
        for i, bw in enumerate([26, 18, 30, 16, 24]):
            bx = x + 6 + i * (w // 5)
            bh = 26 + (i % 3) * 10
            draw.rectangle([bx, y + h - 26 - bh, bx + bw, y + h - 26], fill=(20, 20, 26))
        cx, cy = x + int(w * 0.68), y + int(h * 0.30)
        for r, c in [(26, (255, 170, 40)), (18, (255, 210, 90)), (10, (255, 240, 170))]:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        for sx, sy, sr in [(0.30, 0.22, 9), (0.38, 0.16, 7), (0.45, 0.24, 6)]:
            draw.ellipse([x + int(w * sx) - sr, y + int(h * sy) - sr,
                          x + int(w * sx) + sr, y + int(h * sy) + sr], fill=(120, 120, 120))
    elif kind == "train":
        scene_base(draw, x, y, w, h, (150, 190, 220), (90, 90, 90))
        # mountains behind the train
        draw.polygon([(x, y + int(h * 0.62)), (x + int(w * 0.3), y + int(h * 0.18)),
                      (x + int(w * 0.55), y + int(h * 0.62))], fill=(110, 140, 120))
        draw.rectangle([x + 8, y + int(h * 0.30), x + w - 8, y + int(h * 0.62)], fill=(30, 60, 110))
        draw.rectangle([x + 8, y + int(h * 0.30), x + w - 8, y + int(h * 0.38)], fill=(200, 40, 40))
        for i in range(5):
            wx = x + 16 + i * (w // 6)
            draw.rectangle([wx, y + int(h * 0.42), wx + 16, y + int(h * 0.54)], fill=(255, 230, 140))
        draw.rectangle([x, y + int(h * 0.66), x + w, y + int(h * 0.70)], fill=(40, 40, 40))
    elif kind == "elnino":
        scene_base(draw, x, y, w, h, (255, 200, 110), (20, 90, 140))
        cx, cy = x + int(w * 0.72), y + int(h * 0.30)
        for r, c in [(24, (255, 120, 30)), (16, (255, 170, 60)), (9, (255, 220, 120))]:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        for i in range(4):
            wy = y + int(h * (0.66 + i * 0.09))
            draw.arc([x + 4, wy - 8, x + w - 4, wy + 8], 0, 180, fill=(255, 255, 255), width=3)
        draw.rectangle([x + 14, y + 14, x + 22, y + int(h * 0.55)], fill=(255, 255, 255), outline=RED, width=2)
        draw.rectangle([x + 16, y + int(h * 0.30), x + 20, y + int(h * 0.55)], fill=RED)
        draw.ellipse([x + 11, y + int(h * 0.52), x + 25, y + int(h * 0.66)], fill=RED)
    elif kind == "gaza":
        scene_base(draw, x, y, w, h, (90, 110, 140), (120, 100, 80))
        for i in range(3):
            tx = x + 8 + i * (w // 3)
            draw.polygon([(tx, y + h - 18), (tx + int(w * 0.16), y + int(h * 0.30)),
                          (tx + int(w * 0.32), y + h - 18)], fill=(230, 220, 190))
        for i in range(14):
            rx = x + 6 + (i * 13) % (w - 8)
            ry = y + 6 + (i * 7) % int(h * 0.5)
            draw.line([rx, ry, rx - 3, ry + 8], fill=(200, 220, 240), width=2)
    elif kind == "quake":
        scene_base(draw, x, y, w, h, (200, 220, 235), (70, 80, 90))
        draw.polygon([(x, y + h), (x + int(w * 0.4), y + int(h * 0.55)),
                      (x + int(w * 0.55), y + h)], fill=(50, 55, 60))
        draw.polygon([(x + w, y + h), (x + int(w * 0.6), y + int(h * 0.6)),
                      (x + int(w * 0.75), y + h)], fill=(50, 55, 60))
        for i in range(3):
            wy = y + int(h * (0.72 + i * 0.08))
            draw.arc([x + 6, wy - 7, x + w - 6, wy + 7], 180, 360, fill=(255, 255, 255), width=3)
        pts = []
        for i in range(20):
            px = x + 8 + i * ((w - 16) // 19)
            py = y + int(h * 0.30) + (14 if i % 4 == 2 else (-10 if i % 4 == 0 else 0))
            pts.append((px, py))
        draw.line(pts, fill=RED, width=2)
    elif kind == "parliament":
        scene_base(draw, x, y, w, h, (170, 200, 230), (100, 110, 100))
        draw.rectangle([x + int(w * 0.2), y + int(h * 0.42), x + int(w * 0.8), y + h - 14], fill=(235, 225, 200))
        draw.pieslice([x + int(w * 0.35), y + int(h * 0.12), x + int(w * 0.65), y + int(h * 0.48)],
                      180, 360, fill=(200, 120, 60))
        for i in range(4):
            cx = x + int(w * (0.28 + i * 0.15))
            draw.rectangle([cx, y + int(h * 0.55), cx + 8, y + h - 14], fill=(180, 160, 130))
    elif kind == "senate":
        scene_base(draw, x, y, w, h, (120, 130, 160), (90, 70, 60))
        draw.rectangle([x + 6, y + int(h * 0.55), x + w - 6, y + int(h * 0.72)], fill=(120, 80, 50))
        for i in range(3):
            fx = x + int(w * (0.22 + i * 0.28))
            draw.ellipse([fx - 9, y + int(h * 0.30), fx + 9, y + int(h * 0.48)], fill=(240, 210, 180))
            draw.rectangle([fx - 12, y + int(h * 0.46), fx + 12, y + int(h * 0.56)], fill=(40, 40, 60))
        draw.rectangle([x + int(w * 0.42), y + int(h * 0.74), x + int(w * 0.58), y + int(h * 0.92)],
                       fill=(30, 30, 30))
        draw.rectangle([x + int(w * 0.46), y + int(h * 0.78), x + int(w * 0.54), y + int(h * 0.88)],
                       fill=(60, 200, 120))
    elif kind == "nobel":
        scene_base(draw, x, y, w, h, (200, 210, 225), (140, 120, 90))
        cx, cy = x + w // 2, y + int(h * 0.42)
        draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(220, 180, 60), outline=(150, 110, 20), width=3)
        draw.text((cx - 8, cy - 12), "N", font=font(SERIF, 26), fill=(120, 80, 10))
        draw.rectangle([cx - 4, cy + 26, cx + 4, y + h - 10], fill=(180, 40, 40))
    elif kind == "sudan":
        scene_base(draw, x, y, w, h, (240, 200, 130), (190, 160, 100))
        draw.polygon([(x, y + h), (x + int(w * 0.5), y + int(h * 0.45)), (x + w, y + h)], fill=(210, 180, 110))
        for i, c in enumerate([(0, 120, 60), (200, 40, 40), (30, 60, 140)]):
            fx = x + int(w * (0.2 + i * 0.3))
            draw.line([fx, y + int(h * 0.25), fx, y + int(h * 0.62)], fill=(60, 60, 60), width=2)
            draw.polygon([(fx, y + int(h * 0.25)), (fx + 18, y + int(h * 0.31)), (fx, y + int(h * 0.37))], fill=c)
    elif kind == "bus":
        scene_base(draw, x, y, w, h, (150, 170, 150), (90, 90, 80))
        draw.polygon([(x, y + h), (x + int(w * 0.55), y + int(h * 0.35)), (x + w, y + h)], fill=(110, 120, 110))
        draw.rectangle([x + int(w * 0.30), y + int(h * 0.55), x + int(w * 0.75), y + int(h * 0.80)],
                       fill=(220, 180, 40))
        for i in range(3):
            wx = x + int(w * (0.35 + i * 0.13))
            draw.rectangle([wx, y + int(h * 0.60), wx + 12, y + int(h * 0.70)], fill=(180, 220, 240))
    elif kind == "mexico":
        scene_base(draw, x, y, w, h, (220, 190, 160), (120, 100, 80))
        for i, off in enumerate([0, 6, -4]):
            bx = x + 10 + i * (w // 3)
            draw.rectangle([bx + off, y + int(h * 0.35), bx + off + int(w * 0.24), y + h - 16],
                           fill=(200, 150, 110))
            draw.rectangle([bx + off + 6, y + int(h * 0.42), bx + off + 16, y + int(h * 0.50)],
                           fill=(255, 240, 180))
        draw.line([x + 8, y + int(h * 0.30), x + w - 8, y + int(h * 0.30)], fill=RED, width=2)
    elif kind == "chess":
        scene_base(draw, x, y, w, h, (210, 200, 185), (120, 100, 80))
        bs = int(h * 0.62)
        bx0, by0 = x + (w - bs) // 2, y + int(h * 0.12)
        for r in range(4):
            for c in range(4):
                col = (240, 230, 210) if (r + c) % 2 == 0 else (60, 50, 40)
                draw.rectangle([bx0 + c * bs // 4, by0 + r * bs // 4,
                                bx0 + (c + 1) * bs // 4, by0 + (r + 1) * bs // 4], fill=col)
        draw.ellipse([bx0 + 4, by0 + 4, bx0 + 18, by0 + 18], fill=(255, 255, 255), outline=INK, width=2)
        draw.ellipse([bx0 + bs - 18, by0 + bs - 18, bx0 + bs - 4, by0 + bs - 4], fill=(20, 20, 20))
    elif kind == "markets":
        scene_base(draw, x, y, w, h, (190, 220, 200), (60, 90, 70))
        pts = [(x + 8, y + int(h * 0.70)), (x + int(w * 0.3), y + int(h * 0.55)),
               (x + int(w * 0.5), y + int(h * 0.62)), (x + int(w * 0.72), y + int(h * 0.35)),
               (x + w - 8, y + int(h * 0.20))]
        draw.line(pts, fill=(0, 140, 60), width=4)
        draw.polygon([(x + w - 20, y + int(h * 0.20)), (x + w - 8, y + int(h * 0.20)),
                      (x + w - 14, y + int(h * 0.32))], fill=(0, 140, 60))
        draw.text((x + 8, y + 8), "+2%", font=font(SANS_B, 20), fill=(0, 120, 50))


def panel(draw, x, y, w, h, tag, headline, caption, kind, head_size=12, cap_size=10, img_frac=0.44):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=RULE, width=1)
    ih = int(h * img_frac)
    draw_scene(draw, kind, x + 1, y + 1, w - 2, ih)
    ty = y + ih + 5
    draw.text((x + 7, ty), tag, font=font(SANS_B, 10), fill=RED)
    ty += 14
    ty = text_block(draw, x + 7, ty, headline, font(SANS_B, head_size), w - 14, leading=head_size + 3)
    if caption:
        text_block(draw, x + 7, ty + 2, caption, font(SANS, cap_size), w - 14, leading=cap_size + 3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16  # margin
    # ---- Masthead ----
    d.text((M, 4), "THE WORLD IN ONE PAGE", font=font(SERIF, 44), fill=INK)
    d.text((W - M - d.textlength("No. 338  •  ONE DAY, ONE PAGE", font=font(SANS, 11)), 12),
           "No. 338  •  ONE DAY, ONE PAGE", font=font(SANS, 11), fill=GREY)
    d.line([M, 58, W - M, 58], fill=RULE, width=2)
    d.text((M, 64), "FRIDAY 4 DECEMBER 2026", font=font(SERIF, 30), fill=RED)
    d.text((W - M - d.textlength("Every story below happened on this day", font=font(SANS, 12)), 74),
           "Every story below happened on this day", font=font(SANS, 12), fill=GREY)
    d.line([M, 100, W - M, 100], fill=RULE, width=2)

    # ---- Date check box ----
    y = 106
    d.rectangle([M, y, W - M, y + 24], fill=(255, 250, 220), outline=RED, width=2)
    d.text((M + 8, y + 5),
           "DATE CHECK:  Every story on this page happened or was first reported on FRIDAY 4 DECEMBER 2026.",
           font=font(SANS_B, 12), fill=INK)

    # ---- Heroes (3 across) ----
    y = 138
    hw = (W - 2 * M - 2 * 10) // 3
    hh = 222
    heroes = [
        ("UKRAINE  •  WAR", "Russia's drone blitz hits Kyiv for a third day",
         "At least 17 killed nationwide — some reports say 21. German Embassy damaged; Kharkiv bus station hit: 6 killed, 34 hurt. Rubio warns at NATO the war could spread.",
         "kyiv"),
        ("CHINA  •  BEIJING", "Kim Jong Un arrives in Beijing by armoured train",
         "North Korea's leader begins his first state visit to China for a summit with President Xi Jinping.",
         "train"),
        ("CLIMATE  •  WORLD", "Strongest El Niño on record set to peak",
         "The strongest El Niño ever recorded is set to peak in December–January and persist into 2027, prolonging extreme-weather risk, the UN/WMO said.",
         "elnino"),
    ]
    for i, (tag, head, cap, kind) in enumerate(heroes):
        panel(d, M + i * (hw + 10), y, hw, hh, tag, head, cap, kind, head_size=16, cap_size=10, img_frac=0.44)

    # ---- Scenes row 1 (5) ----
    y = 368
    sw = (W - 2 * M - 4 * 8) // 5
    sh = 146
    row1 = [
        ("GAZA", "Winter rain floods displacement tents",
         "First 500 troops of a US-led force to deploy within 60 days.", "gaza"),
        ("ALASKA, USA", "Magnitude 7.5 quake off the Aleutians",
         "A tsunami warning was issued after the quake.", "quake"),
        ("INDIA", "Parliament passes women's reservation Bills",
         "The Rajya Sabha passed the reservation and delimitation Bills.", "parliament"),
        ("USA  •  SENATE", "Nvidia chief grilled over chips reaching China",
         "Jensen Huang faced a public Senate grilling; Trump backed him.", "senate"),
        ("NORWAY", "Nobel Peace Prize committee chair removed",
         "The ruling Labour Party removed the chair as its nominee.", "nobel"),
    ]
    for i, (tag, head, cap, kind) in enumerate(row1):
        panel(d, M + i * (sw + 8), y, sw, sh, tag, head, cap, kind, head_size=11, cap_size=9, img_frac=0.44)

    # ---- Scenes row 2 (5) ----
    y = 522
    row2 = [
        ("SUDAN", "UAE withdraws from Quad group on Sudan",
         "The UAE pulled out of the Quad group working on Sudan.", "sudan"),
        ("MYANMAR", "Bus crash kills at least 24",
         "Students and staff among the dead as the bus left the road.", "bus"),
        ("MEXICO", "Magnitude 6.8 quake rattles the south",
         "The quake was felt in the capital, Mexico City.", "mexico"),
        ("CHESS  •  GENEVA", "Gukesh draws Game 7 of the world title match",
         "India's D Gukesh drew with Javokhir Sindarov in Geneva.", "chess"),
        ("MARKETS", "AI stocks lead a global market recovery",
         "Investors returned to AI shares; South Korea's KOSPI jumped 2%.", "markets"),
    ]
    for i, (tag, head, cap, kind) in enumerate(row2):
        panel(d, M + i * (sw + 8), y, sw, sh, tag, head, cap, kind, head_size=11, cap_size=9, img_frac=0.44)

    # ---- One-line stories (two columns) ----
    y = 676
    d.text((M, y), "ALSO ON 4 DECEMBER", font=font(SANS_B, 13), fill=RED)
    d.line([M, y + 18, W - M, y + 18], fill=RULE, width=1)
    items_left = [
        "Russia summoned the French and British ambassadors over a fake transcript.",
        "Trump declared Syria eligible for future US military aid.",
        "Hezbollah supporters blocked roads in Beirut for a second day.",
        "Saudi Arabia vowed a firm response to Houthi attacks.",
        "Six Israeli MPs defected from Bennett's party; talks with Eisenkot began.",
        "The UN appealed for $2.8 billion to fight hunger in the Horn of Africa.",
        "Nepal declared 3,915 missing in the August floods dead; toll now 5,366.",
        "A migrant boat capsized off the Mauritania coast.",
        "Ecuadorian journalist Tomas Beltran was murdered; condemned on 4 Dec.",
        "A magnitude 5.5 earthquake struck Turkey's Corum province.",
    ]
    items_right = [
        "Venezuela's earthquake recovery bill put at $21.95 billion, the UN said.",
        "Lithuania plans a $43 million armoured-vehicle training area near Belarus.",
        "Zelenskyy: the US Pentagon is still stalling on Patriot deliveries.",
        "Senator Bernie Sanders declared a national emergency on AI.",
        "Trump seeks a $1.5 trillion US military budget.",
        "Iran is beating the US blockade, earning about $1 billion — WSJ.",
        "China moved US scholar Min Zin to a detention centre for criminals.",
        "People in Cuba braved waves to salvage goods from a sunken cargo ship.",
        "Two rare white lion cubs drew crowds at Peshawar Zoo in Pakistan.",
        "India's central bank announces its policy decision today; Sensex fell.",
    ]
    col_w = (W - 2 * M - 20) // 2
    ly = y + 24
    for it in items_left:
        ly = text_block(d, M + 8, ly, "•  " + it, font(SANS, 10), col_w - 8, leading=13)
    ry = y + 24
    for it in items_right:
        ry = text_block(d, M + col_w + 28, ry, "•  " + it, font(SANS, 10), col_w - 8, leading=13)
    y = max(ly, ry) + 6

    # ---- UTC timeline ----
    d.rectangle([M, y, W - M, y + 42], fill=(235, 240, 248), outline=RULE, width=1)
    d.text((M + 8, y + 4), "THE DAY IN UTC", font=font(SANS_B, 11), fill=BLUE)
    tl = ("00:18  Third day of strikes kills four in Kyiv   •   00:47  Zelenskyy on Patriot interceptors   •   "
          "01:00  Rubio warns at NATO of spillover   •   01:23  Norway removes Nobel chair   •   "
          "Early hours  Kim Jong Un arrives in Beijing")
    text_block(d, M + 8, y + 19, tl, font(SANS, 10), W - 2 * M - 16, leading=13)
    y += 50

    # ---- Numbers strip ----
    d.rectangle([M, y, W - M, y + 38], fill=(255, 250, 220), outline=RULE, width=1)
    nums = ("THE NUMBERS:  17–21 killed in Ukraine strikes  •  7.5 Aleutian quake  •  6.8 Mexico quake  •  "
            "$2.8B UN hunger appeal  •  24 killed in Myanmar bus crash  •  500 troops for Gaza  •  "
            "$1.5T US military budget sought  •  KOSPI +2%  •  5,366 Nepal flood toll")
    text_block(d, M + 8, y + 5, nums, font(SANS_B, 10), W - 2 * M - 16, leading=13)
    y += 46

    # ---- World map strip ----
    map_h = 1024 - 8 - y
    d.rectangle([M, y, W - M, y + map_h], fill=(225, 235, 245), outline=RULE, width=1)
    d.text((M + 8, y + 4),
           "WHERE IT HAPPENED — Kyiv  •  Beijing  •  Gaza  •  Alaska  •  Delhi  •  Mexico  •  Geneva  •  Yangon",
           font=font(SANS_B, 10), fill=BLUE)
    map_y = y + 20
    d.ellipse([M + 30, map_y, M + 130, map_y + 16], fill=(150, 180, 140))
    d.ellipse([M + 90, map_y + 10, M + 150, map_y + 20], fill=(150, 180, 140))
    d.ellipse([M + 300, map_y, M + 420, map_y + 14], fill=(150, 180, 140))
    d.ellipse([M + 380, map_y + 10, M + 520, map_y + 20], fill=(150, 180, 140))
    d.ellipse([M + 250, map_y + 10, M + 300, map_y + 22], fill=(150, 180, 140))
    d.ellipse([M + 560, map_y + 12, M + 620, map_y + 20], fill=(150, 180, 140))
    pins = [("Kyiv", 365), ("Beijing", 505), ("Gaza", 312), ("Alaska", 60),
            ("Delhi", 450), ("Mexico", 110), ("Geneva", 338), ("Yangon", 480)]
    for name, px in pins:
        d.ellipse([M + px - 4, map_y + 2, M + px + 4, map_y + 10], fill=RED, outline=(255, 255, 255), width=1)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
