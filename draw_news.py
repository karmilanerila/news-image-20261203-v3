#!/usr/bin/env python3
"""Draw the V3 front page for news-image-20261203: 'ONE DAY'.

One broadsheet front page for Thursday 3 December 2026: masthead, one big
illustrated lead (Kyiv), two medium illustrated panels (Tianjin, Nepal),
a three-column brief index of 51 further stories, and a markets/sport footer.
Every story below was checked against reporting dated Thursday 3 Dec 2026
(Reuters, AP, AFP, CNN, BBC, Copernicus/WMO, TOI, Le Monde); the Mauritania
boat toll (first reported 1-2 Dec) is deliberately NOT used as a 3 Dec story.

Layout family is new for this account: V2 was masthead + 3 leads + a uniform
5x5 grid. V3 is a broadsheet hierarchy: masthead, full-width hero, two
panels, brief index, footer band. 54 stories total (3 illustrated + 51 brief).

Run:  python3 draw_news.py   -> writes entry.png (1024x1024, < 1 MiB).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (25, 23, 19)
RED = (164, 31, 31)
BLUE = (29, 78, 137)
GOLD = (176, 124, 24)
GREY = (92, 88, 80)
LIGHT_LINE = (201, 193, 174)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, fnt, max_w):
    """Truncate text with an ellipsis so it fits max_w pixels."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    ell = "..."
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if draw.textlength(text[:mid] + ell, font=fnt) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo] + ell


def vgrad(draw, box, top, bottom):
    """Vertical gradient inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for y in range(y0, y1):
        t = (y - y0) / span
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(x0, y), (x1, y)], fill=c)


# ---------------------------------------------------------------- stories
# (tag, headline) -- every headline verified against 3 Dec 2026 reporting.
LEADS = [
    ("KYIV",
     "MALL HIT ON THIRD DAY OF STRIKES",
     "Russian missile kills four at the Oasis mall in Obolon; 33 dead in three "
     "days of attacks. Kyiv will mourn on Friday."),
    ("TIANJIN",
     "KIM ENDS FIRST CHINA STATE VISIT",
     "Tours the port and a dairy after two days of talks with Xi; ties to a "
     "'new higher stage', Pyongyang says."),
    ("KATHMANDU",
     "NEPAL: 3,915 MISSING DECLARED DEAD",
     "August toll now 5,366, the worst disaster since the 2015 quake; families "
     "can finally claim death certificates."),
]

BRIEF = [
    ("UKRAINE", "24 dead from Wednesday counted"),
    ("UKRAINE", "Opera staff sweep up the glass"),
    ("UKRAINE", "Zaporizhzhia toll rises to 5 dead"),
    ("UKRAINE", "Friday declared day of mourning"),
    ("GERMANY", "Summons envoy over embassy hit"),
    ("EU", "Tougher visa checks for Russians agreed"),
    ("UK/FRANCE", "Reject 'fake' Kaliningrad call"),
    ("DENMARK", "Nearer France on nuclear shield"),
    ("NATO", "Ministers meet on airspace violations"),
    ("PARIS", "Summit targets shadow-fleet tankers"),
    ("GERMANY", "Voluntary service law passed"),
    ("FRANCE", "Le Pen: aid to Kyiv unaffordable"),
    ("GAZA", "Storms flood thousands of tents"),
    ("GAZA", "Boy, 5, dies as shelters flood"),
    ("GAZA", "500 troops may deploy in 60 days"),
    ("RIYADH", "Houthi missile intercepted"),
    ("SAUDI", "4 Syrian officers die in exercise"),
    ("HORMUZ", "More tankers hit sea mines"),
    ("SUDAN", "19m face hunger, UN warns"),
    ("SUDAN", "UAE quits Quad; US seeks ceasefire"),
    ("AFRICA", "UN seeks $2.8bn for Horn hunger"),
    ("CHESS", "Sindarov leads Gukesh 4-2"),
    ("PNG", "Parliament rejects Bougainville bid"),
    ("SEOUL", "US approves nuclear submarine sale"),
    ("INDIA", "Lok Sabha passes women's quota bill"),
    ("INDIA", "Rajya Sabha takes up three bills"),
    ("INDIA", "Opposition queries revamp plan"),
    ("PAPUA", "At least 17 killed in Wamena unrest"),
    ("CONGO", "Rebels pause advance near Uvira"),
    ("CHINA", "Beijing consults on EU carbon levy"),
    ("PARIS", "France, Dutch push joint AI projects"),
    ("CLIMATE", "November first month past 2C"),
    ("CLIMATE", "Strongest El Nino since 1950: WMO"),
    ("FIJI", "Disaster declared over drought"),
    ("CALIFORNIA", "Powerful storm lashes south"),
    ("WASHINGTON", "Trump: Warsh praised economy"),
    ("FED", "25bp hike seen at Dec 8-9 meeting"),
    ("JOBS", "Claims fall to 57 1/2-year low"),
    ("MARKETS", "Gold up, Brent down, bitcoin -11%"),
    ("BRAZIL", "Economy shrinks 0.4%"),
    ("RUPEE", "Near two-week low at 92.98"),
    ("INDIA", "RBI decision due Friday"),
    ("VENEZUELA", "Gonzalez returns after 2 years"),
    ("CRICKET", "India-NZ Test ends in draw"),
    ("BOXING", "Four Indian women in Cup finals"),
    ("NFL", "Chiefs beat Rams 17-10; Tucker back"),
    ("NBA", "Doncic's 45-pt triple-double wins it"),
    ("NBA", "Timberwolves rally from 24 down"),
    ("NBA", "Nets upset Thunder 119-111"),
    ("GOLF", "Woods shoots 77 in return"),
    ("FOOTBALL", "Liverpool win in stoppage time"),
]


# ------------------------------------------------------------- illustrations
def draw_kyiv(draw, box):
    """Dusk over Kyiv: skyline, the Oasis mall, fire glow, smoke, searchlights."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (43, 56, 84), (214, 138, 74))
    # low sun, half-hidden behind the skyline
    cx, cy = x0 + (x1 - x0) * 0.72, y0 + (y1 - y0) * 0.80
    for r, col in ((95, (232, 164, 90)), (66, (240, 190, 110)),
                   (40, (248, 214, 140))):
        draw.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=col)
    # distant skyline
    base = y1 - 30
    for bx, bw, bh in ((0, 90, 70), (95, 60, 96), (160, 110, 58),
                       (275, 70, 110), (350, 120, 64), (475, 80, 100),
                       (560, 110, 60), (675, 70, 92), (750, 120, 66),
                       (875, 100, 84)):
        draw.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(38, 44, 62))
        for wy in range(base - bh + 8, base - 6, 14):
            for wx in range(bx + 8, bx + bw - 6, 16):
                if (wx * 7 + wy * 3) % 5 == 0:
                    draw.rectangle([x0 + wx, wy, x0 + wx + 4, wy + 6],
                                   fill=(244, 196, 110))
    # the mall: three-storey block, glass front, roof hit
    mx0, my0, mx1, my1 = x0 + 330, base - 100, x0 + 640, base
    draw.rectangle([mx0, my0, mx1, my1], fill=(226, 220, 204))
    draw.rectangle([mx0, my0, mx1, my0 + 10], fill=(60, 58, 54))
    for gx in range(mx0 + 12, mx1 - 10, 26):
        draw.rectangle([gx, my0 + 18, gx + 16, my1 - 8], fill=(88, 110, 138))
    draw.rectangle([mx0 + 12, my1 - 34, mx1 - 12, my1 - 8], fill=(164, 31, 31))
    # fire on the roof
    fx, fy = (mx0 + mx1) // 2, my0 - 6
    for pts, col in (
            ([(fx - 46, fy + 8), (fx - 18, fy - 40), (fx + 4, fy - 14),
              (fx + 22, fy - 44), (fx + 48, fy + 8)], (230, 120, 30)),
            ([(fx - 28, fy + 8), (fx - 10, fy - 26), (fx + 6, fy - 10),
              (fx + 16, fy - 30), (fx + 30, fy + 8)], (248, 196, 60)),
            ([(fx - 14, fy + 8), (fx - 4, fy - 16), (fx + 12, fy + 8)],
             (252, 232, 150))):
        draw.polygon(pts, fill=col)
    # smoke plumes, kept low over the roof
    for sx, sy, sr in ((fx - 60, fy - 36, 18), (fx - 34, fy - 48, 22),
                       (fx + 6, fy - 56, 24), (fx + 48, fy - 44, 18),
                       (fx + 74, fy - 32, 14)):
        draw.ellipse([sx - sr, sy - sr * 0.7, sx + sr, sy + sr * 0.7],
                     fill=(96, 94, 90))
    # street line
    draw.rectangle([x0, base, x1, y1], fill=(30, 29, 27))
    draw.line([(x0, base), (x1, base)], fill=(244, 196, 110), width=2)


def draw_tianjin(draw, box):
    """Tianjin port at morning: cranes, containers, a ship on the Hai river."""
    x0, y0, x1, y1 = box
    vgrad(draw, box, (168, 196, 214), (226, 232, 234))
    # skyline
    base = y0 + int((y1 - y0) * 0.62)
    for bx, bw, bh in ((0, 46, 34), (52, 30, 52), (88, 60, 26),
                       (330, 52, 44), (388, 34, 60), (428, 56, 30)):
        draw.rectangle([x0 + bx, base - bh, x0 + bx + bw, base],
                       fill=(110, 126, 146))
    # cranes
    for cx in (170, 260):
        draw.line([(x0 + cx, base), (x0 + cx, y0 + 12)], fill=(52, 58, 66),
                  width=5)
        draw.line([(x0 + cx, y0 + 16), (x0 + cx + 74, y0 + 40)],
                  fill=(52, 58, 66), width=4)
        draw.line([(x0 + cx + 74, y0 + 40), (x0 + cx + 74, y0 + 62)],
                  fill=(52, 58, 66), width=2)
        draw.rectangle([x0 + cx + 66, y0 + 62, x0 + cx + 82, y0 + 76],
                       fill=(164, 31, 31))
    # container stacks
    cols = [(196, 72, 40), (164, 31, 31), (29, 78, 137), (176, 124, 24),
            (52, 120, 80)]
    for i, c in enumerate(cols):
        draw.rectangle([x0 + 150 + i * 56, base - 26, x0 + 150 + i * 56 + 50,
                        base - 6], fill=c)
    # river
    draw.rectangle([x0, base, x1, y1], fill=(74, 116, 148))
    for wy in range(base + 8, y1 - 4, 12):
        draw.line([(x0 + 10, wy), (x0 + 90, wy)], fill=(150, 190, 214), width=2)
        draw.line([(x0 + 200, wy + 5), (x0 + 320, wy + 5)],
                  fill=(150, 190, 214), width=2)
    # ship
    sx0, sy = x0 + 300, base + 12
    draw.polygon([(sx0, sy), (sx0 + 150, sy), (sx0 + 132, sy + 26),
                  (sx0 + 16, sy + 26)], fill=(38, 44, 62))
    draw.rectangle([sx0 + 30, sy - 18, sx0 + 120, sy], fill=(226, 220, 204))
    draw.rectangle([sx0 + 34, sy - 14, sx0 + 60, sy - 4], fill=(164, 31, 31))


def draw_nepal(draw, box):
    """Himalayan valley: snow peaks, the river, tents and houses below.
    All heights are fractions of the box height so the scene fits any panel."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    vgrad(draw, box, (158, 188, 210), (214, 226, 232))
    vy = y0 + int(h * 0.48)
    # peaks
    for p in (((x0 - 20, vy), (x0 + 130, y0 + int(h * 0.06)),
               (x0 + 280, vy)),
              ((x0 + 180, vy), (x0 + 330, y0 + int(h * 0.02)),
               (x0 + 480, vy)),
              ((x0 + 380, vy), (x0 + 470, y0 + int(h * 0.20)),
               (x0 + 540, vy))):
        draw.polygon(list(p), fill=(96, 104, 122))
    draw.polygon([(x0 + 100, y0 + int(h * 0.20)), (x0 + 130, y0 + int(h * 0.06)),
                  (x0 + 162, y0 + int(h * 0.22)), (x0 + 146, y0 + int(h * 0.30)),
                  (x0 + 130, y0 + int(h * 0.22)), (x0 + 114, y0 + int(h * 0.30))],
                 fill=(250, 250, 246))
    draw.polygon([(x0 + 306, y0 + int(h * 0.16)), (x0 + 330, y0 + int(h * 0.02)),
                  (x0 + 356, y0 + int(h * 0.18)), (x0 + 342, y0 + int(h * 0.26)),
                  (x0 + 330, y0 + int(h * 0.18)), (x0 + 318, y0 + int(h * 0.26))],
                 fill=(250, 250, 246))
    # valley floor
    draw.rectangle([x0, vy, x1, y1], fill=(122, 148, 96))
    # river
    draw.polygon([(x0 + 200, vy), (x0 + 260, vy), (x0 + 210, y1),
                  (x0 + 120, y1)], fill=(74, 116, 148))
    # houses + tents
    for hx, hy in ((40, vy + int(h * 0.10)), (120, vy + int(h * 0.22)),
                   (330, vy + int(h * 0.12)), (400, vy + int(h * 0.26))):
        draw.rectangle([x0 + hx, hy, x0 + hx + 34, hy + 18],
                       fill=(226, 220, 204))
        draw.polygon([(x0 + hx - 3, hy), (x0 + hx + 17, hy - 10),
                      (x0 + hx + 37, hy)], fill=(164, 31, 31))
    for tx in (70, 300, 360):
        ty = vy + int(h * 0.38)
        draw.polygon([(x0 + tx, ty + 14), (x0 + tx + 13, ty),
                      (x0 + tx + 26, ty + 14)], fill=(240, 238, 230))


# ------------------------------------------------------------------- layout
def scene(fn, box):
    """Render one illustration onto its own layer, clipped to its box."""
    w, h = box[2] - box[0], box[3] - box[1]
    layer = Image.new("RGB", (w, h), PAPER)
    fn(ImageDraw.Draw(layer), (0, 0, w, h))
    return layer


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=2)
    d.rectangle([14, 14, W - 15, H - 15], outline=LIGHT_LINE, width=1)

    # ---- masthead
    f_top = font(SANS_B, 14)
    f_name = font(SERIF_B, 60)
    f_day = font(SANS_B, 26)
    f_date = font(SANS, 20)
    total = len(LEADS) + len(BRIEF)
    d.text((24, 24), "THE WORLD IN ONE PAGE", font=f_top, fill=INK)
    right = f"{total} STORIES  •  SIX CONTINENTS"
    d.text((1000 - d.textlength(right, font=f_top), 24), right, font=f_top,
           fill=RED)
    d.text((24, 42), "ONE DAY", font=f_name, fill=INK)
    d.text((1000 - d.textlength("THURSDAY", font=f_day), 44), "THURSDAY",
           font=f_day, fill=INK)
    d.text((1000 - d.textlength("3 DECEMBER 2026", font=f_date), 74),
           "3 DECEMBER 2026", font=f_date, fill=BLUE)
    d.line([(24, 108), (1000, 108)], fill=INK, width=3)
    d.line([(24, 113), (1000, 113)], fill=INK, width=1)

    # ---- hero: Kyiv
    hx0, hy0, hx1, hy1 = 24, 120, 1000, 396
    img.paste(scene(draw_kyiv, (hx0, hy0, hx1, hy1 - 64)), (hx0, hy0))
    d.rectangle([hx0, hy1 - 64, hx1, hy1], fill=INK)
    f_hero = font(SANS_B, 27)
    f_stand = font(SANS, 14)
    d.text((hx0 + 12, hy1 - 58),
           "KYIV  —  MALL HIT ON THIRD DAY OF STRIKES", font=f_hero,
           fill=(250, 246, 236))
    d.text((hx0 + 12, hy1 - 26), fit(d, LEADS[0][2], f_stand, hx1 - hx0 - 24),
           font=f_stand, fill=(214, 208, 194))

    # ---- two panels
    f_panel = font(SANS_B, 18)
    f_ptag = font(SANS_B, 12)
    f_psub = font(SANS, 13)
    for i, (tag, head, sub) in enumerate(LEADS[1:]):
        px0 = 24 + i * 500
        px1 = px0 + 476
        py0, py1 = 404, 596
        d.rectangle([px0, py0, px1, py1], outline=GREY, width=1)
        if i == 0:
            img.paste(scene(draw_tianjin, (px0 + 1, py0 + 1, px1 - 1, py0 + 105)),
                      (px0 + 1, py0 + 1))
        else:
            img.paste(scene(draw_nepal, (px0 + 1, py0 + 1, px1 - 1, py0 + 105)),
                      (px0 + 1, py0 + 1))
        d.text((px0 + 10, py0 + 110), tag, font=f_ptag, fill=RED)
        d.text((px0 + 10, py0 + 126), fit(d, head, f_panel, 456), font=f_panel,
               fill=INK)
        d.line([(px0 + 10, py0 + 150), (px1 - 10, py0 + 150)], fill=RED, width=2)
        words, lines, cur = sub.split(), [], ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if d.textlength(trial, font=f_psub) <= 452:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        lines.append(cur)
        for j, ln in enumerate(lines[:2]):
            d.text((px0 + 10, py0 + 156 + j * 17), ln, font=f_psub, fill=INK)

    # ---- brief index
    f_sec = font(SANS_B, 20)
    f_note = font(SANS, 12)
    d.text((24, 606), "THE DAY IN BRIEF", font=f_sec, fill=INK)
    note = "All first reported Thursday 3 December 2026"
    d.text((1000 - d.textlength(note, font=f_note), 610), note, font=f_note,
           fill=GREY)
    d.line([(24, 634), (1000, 634)], fill=INK, width=2)
    f_tag = font(SANS_B, 12)
    f_txt = font(SANS, 12)
    cols_x = (24, 350, 676)
    for n, (tag, head) in enumerate(BRIEF):
        col, row = n % 3, n // 3
        x, y = cols_x[col], 644 + row * 18
        d.text((x, y), tag, font=f_tag, fill=RED)
        tx = x + d.textlength(tag + " ", font=f_tag)
        d.text((tx, y), fit(d, "— " + head, f_txt, 310 - (tx - x)),
               font=f_txt, fill=INK)

    # ---- footer band
    d.rectangle([24, 968, 1000, 1004], fill=INK)
    f_foot = font(SANS, 13)
    foot = ("MARKETS  Gold up, Brent down, Bitcoin -11%    •    SPORT  Chiefs "
            "17-10 Rams, Woods 77, Doncic 45")
    d.text((36, 978), foot, font=f_foot, fill=(240, 236, 226))
    return img


def main():
    assert len(BRIEF) == 51, f"brief must be 51, got {len(BRIEF)}"
    img = build()
    img.save("entry.png", format="PNG", optimize=True)
    n = os.path.getsize("entry.png")
    print(f"entry.png: {img.size[0]}x{img.size[1]} px, {n} bytes "
          f"({n / 1048576:.2f} MiB), stories={len(LEADS) + len(BRIEF)}")
    assert img.size == (1024, 1024)
    assert n <= 1048576, "over 1 MiB cap"


if __name__ == "__main__":
    main()
