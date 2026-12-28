#!/usr/bin/env python3
"""Build WEBTOON Canvas episode slices from the 800px-wide export-mode captures.

Canvas limits used (see exports/upload-pack.md for sources):
  max 800 px wide x 1280 px tall per image, JPG/JPEG/PNG, <=2 MB each,
  <=20 MB and <=100 images per episode.

Slices only cut between panels (or between a panel and the reboot strip), so no
speech bubble or caption is ever split across two images.
"""
from PIL import Image
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "art", "canvas-parts")
OUT = os.path.join(ROOT, "exports", "webtoon-canvas")

W = 800
GAP = 18          # dark gutter between panels / between stacked images
TRAIL = 18        # trailing gutter included in each slice
BG = (5, 9, 18)   # same page background as the site

# Each slice lists the captured pieces inside it in reading order.
# Every piece is a complete panel (or the reboot strip), so cuts are always
# outside the lettering.
SLICES = [
    ["p01", "p02"],
    ["p03", "reboot"],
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
    # Clear stale slices so the folder only holds the current episode upload set.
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

    # Small contact sheet for a quick visual check (kept outside the repo).
    thumbs = []
    for name, *_ in report:
        im = Image.open(os.path.join(OUT, name)).convert("RGB")
        tw = 150
        th = round(im.height * tw / im.width)
        thumbs.append(im.resize((tw, th), Image.LANCZOS))
    sheet = Image.new("RGB", (170 * len(thumbs) + 10, 260), (20, 24, 32))
    x = 10
    for t in thumbs:
        sheet.paste(t.crop((0, 0, 150, min(240, t.height))), (x, 10))
        x += 170
    sheet.save("/tmp/canvas-contact-sheet.jpg", "JPEG", quality=88)


if __name__ == "__main__":
    main()
