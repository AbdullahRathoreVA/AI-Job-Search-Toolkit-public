# -*- coding: utf-8 -*-
"""Free lead-magnet PDF: 10 prompts that funnel buyers to the full toolkit."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak, Flowable)
from reportlab.lib.enums import TA_CENTER

from _paths import OUT
NAVY = colors.HexColor("#1F2A44")
ACCENT = colors.HexColor("#2E5C8A")
GOLD = colors.HexColor("#E0A93B")
LIGHT = colors.HexColor("#EAF1F8")
GREY = colors.HexColor("#555555")

st = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=st["Heading1"], textColor=NAVY, fontSize=20, spaceAfter=4)
PNUM = ParagraphStyle("PNUM", parent=st["Normal"], textColor=ACCENT, fontSize=11,
                      fontName="Helvetica-Bold", spaceBefore=12, spaceAfter=6, leading=14)
PTEXT = ParagraphStyle("PTEXT", parent=st["Normal"], fontSize=10, leading=13.5,
                       textColor=colors.HexColor("#222222"), spaceBefore=4, spaceAfter=4,
                       backColor=LIGHT, borderPadding=(6, 6, 6, 6))
BODY = ParagraphStyle("BODY", parent=st["Normal"], fontSize=10.5, leading=15, spaceAfter=6,
                      textColor=colors.HexColor("#222222"))
NOTE = ParagraphStyle("NOTE", parent=st["Normal"], fontSize=9, leading=12, textColor=GREY, spaceAfter=4)


class Bar(Flowable):
    def __init__(self, text, color=ACCENT, w=174 * mm):
        super().__init__(); self.text = text; self.width = w; self.height = 9 * mm; self.color = color
    def draw(self):
        self.canv.setFillColor(self.color)
        self.canv.roundRect(0, 0, self.width, self.height, 2, fill=1, stroke=0)
        self.canv.setFillColor(colors.white); self.canv.setFont("Helvetica-Bold", 12)
        self.canv.drawString(5 * mm, 2.6 * mm, self.text)


story = []
# cover
story.append(Spacer(1, 45 * mm))
story.append(Paragraph("10 FREE AI PROMPTS", ParagraphStyle("c", parent=H1, fontSize=30, alignment=TA_CENTER)))
story.append(Paragraph("to Fix Your Resume &amp; Land More Interviews",
             ParagraphStyle("c2", parent=H1, fontSize=16, alignment=TA_CENTER, textColor=ACCENT, spaceAfter=24)))
story.append(Paragraph("Copy. Paste into ChatGPT, Claude or Gemini. Replace the [brackets]. Done.",
             ParagraphStyle("c3", parent=BODY, alignment=TA_CENTER, fontSize=12, textColor=GREY)))
story.append(Spacer(1, 50 * mm))
story.append(Paragraph("A free sample from the AI Job-Search Toolkit", ParagraphStyle("f", parent=NOTE, alignment=TA_CENTER, fontSize=10)))
story.append(PageBreak())

story.append(Paragraph("Your 10 Free Prompts", H1))
story.append(Paragraph("Open any free AI chat, paste a prompt, swap the [brackets] for your details, "
             "and refine with follow-ups like <i>'add metrics'</i> or <i>'match this job: [paste]'</i>.", BODY))

prompts = [
    ("Match my resume to a job", "Act as a recruiter. Compare my resume to this job description, score the match out of 100, and give me 5 specific edits to raise the score. Resume: [PASTE]. Job: [PASTE]."),
    ("Write my professional summary", "Write a 3-sentence professional summary for a [JOB TITLE] resume. My background: [PASTE]. Make it confident, keyword-rich, and tailored to: [PASTE JOB DESCRIPTION]."),
    ("Turn duties into achievements", "Rewrite these job duties as achievement bullets using 'Action verb + what I did + measurable result', adding realistic placeholder metrics I can edit: [PASTE DUTIES]."),
    ("Extract ATS keywords", "List the top 15 keywords an ATS would scan for in this job description, then tell me which are missing from my resume: [PASTE JOB] --- [PASTE RESUME]."),
    ("Fix weak bullet points", "Make these resume bullets stronger and results-focused. Remove fluff, start with power verbs, quantify where possible: [PASTE BULLETS]."),
    ("Write a tailored cover letter", "Write a 250-word cover letter for the [JOB TITLE] role at [COMPANY]. Use my background: [PASTE]. Reference this about them: [PASTE]. Confident, specific, no clichés."),
    ("Optimize my LinkedIn headline", "Write 5 LinkedIn headline options for a [JOB TITLE] targeting [INDUSTRY] roles, with keywords recruiters search. Max 220 characters each."),
    ("Answer 'Tell me about yourself'", "Help me craft a 90-second 'Tell me about yourself' answer for a [JOB TITLE] role using Present-Past-Future structure. Background: [PASTE]."),
    ("Generate likely interview questions", "List the 20 most likely interview questions for a [JOB TITLE] role based on this job description, with a one-line tip on what each is really testing: [PASTE]."),
    ("Counter a salary offer", "I was offered [AMOUNT] for a [ROLE]; I want [TARGET]. Write a polite, confident counter-offer email backed by my value. Highlights: [PASTE]."),
]
for i, (name, text) in enumerate(prompts, 1):
    story.append(Paragraph(f"PROMPT {i} — {name}", PNUM))
    story.append(Paragraph(text, PTEXT))

story.append(Spacer(1, 10))
story.append(Bar("WANT THE OTHER 90+ PROMPTS?", GOLD))
story.append(Spacer(1, 5))
story.append(Paragraph("This is 10 of <b>100+ prompts</b> in the full <b>AI Job-Search Toolkit</b>, which also includes an "
    "editable ATS resume template, a matching cover letter, a job application tracker with an auto dashboard, "
    "and a LinkedIn optimization checklist — everything to go from applying to <b>offer</b>.", BODY))
story.append(Paragraph("👉 Get the full toolkit here: <b>[PASTE YOUR STORE LINK]</b>", ParagraphStyle("cta", parent=BODY, textColor=NAVY, fontSize=12)))
story.append(Spacer(1, 6))
story.append(Paragraph("Found this useful? Share it with a friend who's job hunting. Good luck! 🚀", NOTE))

SimpleDocTemplate(os.path.join(OUT, "LEAD_MAGNET_10_Free_Prompts.pdf"), pagesize=A4,
                  topMargin=16 * mm, bottomMargin=16 * mm, leftMargin=18 * mm,
                  rightMargin=18 * mm, title="10 Free AI Prompts to Land Your Dream Job").build(story)
print("Saved lead magnet")
