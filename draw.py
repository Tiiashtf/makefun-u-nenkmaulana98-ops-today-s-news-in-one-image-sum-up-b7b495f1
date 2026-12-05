"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Newspaper style: masthead, one lead story with a drawn illustration,
six supporting stories in a two-column grid, and a footer news ticker.
Every story was checked against live news reports of 5-6 December 2026
(see the fact-check in STATUS.md); each card names its source and the
date 6 December 2026. Run: python3 draw.py  ->  writes entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36  # margin
PAPER = (248, 244, 234)
INK = (20, 20, 20)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
SKY = (226, 178, 138)   # dusk sky
SKY2 = (244, 214, 170)
SEA = (30, 77, 110)
SEA2 = (22, 58, 86)
GREY = (110, 110, 105)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS_IT = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, leading, color=INK):
    """Draw wrapped paragraph; return y after last line."""
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def rule(d, x0, x1, y, w=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


def draw_boat_panel(d, x0, y0, x1, y1):
    """Stylised uncrewed boat (Saronic Corsair) on the strait at dusk."""
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    horizon = y0 + int((y1 - y0) * 0.52)
    d.rectangle([x0 + 2, y0 + 2, x1 - 2, horizon], fill=SKY)
    d.rectangle([x0 + 2, horizon, x1 - 2, y1 - 2], fill=SEA)
    # low sun
    sx, sy, sr = x0 + 290, y0 + 52, 30
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(250, 226, 150),
              outline=(214, 164, 65), width=2)
    # distant tanker silhouette on the horizon
    tx, ty = x0 + 34, horizon - 26
    d.rectangle([tx, ty, tx + 96, horizon - 2], fill=(52, 52, 52))
    d.rectangle([tx + 70, ty - 16, tx + 82, ty], fill=(52, 52, 52))
    # drone boat: low grey hull, mast, red sensor dome
    bx, by = x0 + 96, horizon + 56
    d.polygon([(bx, by), (bx + 150, by), (bx + 132, by + 20),
               (bx + 16, by + 20)], fill=(32, 32, 32))
    d.line([(bx + 75, by), (bx + 75, by - 34)], fill=(32, 32, 32), width=4)
    d.ellipse([bx + 68, by - 44, bx + 82, by - 30], fill=RED)
    d.rectangle([bx + 96, by - 12, bx + 128, by - 2], fill=(74, 74, 74))
    # wake + waves
    for wx in (x0 + 30, x0 + 250):
        d.arc([wx, horizon + 96, wx + 56, horizon + 116], 180, 360,
              fill=(220, 235, 245), width=3)
    d.line([(bx + 8, by + 26), (bx + 60, by + 26)], fill=(180, 205, 225),
           width=2)
    d.text((x0 + 8, y1 - 26), "STRAIT OF HORMUZ",
           font=font(SANS_B, 15), fill=(225, 238, 248))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    title_f = font(SERIF, 66)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 30), title, font=title_f, fill=INK)
    d.text((M, 108), "SUNDAY, 6 DECEMBER 2026",
           font=font(SANS_B, 23), fill=INK)
    tag = "ONE DAY  ·  ONE PICTURE"
    d.text((W - M - d.textlength(tag, font=font(SANS_B, 20)), 112), tag,
           font=font(SANS_B, 20), fill=RED)
    rule(d, M, W - M, 142, 3)
    rule(d, M, W - M, 148, 1)

    # ---- lead story ----
    lx, lw = M, 566
    y = 164
    d.text((lx, y), "MIDDLE EAST  —  GULF FLASHPOINT",
           font=font(SANS_B, 21), fill=RED)
    y = 196
    head_f = font(SERIF, 44)
    d.text((lx, y), "IRAN CLAIMS US", font=head_f, fill=INK)
    d.text((lx, y + 50), "DRONE BOAT SEIZED", font=head_f, fill=INK)
    y = 312
    y = para(d, lx, y,
             "Iran's Revolutionary Guard says its navy seized an "
             "uncrewed US boat in the Strait of Hormuz overnight, "
             "hours after the same craft helped rescue a US F-16 "
             "pilot who ejected near Oman on Friday. Washington "
             "has not confirmed the seizure.",
             font(SANS, 20), lw, 27)
    y += 6
    d.text((lx, y), "Anadolu  ·  Reuters  ·  6 December 2026",
           font=font(SANS_IT, 16), fill=GREY)

    # illustration, right of the lead text
    px0, py0, px1, py1 = 622, 164, W - M, 452
    draw_boat_panel(d, px0, py0, px1, py1)
    d.text((px0, py1 + 8), "Drawn illustration: an uncrewed boat in the strait.",
           font=font(SANS_IT, 15), fill=GREY)

    rule(d, M, W - M, 502, 2)

    # ---- supporting stories, 2 columns x 3 rows ----
    stories = [
        ("GULF SHIPPING", "Three tankers hit off Fujairah",
         "Unknown projectiles strike three ships in 24 hours; "
         "three crew hurt and evacuated.",
         "UKMTO  ·  Reuters"),
        ("THE GAMBIA", "Gambia votes; result due tonight",
         "Barrow seeks a third term as 1.1m voters drop marbles "
         "into drums; the count is under way.",
         "Reuters"),
        ("PAKISTAN", "Reko Diq siege ends: eight dead",
         "Militants storm Barrick's copper-gold camp on Friday "
         "night; three foreigners among the dead.",
         "CNN  ·  Al Jazeera"),
        ("LEBANON", "Hezbollah vows more protests",
         "Qassem launches a political campaign against the "
         "government after it refers a case to the courts.",
         "Reuters"),
        ("ISRAEL", "Eisenkot faces deadline day",
         "His mandate expires on Sunday after the October vote "
         "left no majority; the president may extend it.",
         "Reuters"),
        ("INDIA", "Modi meets India's police chiefs",
         "The PM joins the 61st police chiefs' conference in "
         "Tirupati, then heads to a Madurai temple.",
         "PIB  ·  The Hindu"),
    ]
    col_w = 464
    col_x = [M, M + 488]
    row_y = [516, 640, 764]
    for i, (kick, head, deck, src) in enumerate(stories):
        x = col_x[i % 2]
        y = row_y[i // 2]
        d.text((x, y), kick, font=font(SANS_B, 17), fill=RED)
        y = para(d, x, y + 24, head, font(SANS_B, 24), col_w, 29)
        y = para(d, x, y + 2, deck, font(SANS, 17), col_w, 22,
                 color=(50, 50, 50))
        d.text((x, y + 4), src + "  ·  6 December 2026",
               font=font(SANS_IT, 14), fill=GREY)
        if i % 2 == 0:
            d.line([(x + col_w + 12, row_y[i // 2] + 4),
                    (x + col_w + 12, row_y[i // 2] + 116)],
                   fill=(200, 194, 178), width=1)

    # ---- footer ticker ----
    ty0, ty1 = 898, 972
    d.rectangle([M, ty0, W - M, ty1], fill=INK)
    ticker = ("ALSO:  UKMTO logs a fourth tanker incident off Fujairah  •  "
              "Tinubu and Ruto confirmed for Trump's Miami G20, 14–15 Dec  •  "
              "Eisenkot may seek a 14-day extension from President Herzog  •  "
              "Modi to visit Madurai's Subramaniya Swami Temple after the meet")
    para(d, M + 14, ty0 + 8, ticker, font(SANS, 17), W - 2 * M - 28, 22,
         color=(245, 245, 245))

    d.text((M, 980),
           "Stories of 5–6 December 2026, as reported by press time  ·  "
           "Drawn from live news reports — no photographs",
           font=font(SANS, 14), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
