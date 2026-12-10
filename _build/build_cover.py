# -*- coding: utf-8 -*-
"""Creates product cover / listing thumbnail (square + horizontal)."""
import os
from PIL import Image, ImageDraw, ImageFont

from _paths import OUT, FB, FR

NAVY = (31, 42, 68)
NAVY2 = (24, 33, 56)
ACCENT = (46, 92, 138)
GOLD = (240, 190, 90)
WHITE = (255, 255, 255)
LIGHT = (210, 222, 238)


def vgrad(w, h, top, bottom):
    base = Image.new("RGB", (w, h), top)
    draw = ImageDraw.Draw(base)
    for y in range(h):
        t = y / h
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (w, y)], fill=c)
    return base


def make_cover(w, h, fname, title_lines, sub, badge, bullets):
    img = vgrad(w, h, NAVY, NAVY2)
    d = ImageDraw.Draw(img)
    scale = w / 2000

    def f(path, size):
        return ImageFont.truetype(path, int(size * scale))

    # top accent bar
    d.rectangle([0, 0, w, int(18 * scale)], fill=ACCENT)
    # badge
    bf = f(FB, 46)
    bw = d.textlength(badge, font=bf)
    pad = int(28 * scale)
    bx0 = int(w / 2 - bw / 2 - pad)
    by0 = int(150 * scale)
    d.rounded_rectangle([bx0, by0, int(w / 2 + bw / 2 + pad), by0 + int(90 * scale)],
                        radius=int(45 * scale), fill=GOLD)
    d.text((w / 2, by0 + int(45 * scale)), badge, font=bf, fill=NAVY, anchor="mm")

    # title
    y = int(330 * scale)
    tf = f(FB, 150)
    for line in title_lines:
        d.text((w / 2, y), line, font=tf, fill=WHITE, anchor="mm")
        y += int(165 * scale)

    # subtitle
    y += int(20 * scale)
    sf = f(FR, 58)
    d.text((w / 2, y), sub, font=sf, fill=LIGHT, anchor="mm")
    y += int(110 * scale)

    # divider
    d.line([(int(w * 0.2), y), (int(w * 0.8), y)], fill=ACCENT, width=int(4 * scale))
    y += int(70 * scale)

    # bullets (left-aligned with drawn gold checkmarks)
    lf = f(FB, 62)
    left = int(w * 0.16)
    cs = int(34 * scale)  # checkmark size
    for b in bullets:
        cy = y
        # draw checkmark
        d.line([(left, cy), (left + cs * 0.4, cy + cs * 0.5)], fill=GOLD, width=int(10 * scale))
        d.line([(left + cs * 0.4, cy + cs * 0.5), (left + cs * 1.1, cy - cs * 0.6)],
               fill=GOLD, width=int(10 * scale))
        d.text((left + int(70 * scale), y), b, font=lf, fill=WHITE, anchor="lm")
        y += int(95 * scale)

    # footer ribbon
    d.rectangle([0, h - int(120 * scale), w, h], fill=ACCENT)
    ff = f(FB, 50)
    d.text((w / 2, h - int(60 * scale)),
           "Works with ChatGPT  •  Claude  •  Gemini", font=ff, fill=WHITE, anchor="mm")

    img.save(os.path.join(OUT, fname), quality=95)
    print("Saved", fname)


make_cover(2000, 2000, "COVER_main_square.png",
           ["AI JOB-SEARCH", "TOOLKIT"],
           "Land Your Dream Job — Faster, With AI",
           "6 PREMIUM FILES  •  100+ AI PROMPTS",
           ["ATS Resume + Cover Letter Templates",
            "100+ Copy-Paste AI Prompts",
            "Job Tracker + LinkedIn Checklist",
            "Interview & Salary Scripts"])

make_cover(2000, 1334, "COVER_horizontal.png",
           ["AI JOB-SEARCH TOOLKIT"],
           "Resume • Cover Letter • LinkedIn • Interview • Salary",
           "100+ AI PROMPTS  •  6 FILES",
           ["Editable Resume & Cover Letter Templates",
            "100+ AI Prompts + Tracker + Checklists"])
print("done")
