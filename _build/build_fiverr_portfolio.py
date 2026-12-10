# -*- coding: utf-8 -*-
"""Combined Fiverr 'best work' PDF: prompt samples + Career Mind app screenshots.
Crops the logged-in screenshots to remove the demo email (Fiverr-safe)."""
import os
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Flowable, Image as RLImage, KeepTogether)
from reportlab.lib.enums import TA_CENTER

from _paths import OUT
TMP = os.path.join(OUT, "_build", "tmp_img")
os.makedirs(TMP, exist_ok=True)

NAVY = colors.HexColor("#1F2A44"); ACCENT = colors.HexColor("#2E5C8A")
GOLD = colors.HexColor("#E0A93B"); LIGHT = colors.HexColor("#EAF1F8"); GREY = colors.HexColor("#555555")

st = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=st["Heading1"], textColor=NAVY, fontSize=22, spaceAfter=4, alignment=TA_CENTER)
SUB = ParagraphStyle("SUB", parent=st["Normal"], fontSize=12, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=12)
PNUM = ParagraphStyle("PNUM", parent=st["Normal"], textColor=ACCENT, fontSize=11, fontName="Helvetica-Bold", spaceBefore=12, spaceAfter=6, leading=14)
PTEXT = ParagraphStyle("PTEXT", parent=st["Normal"], fontSize=9.5, leading=13, textColor=colors.HexColor("#222"),
                       spaceBefore=4, spaceAfter=4, backColor=LIGHT, borderPadding=(6, 6, 6, 6))
BODY = ParagraphStyle("BODY", parent=st["Normal"], fontSize=10.5, leading=15, spaceAfter=6, textColor=colors.HexColor("#222"))
CAP = ParagraphStyle("CAP", parent=st["Normal"], fontSize=10, textColor=NAVY, fontName="Helvetica-Bold", spaceBefore=8, spaceAfter=3)
NOTE = ParagraphStyle("NOTE", parent=st["Normal"], fontSize=9, leading=12, textColor=GREY, spaceAfter=4)


class Bar(Flowable):
    def __init__(self, text, color=ACCENT, w=170 * mm):
        super().__init__(); self.text=text; self.width=w; self.height=9*mm; self.color=color
    def draw(self):
        self.canv.setFillColor(self.color); self.canv.roundRect(0,0,self.width,self.height,2,fill=1,stroke=0)
        self.canv.setFillColor(colors.white); self.canv.setFont("Helvetica-Bold",12)
        self.canv.drawString(5*mm,2.6*mm,self.text)


def crop_left(src_name, frac=0.19):
    """Crop the left sidebar (removes demo email) and add a thin border."""
    src = os.path.join(OUT, src_name)
    im = PILImage.open(src).convert("RGB")
    w, h = im.size
    im2 = im.crop((int(w * frac), 0, w, h))
    dst = os.path.join(TMP, "c_" + src_name)
    im2.save(dst)
    return dst


def framed(path, width_mm=160):
    im = PILImage.open(path); w, h = im.size
    width = width_mm * mm
    return RLImage(path, width=width, height=width * h / w)


def block(caption, path, width_mm=160):
    return KeepTogether([Paragraph(caption, CAP), framed(path, width_mm), Spacer(1, 6)])


story = []
story.append(Spacer(1, 6))
story.append(Paragraph("AI JOB-SEARCH TOOLKIT", H1))
story.append(Paragraph("Sample of My Work + Portfolio", SUB))
story.append(Paragraph("Below: a free preview of 8 of the 100+ AI prompts you receive with this gig, the full "
    "toolkit contents, and a look at Career Mind — an AI career platform I built. Copy any prompt into "
    "ChatGPT, Claude, or Gemini, replace the [brackets], and watch it work.", BODY))
story.append(Spacer(1, 4))

samples = [
    ("Match my resume to a job", "Act as a recruiter. Compare my resume to this job description, score the match out of 100, and give me 5 specific edits to raise the score. Resume: [PASTE]. Job: [PASTE]."),
    ("Write my professional summary", "Write a 3-sentence professional summary for a [JOB TITLE] resume. My background: [PASTE]. Make it confident, keyword-rich, and tailored to: [PASTE JOB DESCRIPTION]."),
    ("Beat the ATS — find missing keywords", "List the top 15 keywords an ATS would scan for in this job description, then tell me which are missing from my resume: [PASTE JOB] --- [PASTE RESUME]."),
    ("Turn duties into achievements", "Rewrite these job duties as achievement bullets using 'Action verb + what I did + measurable result', adding realistic placeholder metrics I can edit: [PASTE DUTIES]."),
    ("Tailored cover letter in 60 seconds", "Write a 250-word cover letter for the [JOB TITLE] role at [COMPANY]. Use my background: [PASTE]. Confident, specific, no cliches."),
    ("LinkedIn headline recruiters search", "Write 5 LinkedIn headline options for a [JOB TITLE] targeting [INDUSTRY] roles, with keywords recruiters search. Max 220 characters each."),
    ("Answer 'Tell me about yourself'", "Help me craft a 90-second 'Tell me about yourself' answer for a [JOB TITLE] using Present-Past-Future structure. Background: [PASTE]."),
    ("Salary counter-offer script", "I was offered [AMOUNT] for a [ROLE]; I want [TARGET]. Write a polite, confident counter-offer email backed by my value. Highlights: [PASTE]."),
]
for i, (name, text) in enumerate(samples, 1):
    story.append(Paragraph(f"PROMPT {i} — {name}", PNUM))
    story.append(Paragraph(text, PTEXT))

# ---- contents ----
story.append(PageBreak())
story.append(Bar("WHAT YOU GET WHEN YOU ORDER THIS GIG", GOLD))
story.append(Spacer(1, 6))
items = [
    ("ATS Resume Template", "Editable in Word / Google Docs — built to pass the bots."),
    ("Cover Letter Template", "Matching design; tailor to any job in minutes."),
    ("100+ AI Prompts Guide", "The full set: resume, LinkedIn, networking, interviews, salary."),
    ("Job Application Tracker", "Excel sheet with an auto dashboard + response rate."),
    ("LinkedIn Optimization Checklist", "Turn your profile into a recruiter magnet."),
    ("Quick-Start Guide", "A simple 7-day action plan to follow."),
]
for t, d in items:
    story.append(Paragraph(f"<b>✓ {t}</b>", ParagraphStyle("it", parent=BODY, textColor=NAVY, spaceAfter=1)))
    story.append(Paragraph(d, NOTE))

# ---- portfolio ----
story.append(PageBreak())
story.append(Bar("PORTFOLIO — I BUILD AI CAREER TOOLS", ACCENT))
story.append(Spacer(1, 6))
story.append(Paragraph("Beyond this toolkit, I designed and built <b>Career Mind</b> — an AI-powered career, "
    "degree &amp; scholarship guidance platform. It means I understand exactly what makes a resume and profile "
    "stand out to recruiters and AI screening systems.", BODY))
story.append(Spacer(1, 4))

# crop the logged-in screens (remove demo email in sidebar); landing & repo used as-is
shots = []
if os.path.exists(os.path.join(OUT, "CAREERMIND_landing.png")):
    shots.append(("Career Mind — AI career &amp; academic guidance platform (home)",
                  os.path.join(OUT, "CAREERMIND_landing.png")))
if os.path.exists(os.path.join(OUT, "CAREERMIND_dashboard.png")):
    shots.append(("Personalized dashboard: AI career-match scoring &amp; academic tracking",
                  crop_left("CAREERMIND_dashboard.png")))
if os.path.exists(os.path.join(OUT, "CAREERMIND_mentor.png")):
    shots.append(("Built-in AI mentor giving tailored, real-world career advice",
                  crop_left("CAREERMIND_mentor.png")))
if os.path.exists(os.path.join(OUT, "CAREERMIND_careers.png")):
    shots.append(("Explainable career &amp; degree matches — scored against the user's data",
                  crop_left("CAREERMIND_careers.png")))
if os.path.exists(os.path.join(OUT, "CAREERMIND_repo.png")):
    shots.append(("Documented &amp; version-controlled on GitHub",
                  os.path.join(OUT, "CAREERMIND_repo.png")))

for cap, path in shots:
    story.append(block(cap, path))

story.append(Spacer(1, 8))
story.append(Paragraph("Order this gig to receive the complete toolkit. Upgrade to Standard or Premium and I'll "
    "personalize your resume, write a tailored cover letter, and optimize your LinkedIn headline for you.", BODY))
story.append(Paragraph("Thank you for considering my gig — let's get you hired.",
             ParagraphStyle("c", parent=BODY, alignment=TA_CENTER, textColor=ACCENT)))

SimpleDocTemplate(os.path.join(OUT, "FIVERR_sample_best_work.pdf"), pagesize=A4, topMargin=15*mm,
                  bottomMargin=14*mm, leftMargin=18*mm, rightMargin=18*mm,
                  title="AI Job-Search Toolkit - Sample & Portfolio").build(story)
print("Saved FIVERR_sample_best_work.pdf (with screenshots)")
