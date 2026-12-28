#!/usr/bin/env python3
"""Build the WEBTOON Canvas cover art, series icon, episode thumbnail and 1280x640 banner.

Official size limits (checked 28 Dec 2026, sources in exports/upload-pack.md):
  Square series thumbnail  1080x1080, under 500 KB, JPG/JPEG/PNG
  Vertical series thumbnail 1080x1920, under 700 KB, JPG/JPEG/PNG
  Episode thumbnail        202x142 recommended, under 500 KB, JPG/JPEG/PNG
"""
from PIL import Image, ImageFilter
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "art", "raw")
OUT = os.path.join(ROOT, "exports", "webtoon-art")


def save_under(im, path, limit_bytes, start_quality=90, floor_quality=70, subsampling=0):
    """Save JPEG at the highest quality that keeps the file under limit_bytes."""
    q = start_quality
    while q >= floor_quality:
        im.save(path, "JPEG", quality=q, optimize=True, progressive=True, subsampling=subsampling)
        size = os.path.getsize(path)
        if size < limit_bytes:
            return q, size
        q -= 2
    raise SystemExit(f"Could not get {path} under {limit_bytes} bytes (last {size})")


def main():
    os.makedirs(OUT, exist_ok=True)

    # 1) Square series thumbnail: 1080x1080, under 500 KB.
    square = Image.open(os.path.join(RAW, "canvas-square.jpg")).convert("RGB").resize((1080, 1080), Image.LANCZOS)
    p = os.path.join(OUT, "canvas-cover-square-1080x1080.jpg")
    q, size = save_under(square, p, 490_000, start_quality=88)
    print("square cover:", square.size, f"q{q}", f"{size/1024:.0f} KB")

    # 2) Vertical series thumbnail: 1080x1920, under 700 KB.
    vertical = Image.open(os.path.join(RAW, "canvas-vertical.jpg")).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    vertical = vertical.filter(ImageFilter.UnsharpMask(radius=1.1, percent=55, threshold=2))
    p = os.path.join(OUT, "canvas-cover-vertical-1080x1920.jpg")
    q, size = save_under(vertical, p, 690_000, start_quality=88)
    print("vertical cover:", vertical.size, f"q{q}", f"{size/1024:.0f} KB")

    # 3) Square series icon: 1080x1080, under 500 KB; works as a small avatar too.
    icon = Image.open(os.path.join(RAW, "canvas-icon.jpg")).convert("RGB").resize((1080, 1080), Image.LANCZOS)
    p = os.path.join(OUT, "series-icon-1080x1080.jpg")
    q, size = save_under(icon, p, 490_000, start_quality=88)
    print("series icon:", icon.size, f"q{q}", f"{size/1024:.0f} KB")

    # 4) Episode thumbnail: 202x142, cropped from panel 01 (an image from the episode).
    p01 = Image.open(os.path.join(ROOT, "assets", "panels", "p01.webp")).convert("RGB")
    target_ratio = 202 / 142
    crop_w = round(p01.height * target_ratio)
    left = (p01.width - crop_w) // 2
    thumb = p01.crop((left, 0, left + crop_w, p01.height)).resize((202, 142), Image.LANCZOS)
    p = os.path.join(OUT, "canvas-episode-thumbnail-202x142.jpg")
    q, size = save_under(thumb, p, 480_000, start_quality=92)
    print("episode thumbnail:", thumb.size, f"q{q}", f"{size/1024:.0f} KB")

    # 5) 1280x640 README / Open Graph banner: same locked banner used by the live site.
    src = os.path.join(ROOT, "assets", "banner.jpg")
    dst = os.path.join(OUT, "banner-1280x640.jpg")
    shutil.copyfile(src, dst)
    b = Image.open(dst)
    assert b.size == (1280, 640), b.size
    print("banner:", b.size, f"{os.path.getsize(dst)/1024:.0f} KB")


if __name__ == "__main__":
    main()
