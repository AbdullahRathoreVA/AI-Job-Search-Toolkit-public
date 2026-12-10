# -*- coding: utf-8 -*-
"""Fiverr gig image (1280x769) + a tall Kindle/KDP cover (1600x2560)."""
import os
from PIL import Image, ImageDraw, ImageFont

from _paths import OUT, FB, FR
NAVY = (31, 42, 68); NAVY2 = (24, 33, 56); ACCENT = (46, 92, 138)
GOLD = (224, 169, 59); WHITE = (255, 255, 255); LIGHT = (210, 222, 238)


def vgrad(w, h, top, bottom):
    base = Image.new("RGB", (w, h), top); d = ImageDraw.Draw(base)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return base


def check(d, x, y, s, color=GOLD, wd=7):
    d.line([(x, y), (x + s * 0.4, y + s * 0.5)], fill=color, width=wd)
    d.line([(x + s * 0.4, y + s * 0.5), (x + s * 1.1, y - s * 0.6)], fill=color, width=wd)


# ---------- FIVERR GIG IMAGE 1280x769 ----------
W, H = 1280, 769
img = vgrad(W, H, NAVY, NAVY2); d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 10], fill=ACCENT)
# badge
bf = ImageFont.truetype(FB, 26)
badge = "AI JOB-SEARCH TOOLKIT"
bw = d.textlength(badge, font=bf)
d.rounded_rectangle([60, 70, 60 + bw + 48, 124], radius=27, fill=GOLD)
d.text((60 + 24 + bw / 2, 97), badge, font=bf, fill=NAVY, anchor="mm")
# headline
d.text((60, 180), "Land Your Dream Job", font=ImageFont.truetype(FB, 74), fill=WHITE, anchor="lm")
d.text((60, 256), "Faster — With AI", font=ImageFont.truetype(FB, 74), fill=GOLD, anchor="lm")
# bullets
bullets = ["ATS Resume + Cover Letter Templates", "100+ Copy-Paste AI Prompts",
           "Job Tracker + LinkedIn Checklist", "Works with ChatGPT, Claude & Gemini"]
lf = ImageFont.truetype(FB, 34)
y = 350
for b in bullets:
    check(d, 64, y, 26, GOLD, 7)
    d.text((120, y), b, font=lf, fill=WHITE, anchor="lm")
    y += 64
# footer ribbon
d.rectangle([0, H - 78, W, H], fill=ACCENT)
d.text((W / 2, H - 39), "Instant Download  •  Editable in Word / Google Docs",
       font=ImageFont.truetype(FB, 30), fill=WHITE, anchor="mm")
img.save(os.path.join(OUT, "FIVERR_gig_image.png"), quality=95)
print("Saved FIVERR_gig_image.png")

# ---------- KDP / KINDLE COVER 1600x2560 ----------
W, H = 1600, 2560
img = vgrad(W, H, NAVY, NAVY2); d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 26, ], fill=ACCENT)
d.rectangle([0, H - 26, W, H], fill=ACCENT)
# top badge
bf = ImageFont.truetype(FB, 46)
badge = "WORKS WITH CHATGPT • CLAUDE • GEMINI"
bw = d.textlength(badge, font=bf)
d.rounded_rectangle([(W - bw) / 2 - 34, 200, (W + bw) / 2 + 34, 286], radius=43, fill=GOLD)
d.text((W / 2, 243), badge, font=bf, fill=NAVY, anchor="mm")
# big number
d.text((W / 2, 560), "100+", font=ImageFont.truetype(FB, 320), fill=GOLD, anchor="mm")
# title
tf = ImageFont.truetype(FB, 130)
for i, line in enumerate(["AI PROMPTS", "TO LAND YOUR", "DREAM JOB"]):
    d.text((W / 2, 860 + i * 150), line, font=tf, fill=WHITE, anchor="mm")
# subtitle
d.text((W / 2, 1380), "Resume • Cover Letters • LinkedIn", font=ImageFont.truetype(FR, 62),
       fill=LIGHT, anchor="mm")
d.text((W / 2, 1456), "Interviews • Salary Negotiation", font=ImageFont.truetype(FR, 62),
       fill=LIGHT, anchor="mm")
# divider + value line
d.line([(W * 0.2, 1600), (W * 0.8, 1600)], fill=ACCENT, width=6)
d.text((W / 2, 1720), "Copy. Paste. Get Hired.", font=ImageFont.truetype(FB, 78),
       fill=WHITE, anchor="mm")
# author placeholder
d.text((W / 2, H - 230), "ABDULLAH RATHORE", font=ImageFont.truetype(FB, 64),
       fill=GOLD, anchor="mm")
d.text((W / 2, H - 150), "(edit this to your author name)", font=ImageFont.truetype(FR, 40),
       fill=(150, 165, 190), anchor="mm")
img.save(os.path.join(OUT, "KDP_kindle_cover.png"), quality=95)
print("Saved KDP_kindle_cover.png")
print("done")
