# -*- coding: utf-8 -*-
"""Fiverr gig 'best work' sample PDF — showcases quality, NO external links (Fiverr-safe)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Flowable
from reportlab.lib.enums import TA_CENTER

from _paths import OUT
NAVY = colors.HexColor("#1F2A44"); ACCENT = colors.HexColor("#2E5C8A")
GOLD = colors.HexColor("#E0A93B"); LIGHT = colors.HexColor("#EAF1F8"); GREY = colors.HexColor("#555555")

st = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=st["Heading1"], textColor=NAVY, fontSize=22, spaceAfter=4, alignment=TA_CENTER)
SUB = ParagraphStyle("SUB", parent=st["Normal"], fontSize=12, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=12)
PNUM = ParagraphStyle("PNUM", parent=st["Normal"], textColor=ACCENT, fontSize=11, fontName="Helvetica-Bold", spaceBefore=12, spaceAfter=6, leading=14)
PTEXT = ParagraphStyle("PTEXT", parent=st["Normal"], fontSize=9.5, leading=13, textColor=colors.HexColor("#222"),
                       spaceBefore=4, spaceAfter=4, backColor=LIGHT, borderPadding=(6, 6, 6, 6))
BODY = ParagraphStyle("BODY", parent=st["Normal"], fontSize=10.5, leading=15, spaceAfter=6, textColor=colors.HexColor("#222"))
NOTE = ParagraphStyle("NOTE", parent=st["Normal"], fontSize=9, leading=12, textColor=GREY, spaceAfter=4)


class Bar(Flowable):
    def __init__(self, text, color=ACCENT, w=170 * mm):
        super().__init__(); self.text=text; self.width=w; self.height=9*mm; self.color=color
    def draw(self):
        self.canv.setFillColor(self.color); self.canv.roundRect(0,0,self.width,self.height,2,fill=1,stroke=0)
        self.canv.setFillColor(colors.white); self.canv.setFont("Helvetica-Bold",12)
        self.canv.drawString(5*mm,2.6*mm,self.text)


story = []
story.append(Spacer(1, 6))
story.append(Paragraph("AI JOB-SEARCH TOOLKIT", H1))
story.append(Paragraph("Sample of My Work — 8 of the 100+ AI Prompts Inside", SUB))
story.append(Paragraph("This is a free preview of the toolkit you receive with this gig. Copy any prompt below "
    "into ChatGPT, Claude, or Gemini, replace the [brackets] with your details, and watch it work. "
    "The full version includes 100+ prompts plus editable resume &amp; cover letter templates, a job tracker, "
    "and a LinkedIn checklist.", BODY))
story.append(Spacer(1, 4))

samples = [
    ("Match my resume to a job", "Act as a recruiter. Compare my resume to this job description, score the match out of 100, and give me 5 specific edits to raise the score. Resume: [PASTE]. Job: [PASTE]."),
    ("Write my professional summary", "Write a 3-sentence professional summary for a [JOB TITLE] resume. My background: [PASTE]. Make it confident, keyword-rich, and tailored to: [PASTE JOB DESCRIPTION]."),
    ("Beat the ATS — find missing keywords", "List the top 15 keywords an ATS would scan for in this job description, then tell me which are missing from my resume: [PASTE JOB] --- [PASTE RESUME]."),
    ("Turn duties into achievements", "Rewrite these job duties as achievement bullets using 'Action verb + what I did + measurable result', adding realistic placeholder metrics I can edit: [PASTE DUTIES]."),
    ("Tailored cover letter in 60 seconds", "Write a 250-word cover letter for the [JOB TITLE] role at [COMPANY]. Use my background: [PASTE]. Confident, specific, no clichés."),
    ("LinkedIn headline that recruiters search", "Write 5 LinkedIn headline options for a [JOB TITLE] targeting [INDUSTRY] roles, with keywords recruiters search. Max 220 characters each."),
    ("Answer 'Tell me about yourself'", "Help me craft a 90-second 'Tell me about yourself' answer for a [JOB TITLE] using Present-Past-Future structure. Background: [PASTE]."),
    ("Salary counter-offer script", "I was offered [AMOUNT] for a [ROLE]; I want [TARGET]. Write a polite, confident counter-offer email backed by my value. Highlights: [PASTE]."),
]
for i, (name, text) in enumerate(samples, 1):
    story.append(Paragraph(f"PROMPT {i} — {name}", PNUM))
    story.append(Paragraph(text, PTEXT))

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

story.append(Spacer(1, 12))
story.append(Paragraph("Order this gig to receive the complete toolkit. Upgrade to Standard or Premium and I'll "
    "personalize your resume, write a tailored cover letter, and optimize your LinkedIn headline for you.", BODY))
story.append(Spacer(1, 6))
story.append(Paragraph("Thank you for considering my gig — let's get you hired. 🚀", ParagraphStyle("c", parent=BODY, alignment=TA_CENTER, textColor=ACCENT)))

SimpleDocTemplate(os.path.join(OUT, "FIVERR_sample_best_work.pdf"), pagesize=A4, topMargin=16*mm,
                  bottomMargin=16*mm, leftMargin=18*mm, rightMargin=18*mm,
                  title="AI Job-Search Toolkit — Sample").build(story)
print("Saved FIVERR_sample_best_work.pdf")
