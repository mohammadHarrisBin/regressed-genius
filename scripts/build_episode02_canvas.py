#!/usr/bin/env python3
"""Build Episode 02 WEBTOON Canvas slices from the 800px-wide export captures.

Same Canvas limits as Episode 01 (sources in exports/upload-pack.md):
  max 800 px wide x 1280 px tall per image, JPG/JPEG/PNG, <=2 MB each,
  <=20 MB and <=100 images per episode.

Every slice contains only whole panels, so no speech bubble or caption is split.
"""
from PIL import Image
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "art", "canvas-parts", "episode-02")
OUT = os.path.join(ROOT, "exports", "webtoon-canvas", "episode-02")

W = 800
GAP = 18
TRAIL = 18
BG = (5, 9, 18)

SLICES = [
    ["p01", "p02"],
    ["p03"],
    ["p04"],
    ["p05"],
    ["p06"],
    ["p07"],
    ["p08"],
    ["p09"],
    ["p10"],
    ["p11"],
    ["p12"],
]


def load_part(name):
    im = Image.open(os.path.join(PARTS, name + ".png")).convert("RGB")
    if im.width != W:
        h = round(im.height * W / im.width)
        im = im.resize((W, h), Image.LANCZOS)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.lower().endswith((".jpg", ".jpeg", ".png")):
            os.remove(os.path.join(OUT, f))

    report = []
    for idx, group in enumerate(SLICES, start=1):
        parts = [load_part(name) for name in group]
        height = sum(p.height for p in parts) + GAP * (len(parts) - 1) + TRAIL
        if height > 1280:
            raise SystemExit(f"Slice {idx:03d} is {height}px tall; Canvas max is 1280px")
        canvas = Image.new("RGB", (W, height), BG)
        y = 0
        for p in parts:
            canvas.paste(p, (0, y))
            y += p.height + GAP
        name = f"{idx:03d}.jpg"
        out = os.path.join(OUT, name)
        canvas.save(out, "JPEG", quality=90, optimize=True, progressive=True, subsampling=0)
        size = os.path.getsize(out)
        if size > 2 * 1024 * 1024:
            raise SystemExit(f"{name} is {size} bytes; Canvas max is 2 MB per image")
        report.append((name, canvas.size, size, "+".join(group)))
        print(f"{name}: {canvas.width}x{canvas.height}, {size/1024:.0f} KB  [{'+'.join(group)}]")

    total = sum(r[2] for r in report)
    print(f"TOTAL: {len(report)} images, {total/1024/1024:.2f} MB (limits: 100 images, 20 MB)")


if __name__ == "__main__":
    main()
