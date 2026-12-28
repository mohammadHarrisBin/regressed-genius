#!/usr/bin/env python3
"""Build the 1280x640 README / Open Graph banner from the generated key art."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "art", "raw", "banner-raw.jpg")
OUT_JPG = os.path.join(ROOT, "assets", "banner.jpg")
OUT_WEBP = os.path.join(ROOT, "assets", "banner.webp")
FONTS = os.path.join(ROOT, "assets", "fonts")

W, H = 1280, 640

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

def spaced(draw, xy, text, fnt, fill, spacing=0, anchor="la"):
    """Draw text with tracking. anchor only supports l/m/r for horizontal."""
    x, y = xy
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    if anchor in ("ma", "mm", "ms"):
        x -= total / 2
    elif anchor in ("ra", "rm", "rs"):
        x -= total
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + spacing
    return total

def main():
    im = Image.open(RAW).convert("RGB")
    # 1392x752 -> crop to 2:1 keeping the heads (top crop small, bottom crop larger)
    crop_h = im.width // 2  # 696
    top = 10
    im = im.crop((0, top, im.width, top + crop_h)).resize((W, H), Image.LANCZOS)

    # Cinematic top / bottom gradient for legibility.
    shade = Image.new("L", (1, H), 0)
    px = shade.load()
    for y in range(H):
        if y < 170:
            a = int(150 * (1 - y / 170) ** 1.5)
        elif y > 500:
            a = int(135 * ((y - 500) / 140) ** 1.3)
        else:
            a = 0
        px[0, y] = a
    shade = shade.resize((W, H))
    dark = Image.new("RGB", (W, H), (4, 8, 16))
    im = Image.composite(dark, im, shade)

    # Subtle vignette on the edges.
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, W, H], fill=0)
    for i in range(85):
        alpha = int(70 * (1 - i / 85) ** 2)
        vd.rectangle([i, i, W - 1 - i, H - 1 - i], outline=alpha)
    black = Image.new("RGB", (W, H), (2, 5, 10))
    im = Image.composite(black, im, vig.filter(ImageFilter.GaussianBlur(18)))

    draw = ImageDraw.Draw(im, "RGBA")

    # Kicker
    kicker_f = font("ShareTechMono-Regular.ttf", 12)
    kicker = "AN ORIGINAL VERTICAL WEBTOON  ·  SEASON 1"
    spaced(draw, (W / 2 + 1, 22), kicker, kicker_f, (4, 8, 16, 210), 2.2, "ma")
    spaced(draw, (W / 2, 22), kicker, kicker_f, (203, 224, 240, 255), 2.2, "ma")

    # Title lock-up
    title_f = font("BebasNeue-Regular.ttf", 104)
    second = "SECOND"
    build = "BUILD"
    gap = 18
    w_second = sum(draw.textlength(c, font=title_f) for c in second) + 2.2 * (len(second) - 1)
    w_build = sum(draw.textlength(c, font=title_f) for c in build) + 2.2 * (len(build) - 1)
    total = w_second + gap + w_build + 18
    x0 = (W - total) / 2
    ty = 36

    # shadow
    spaced(draw, (x0 + 3, ty + 4), second, title_f, (0, 0, 0, 180), 2.2)
    spaced(draw, (x0 + w_second + gap + 3, ty + 4), build, title_f, (0, 0, 0, 180), 2.2)
    # words
    spaced(draw, (x0, ty), second, title_f, (244, 239, 228, 255), 2.2)
    spaced(draw, (x0 + w_second + gap, ty), build, title_f, (95, 231, 255, 255), 2.2)
    # amber cursor block
    bx = x0 + w_second + gap + w_build + 14
    draw.rectangle([bx, ty + 14, bx + 9, ty + 92], fill=(255, 189, 89, 245))

    # Bottom tagline pill
    tag_f = font("BarlowCondensed-SemiBold.ttf", 21)
    tag = "REGRESSED AS A GENIUS PROGRAMMER. WITH AN AI IN HIS HEAD."
    tw = sum(draw.textlength(c, font=tag_f) for c in tag) + 1.0 * (len(tag) - 1)
    pad_x, pad_y = 20, 10
    pill_w, pill_h = tw + pad_x * 2, 42
    px0 = (W - pill_w) / 2
    py0 = 574
    pill = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([px0, py0, px0 + pill_w, py0 + pill_h], radius=4,
                         fill=(4, 10, 19, 218), outline=(95, 231, 255, 120), width=1)
    im = Image.alpha_composite(im.convert("RGBA"), pill).convert("RGB")
    draw = ImageDraw.Draw(im, "RGBA")
    spaced(draw, (W / 2, py0 + 10), tag, tag_f, (240, 244, 250, 255), 1.0, "ma")

    # Small episode marker in the bottom-left, balanced by the page credit on the right.
    small_f = font("ShareTechMono-Regular.ttf", 11)
    spaced(draw, (30, 604), "EPISODE 01  /  THE SECOND COMPILE", small_f, (236, 210, 166, 240), 1.4)
    spaced(draw, (W - 30, 604), "AN ORIGINAL SERIES BY MOHAMMAD HARRIS", small_f, (178, 196, 216, 220), 1.4, "ra")

    im.save(OUT_JPG, "JPEG", quality=92, optimize=True, progressive=True)
    im.save(OUT_WEBP, "WEBP", quality=90, method=6)
    print("banner", im.size, OUT_JPG, OUT_WEBP)

if __name__ == "__main__":
    main()
