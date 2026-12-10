# -*- coding: utf-8 -*-
"""Renders PDF pages to PNG previews + builds a 'What's Inside' contents image."""
import os
import fitz  # PyMuPDF
from PIL import Image, ImageDraw, ImageFont

from _paths import OUT, FB, FR
NAVY = (31, 42, 68)
NAVY2 = (24, 33, 56)
ACCENT = (46, 92, 138)
GOLD = (224, 169, 59)
WHITE = (255, 255, 255)
LIGHT = (234, 241, 248)
CARD = (245, 248, 252)

# ---- 1) Render real PDF pages as proof-of-value previews ----
jobs = [
    ("03_100_AI_Prompts_to_Land_a_Job.pdf", 2, "PREVIEW_prompts_inside.png"),
    ("00_START_HERE.pdf", 1, "PREVIEW_whats_inside_page.png"),
    ("05_LinkedIn_Optimization_Checklist.pdf", 0, "PREVIEW_linkedin_checklist.png"),
    ("LEAD_MAGNET_10_Free_Prompts.pdf", 1, "PREVIEW_lead_magnet.png"),
]
for pdf, page_idx, out in jobs:
    path = os.path.join(OUT, pdf)
    if not os.path.exists(path):
        print("skip (missing):", pdf); continue
    doc = fitz.open(path)
    pg = doc[min(page_idx, len(doc) - 1)]
    pix = pg.get_pixmap(matrix=fitz.Matrix(2.2, 2.2))  # ~2x for crisp image
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    # paste page on a soft navy backdrop with margin (looks like a "shot")
    pad = int(pix.width * 0.07)
    bg = Image.new("RGB", (pix.width + pad * 2, pix.height + pad * 2), LIGHT)
    bg.paste(img, (pad, pad))
    bg.save(os.path.join(OUT, out), quality=92)
    print("Saved", out)
    doc.close()


# ---- 2) 'What's Inside' contents grid (great main/2nd listing image) ----
def vgrad(w, h, top, bottom):
    base = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(base)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return base


W = H = 2000
img = vgrad(W, H, NAVY, NAVY2)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 16], fill=ACCENT)

tf = ImageFont.truetype(FB, 92)
sf = ImageFont.truetype(FR, 46)
d.text((W / 2, 130), "WHAT'S INSIDE", font=tf, fill=WHITE, anchor="mm")
d.text((W / 2, 220), "6 files. Instant download. Everything to land the job.", font=sf, fill=LIGHT, anchor="mm")

items = [
    ("01", "ATS Resume Template", "Editable in Word / Google Docs"),
    ("02", "Cover Letter Template", "Tailor to any job in 60 seconds"),
    ("03", "100+ AI Prompts", "Resume - LinkedIn - Interview - Salary"),
    ("04", "Job Application Tracker", "Auto dashboard + response rate"),
    ("05", "LinkedIn Checklist", "Become a recruiter magnet"),
    ("00", "Quick-Start Guide", "Includes a 7-day action plan"),
]
# 2 columns x 3 rows of cards
cols, rows = 2, 3
margin_x, top = 120, 320
gap = 50
cw = (W - margin_x * 2 - gap) // cols
ch = 420
nf = ImageFont.truetype(FB, 70)
itf = ImageFont.truetype(FB, 54)
idf = ImageFont.truetype(FR, 38)
for i, (num, title, desc) in enumerate(items):
    r, c = divmod(i, cols)
    x0 = margin_x + c * (cw + gap)
    y0 = top + r * (ch + gap)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=28, fill=CARD)
    # number badge
    d.rounded_rectangle([x0 + 40, y0 + 40, x0 + 160, y0 + 150], radius=20, fill=GOLD)
    d.text((x0 + 100, y0 + 95), num, font=nf, fill=NAVY, anchor="mm")
    # title (wrap if needed)
    d.text((x0 + 40, y0 + 210), title, font=itf, fill=NAVY, anchor="lm")
    d.text((x0 + 40, y0 + 290), desc, font=idf, fill=(80, 80, 80), anchor="lm")
    # checkmark
    cx, cy, cs = x0 + cw - 110, y0 + 95, 40
    d.line([(cx, cy), (cx + cs * 0.4, cy + cs * 0.5)], fill=ACCENT, width=12)
    d.line([(cx + cs * 0.4, cy + cs * 0.5), (cx + cs * 1.1, cy - cs * 0.6)], fill=ACCENT, width=12)

# footer
d.rectangle([0, H - 110, W, H], fill=ACCENT)
ff = ImageFont.truetype(FB, 48)
d.text((W / 2, H - 55), "Works with ChatGPT - Claude - Gemini", font=ff, fill=WHITE, anchor="mm")
img.save(os.path.join(OUT, "PREVIEW_whats_inside.png"), quality=95)
print("Saved PREVIEW_whats_inside.png")
print("done")
