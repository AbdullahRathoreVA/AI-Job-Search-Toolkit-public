# AI Job-Search Toolkit — Launch Showcase

A digital product and a complete go-to-market system I designed and built end to end:
an AI-powered toolkit that helps job seekers land more interviews, plus everything
needed to sell it.

> **Note:** The actual product files (the ATS resume template, the 100+ AI prompts,
> the job tracker, etc.) are sold commercially and are **not** included in this public
> showcase, and neither are the scripts that generate them. This repository shows the
> **launch system**: the landing page, the marketing, the brand assets, and the Python
> code that draws them.

## What's here
- **`_build/`** — Python scripts that draw every listing image in this repository and the sample PDFs
- **`sales-website/`** — a responsive landing page (problem → offer → value stack → FAQ → CTA)
- **Brand & listing visuals** — covers, "what's inside" graphics, value stack, gig image
- **`MARKETING/`** — 90+ ready-to-post pieces, a 30-day content calendar, an email sequence
- **Listing & launch copy** — `LISTING_KIT.md`, `FIVERR_GIG_KIT.md`, `LOCAL_SALES_KIT.md`,
  `LAUNCH_PLAYBOOK.md`

## The code
Every image here is drawn by these scripts, not in a design tool, so a change to the offer
means rerunning a script instead of redrawing a graphic. Pillow draws the images, reportlab
lays out the PDFs, and PyMuPDF renders PDF pages to PNG previews.

| Script | Writes |
|---|---|
| `build_cover.py` | `COVER_main_square.png` (2000×2000) and `COVER_horizontal.png` (2000×1334) |
| `build_extra_images.py` | `LISTING_whats_inside.png` and `LISTING_value_stack.png` |
| `build_fiverr_image.py` | `FIVERR_gig_image.png` (1280×769, Fiverr's gig size) and `KDP_kindle_cover.png` (1600×2560, Kindle's) |
| `build_previews.py` | `PREVIEW_whats_inside.png`; with the product PDFs beside it, it also renders their pages to the other `PREVIEW_*` images |
| `build_leadmagnet.py` | `LEAD_MAGNET_10_Free_Prompts.pdf`, the free 10-prompt sample |
| `build_fiverr_sample.py` | `FIVERR_sample_best_work.pdf`, the sample of work shown on the gig |
| `build_fiverr_portfolio.py` | the same PDF with a portfolio section, when the app screenshots are present |
| `_paths.py` | where files are written, and the font lookup |

### Run it
Python 3.9 or newer:

```
pip install -r requirements.txt
python _build/build_cover.py
python -m unittest discover -s tests
```

Files are written to the repository root, or to the folder named in `TOOLKIT_OUT`. The scripts
use Arial, and fall back to Liberation Sans or DejaVu Sans on Linux. The test runs each script
into a temporary folder and checks what it writes: PDFs, and PNGs at the pixel sizes above.

`scripts/sync_public.py` is how this repository is updated: it copies a committed revision of the
private repository from a fixed list of files, and refuses the paid files and anything that looks
like a key or password.

## Where it sells
Internationally on **Fiverr**, locally in Pakistan (Easypaisa/JazzCash), with an
Amazon **KDP** eBook edition.

---
*Designed & built by Abdullah Rathore, 2026.*
