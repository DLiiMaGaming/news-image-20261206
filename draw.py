#!/usr/bin/env python3
"""Render the 6 December 2026 world-news poster to entry.png.

A newspaper front page: masthead with the date, six numbered stories
from six regions/fields, and a footer strip with two more headlines.
All facts are from news first reported on Sunday 6 December 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (251, 247, 238)
INK = (17, 17, 17)
WHITE = (255, 255, 255)
GOLD = (251, 191, 36)
NAVY = (30, 58, 95)
GREY = (90, 86, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("GAZA", (185, 28, 28),
     "Hamas military chief killed in Gaza",
     "Israel says its forces killed the Hamas military wing chief in an overnight raid."),
    ("UNITED STATES", (30, 58, 95),
     "Fort Hood gunman executed by firing squad",
     "First US military execution since 1961, for the 2009 attack that killed 13."),
    ("PAKISTAN", (15, 118, 110),
     "8 hostages killed at Reko Diq mine",
     "Gunmen storm a mining site; two Australians among the workers taken hostage."),
    ("UKRAINE", (37, 99, 235),
     "Russian strikes kill 12; dam targeted",
     "Zelensky arrives in Britain for talks as the attacks on Ukraine continue."),
    ("PAPUA, INDONESIA", (194, 65, 12),
     "Riots kill 60+; 11,000 flee homes",
     "Death toll rises in Papua unrest as thousands leave the worst-hit areas."),
    ("AUSTRALIA", (109, 40, 217),
     "Under-16s off social media",
     "1.5 million accounts removed as the world's first under-16 ban takes effect."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 132], fill=INK)
    d.text((28, 20), "WORLD NEWS", font=font(SERIF_B, 56), fill=WHITE)
    d.text((28, 92), "THE DAY IN ONE IMAGE", font=font(SANS_B, 22),
           fill=(200, 200, 200))
    date = "SUNDAY 6 DECEMBER 2026"
    dw = d.textlength(date, font=font(SANS_B, 28))
    d.text((W - 28 - dw, 30), date, font=font(SANS_B, 28), fill=GOLD)
    d.text((W - 28 - d.textlength("ALL THE DAY'S BIGGEST STORIES",
                                  font=font(SANS, 20)), 92),
           "ALL THE DAY'S BIGGEST STORIES", font=font(SANS, 20),
           fill=(200, 200, 200))
    d.rectangle([0, 132, W, 138], fill=GOLD)

    # --- Story grid: 2 columns x 3 rows ---------------------------------
    margin, gutter = 26, 20
    top, bottom = 158, 938
    col_w = (W - 2 * margin - gutter) // 2
    row_h = (bottom - top - 2 * gutter) // 3
    head_f = font(SANS_B, 29)
    sub_f = font(SANS, 21)
    kick_f = font(SANS_B, 21)
    num_f = font(SERIF_B, 30)

    for i, (kicker, color, head, sub) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (col_w + gutter)
        y0 = top + row * (row_h + gutter)
        x1, y1 = x0 + col_w, y0 + row_h
        d.rectangle([x0, y0, x1, y1], fill=WHITE)
        d.rectangle([x0, y0, x0 + 10, y1], fill=color)
        d.rectangle([x0, y0, x1, y0 + 3], fill=color)
        # number badge
        d.ellipse([x0 + 20, y0 + 18, x0 + 62, y0 + 60], fill=color)
        num = str(i + 1)
        nw = d.textlength(num, font=num_f)
        d.text((x0 + 41 - nw / 2, y0 + 20), num, font=num_f, fill=WHITE)
        # kicker
        d.text((x0 + 76, y0 + 24), kicker, font=kick_f, fill=color)
        # headline, up to 2 lines
        lines = wrap(d, head, head_f, col_w - 44)[:2]
        y = y0 + 72
        for line in lines:
            d.text((x0 + 24, y), line, font=head_f, fill=INK)
            y += 36
        # sub, up to 3 lines
        slines = wrap(d, sub, sub_f, col_w - 44)[:3]
        y += 8
        for line in slines:
            d.text((x0 + 24, y), line, font=sub_f, fill=GREY)
            y += 28

    # --- Footer strip ----------------------------------------------------
    d.rectangle([0, 958, W, H], fill=NAVY)
    foot = "ALSO:  Verstappen wins the Abu Dhabi Grand Prix  •  Schumer to retire in 2028"
    fw = d.textlength(foot, font=font(SANS_B, 21))
    d.text(((W - fw) / 2, 982), foot, font=font(SANS_B, 21), fill=WHITE)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
