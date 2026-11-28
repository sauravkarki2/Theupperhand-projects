#!/usr/bin/env python3
"""Render design/illustrations-src/*.svg to the WebP files the site ships (800 and 1600 wide)."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / "design" / "illustrations-src"
OUT = ROOT / "public" / "illustrations"
OUT.mkdir(parents=True, exist_ok=True)
for svg in sorted(SRC.glob("*.svg")):
    for w in (800, 1600):
        with tempfile.TemporaryDirectory() as d:
            png = Path(d) / "x.png"
            subprocess.run(["rsvg-convert", "-w", str(w), "-o", str(png), str(svg)], check=True)
            dest = OUT / f"{svg.stem}-{w}.webp"
            Image.open(png).convert("RGB").save(dest, "WEBP", quality=88, method=6)
            print(dest.name, dest.stat().st_size, "bytes")
