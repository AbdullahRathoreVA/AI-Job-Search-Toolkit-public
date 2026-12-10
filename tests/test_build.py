# -*- coding: utf-8 -*-
"""Smoke test: each public build script runs and writes valid files at the sizes the marketplaces ask for.

Run from the repository root: python -m unittest discover -s tests
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

BUILD = Path(__file__).resolve().parent.parent / "_build"
# script -> {file it writes: pixel size, or None for a PDF}
EXPECTED = {
    "build_cover.py": {"COVER_main_square.png": (2000, 2000), "COVER_horizontal.png": (2000, 1334)},
    "build_extra_images.py": {"LISTING_whats_inside.png": (2000, 2000), "LISTING_value_stack.png": (2000, 2000)},
    "build_fiverr_image.py": {"FIVERR_gig_image.png": (1280, 769), "KDP_kindle_cover.png": (1600, 2560)},
    "build_previews.py": {"PREVIEW_whats_inside.png": (2000, 2000)},
    "build_leadmagnet.py": {"LEAD_MAGNET_10_Free_Prompts.pdf": None},
    "build_fiverr_sample.py": {"FIVERR_sample_best_work.pdf": None},
    "build_fiverr_portfolio.py": {"FIVERR_sample_best_work.pdf": None},
}


class BuildScripts(unittest.TestCase):
    def test_each_script_writes_its_files(self):
        for script, files in EXPECTED.items():
            with self.subTest(script=script), tempfile.TemporaryDirectory() as out:
                env = dict(os.environ, TOOLKIT_OUT=out, PYTHONIOENCODING="utf-8")
                run = subprocess.run([sys.executable, str(BUILD / script)], env=env,
                                     capture_output=True, text=True, encoding="utf-8", timeout=600)
                self.assertEqual(run.returncode, 0, run.stderr)
                for name, size in files.items():
                    path = Path(out) / name
                    if size is None:
                        self.assertEqual(path.read_bytes()[:5], b"%PDF-", name)
                    else:
                        with Image.open(path) as image:
                            self.assertEqual((image.format, image.size), ("PNG", size), name)


if __name__ == "__main__":
    unittest.main()
