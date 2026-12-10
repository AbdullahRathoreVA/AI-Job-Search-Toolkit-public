# -*- coding: utf-8 -*-
"""Shared settings for the build scripts: where files are written and which fonts are used.

Run a script from any folder, e.g. `python _build/build_cover.py`. Files go to the
repository root, or to the folder named in the TOOLKIT_OUT environment variable.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("TOOLKIT_OUT") or ROOT
os.makedirs(OUT, exist_ok=True)

# Arial where it exists (Windows, macOS); Liberation Sans has the same metrics on Linux.
_FONTS = {
    "FB": ("arialbd.ttf", "Arial Bold.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"),
    "FR": ("arial.ttf", "Arial.ttf", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"),
}


def _font_dirs():
    dirs = [os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
            "/Library/Fonts", "/System/Library/Fonts/Supplemental"]
    for top in ("/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.local/share/fonts")):
        dirs += [folder for folder, _, _ in os.walk(top)]
    return dirs


def __getattr__(name):
    """FB and FR are looked up on first use, so scripts that draw no text need no font."""
    if name not in _FONTS:
        raise AttributeError(name)
    dirs = _font_dirs()
    for file in _FONTS[name]:
        for folder in dirs:
            path = os.path.join(folder, file)
            if os.path.isfile(path):
                globals()[name] = path
                return path
    raise FileNotFoundError("No Arial, Liberation Sans or DejaVu Sans font found for " + name)
