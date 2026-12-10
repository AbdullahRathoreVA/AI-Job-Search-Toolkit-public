# -*- coding: utf-8 -*-
"""Extra listing images: 'What's Inside' + 'Value Stack'."""
import os
from PIL import Image, ImageDraw, ImageFont

from _paths import OUT, FB, FR
NAVY = (31, 42, 68); NAVY2 = (24, 33, 56); ACCENT = (46, 92, 138)
GOLD = (224, 169, 59); WHITE = (255, 255, 255); LIGHT = (210, 222, 238)
CARD = (40, 53, 84)


def vgrad(w, h, top, bottom):
    base = Image.new("RGB", (w, h), top); d = ImageDraw.Draw(base)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i]-top[i])*t) for i in range(3)))
    return base


def fnt(p, s, scale): return ImageFont.truetype(p, int(s*scale))


def check(d, x, y, s, color, scale):
    w = int(9*scale)
    d.line([(x, y), (x+s*0.4, y+s*0.5)], fill=color, width=w)
    d.line([(x+s*0.4, y+s*0.5), (x+s*1.1, y-s*0.6)], fill=color, width=w)


# ---------- WHAT'S INSIDE ----------
W = H = 2000; s = W/2000
img = vgrad(W, H, NAVY, NAVY2); d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, int(18*s)], fill=GOLD)
d.text((W/2, int(140*s)), "WHAT'S INSIDE", font=fnt(FB, 90, s), fill=WHITE, anchor="mm")
d.text((W/2, int(230*s)), "6 done-for-you files — instant download", font=fnt(FR, 46, s), fill=LIGHT, anchor="mm")

items = [
    ("ATS Resume Template", "Editable in Word / Google Docs"),
    ("Cover Letter Template", "Tailor to any job in 60 seconds"),
    ("100+ AI Prompts Guide", "Resume, LinkedIn, interview, salary"),
    ("Job Application Tracker", "Excel dashboard + response rate"),
    ("LinkedIn Checklist", "Become a recruiter magnet"),
    ("Quick-Start + 7-Day Plan", "Know exactly what to do first"),
]
cols, rows = 2, 3
gx, gy = int(120*s), int(360*s)
cw, ch = int((W-3*gx)/2), int(360*s)
tf = fnt(FB, 52, s); sf = fnt(FR, 38, s); nf = fnt(FB, 70, s)
for i, (t, sub) in enumerate(items):
    c, r = i % cols, i // cols
    x0 = gx + c*(cw+gx); y0 = gy + r*(ch+int(40*s))
    d.rounded_rectangle([x0, y0, x0+cw, y0+ch], radius=int(28*s), fill=CARD)
    d.ellipse([x0+int(40*s), y0+int(40*s), x0+int(135*s), y0+int(135*s)], fill=GOLD)
    d.text((x0+int(87*s), y0+int(84*s)), str(i+1), font=nf, fill=NAVY, anchor="mm")
    d.text((x0+int(170*s), y0+int(70*s)), t, font=tf, fill=WHITE, anchor="lm")
    d.text((x0+int(170*s), y0+int(135*s)), sub, font=sf, fill=LIGHT, anchor="lm")
    check(d, x0+int(50*s), y0+int(250*s), int(40*s), GOLD, s)
    d.text((x0+int(120*s), y0+int(250*s)), "Included", font=sf, fill=(150,170,200), anchor="lm")
d.rectangle([0, H-int(120*s), W, H], fill=ACCENT)
d.text((W/2, H-int(60*s)), "Works with ChatGPT  •  Claude  •  Gemini", font=fnt(FB, 50, s), fill=WHITE, anchor="mm")
img.save(os.path.join(OUT, "LISTING_whats_inside.png"), quality=95)
print("Saved whats_inside")

# ---------- VALUE STACK ----------
img = vgrad(W, H, NAVY, NAVY2); d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, int(18*s)], fill=GOLD)
d.text((W/2, int(150*s)), "EVERYTHING YOU GET", font=fnt(FB, 84, s), fill=WHITE, anchor="mm")
rows = [
    ("ATS Resume Template", "$19"),
    ("Cover Letter Template", "$9"),
    ("100+ AI Prompts Guide", "$24"),
    ("Job Application Tracker", "$12"),
    ("LinkedIn Checklist + Quick-Start", "$9"),
]
y = int(330*s); lf = fnt(FB, 56, s); pf = fnt(FB, 56, s)
for t, p in rows:
    d.rounded_rectangle([int(160*s), y, W-int(160*s), y+int(120*s)], radius=int(18*s), fill=CARD)
    check(d, int(210*s), y+int(60*s), int(40*s), GOLD, s)
    d.text((int(300*s), y+int(60*s)), t, font=lf, fill=WHITE, anchor="lm")
    d.text((W-int(210*s), y+int(60*s)), p, font=pf, fill=LIGHT, anchor="rm")
    y += int(150*s)
y += int(20*s)
d.line([(int(160*s), y), (W-int(160*s), y)], fill=ACCENT, width=int(4*s)); y += int(50*s)
d.text((int(300*s), y), "TOTAL VALUE", font=fnt(FB, 60, s), fill=WHITE, anchor="lm")
tv = "$73"
d.text((W-int(210*s), y), tv, font=fnt(FB, 60, s), fill=LIGHT, anchor="rm")
# strike total value
bb = d.textbbox((W-int(210*s), y), tv, font=fnt(FB, 60, s), anchor="rm")
d.line([(bb[0], (bb[1]+bb[3])//2), (bb[2], (bb[1]+bb[3])//2)], fill=(200,90,90), width=int(7*s))
y += int(120*s)
d.rounded_rectangle([int(450*s), y, W-int(450*s), y+int(260*s)], radius=int(28*s), fill=GOLD)
d.text((W/2, y+int(95*s)), "TODAY: $14", font=fnt(FB, 120, s), fill=NAVY, anchor="mm")
d.text((W/2, y+int(190*s)), "one-time  •  instant download  •  yours forever", font=fnt(FR, 42, s), fill=(60,70,90), anchor="mm")
img.save(os.path.join(OUT, "LISTING_value_stack.png"), quality=95)
print("Saved value_stack")
