#!/usr/bin/env python3
"""Publish Episode 02 panel art as optimised WebP files for the site.

Source: art/raw/episode-02/final/p01.jpg ... p12.jpg (full-colour art, text-free).
Output: assets/panels/episode-02/p01.webp ... p12.webp
"""
from PIL import Image
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "art", "raw", "episode-02", "final")
OUT = os.path.join(ROOT, "assets", "panels", "episode-02")


def main():
    os.makedirs(OUT, exist_ok=True)
    for n in range(1, 13):
        name = f"p{n:02d}"
        im = Image.open(os.path.join(SRC, name + ".jpg")).convert("RGB")
        out = os.path.join(OUT, name + ".webp")
        im.save(out, "WEBP", quality=84, method=6)
        print(name, im.size, f"{os.path.getsize(out)/1024:.0f} KB")


if __name__ == "__main__":
    main()
