#!/usr/bin/env python3
"""Build Episode 02 long-image exports from the export-mode browser captures.

Inputs (created by scripts/capture_episode02_exports.js):
  art/export/episode-02/cover.png
  art/export/episode-02/p01.png ... p12.png
  art/export/episode-02/endcard.png

Outputs:
  exports/episode-02-full.jpg            full vertical strip
  exports/episode-02-carousel-1.jpg      cover / hook (1080 x 1350)
  exports/episode-02-carousel-2.jpg      QUILL / index unstable (1080 x 1350)
  exports/episode-02-carousel-3.jpg      the test (1080 x 1350)
  exports/episode-02-carousel-4.jpg      cliffhanger (1080 x 1350)
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "art", "export", "episode-02")
OUT = os.path.join(ROOT, "exports")
FONTS = os.path.join(ROOT, "assets", "fonts")

W, CH = 1080, 1350


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def cover(im, w, h):
    scale = max(w / im.width, h / im.height)
    nw, nh = int(round(im.width * scale)), int(round(im.height * scale))
    out = im.resize((nw, nh), Image.LANCZOS)
    x = (nw - w) // 2
    y = (nh - h) // 2
    return out.crop((x, y, x + w, y + h))


def build_full():
    gap = 24
    parts = [("cover.png", (1080, 540))]
    for n in (1, 2, 3):
        parts.append((f"p{n:02d}.png", (1080, 608)))
    for n in range(4, 13):
        parts.append((f"p{n:02d}.png", (1080, 1440)))
    parts.append(("endcard.png", None))

    loaded = []
    for name, size in parts:
        im = Image.open(os.path.join(SRC, name)).convert("RGB")
        if size is not None and im.size != size:
            im = im.resize(size, Image.LANCZOS)
        loaded.append(im)
    total_h = sum(im.height for im in loaded) + gap * (len(loaded) - 1)
    strip = Image.new("RGB", (1080, total_h), (5, 9, 18))
    y = 0
    for im in loaded:
        strip.paste(im, (0, y))
        y += im.height + gap
    out = os.path.join(OUT, "episode-02-full.jpg")
    strip.save(out, "JPEG", quality=86, optimize=True, progressive=True, subsampling=1)
    print("full strip:", strip.size, "->", out, round(os.path.getsize(out) / 1024 / 1024, 2), "MB")


def build_cover_card():
    card = Image.new("RGB", (W, CH), (5, 9, 18))
    banner = Image.open(os.path.join(ROOT, "assets", "banner.jpg")).convert("RGB").resize((W, 540), Image.LANCZOS)
    card.paste(banner, (0, 0))
    p01 = Image.open(os.path.join(SRC, "p01.png")).convert("RGB").resize((W, 608), Image.LANCZOS)
    card.paste(p01, (0, 540))
    y0 = 1148
    d = ImageDraw.Draw(card)
    for x in range(W):
        t = x / (W - 1)
        if t < 0.55:
            col = (int(95 + (255 - 95) * t / 0.55), int(231 + (189 - 231) * t / 0.55), int(255 + (89 - 255) * t / 0.55))
        else:
            col = (int(255 - (255 - 255) * (t - 0.55) / 0.45), int(189 - (60 - 189) * (t - 0.55) / 0.45), 89)
        d.point((x, y0), fill=col)
    d.rectangle([0, y0 + 1, W, CH], fill=(5, 9, 18))
    kick_f = font("ShareTechMono-Regular.ttf", 20)
    head_f = font("BarlowCondensed-SemiBold.ttf", 46)
    link_f = font("ShareTechMono-Regular.ttf", 18)

    d.text((60, 1172), "EPISODE 02  /  THE EARLY ARRIVAL", font=kick_f, fill=(255, 189, 89))
    d.text((60, 1205), "He knows the day Jae dies.", font=head_f, fill=(244, 239, 228))
    d.text((60, 1250), "He knows about QUILL.", font=head_f, fill=(95, 231, 255))
    d.text((60, 1306), "READ FREE  /  mohammadharrisbin.github.io/regressed-genius", font=link_f, fill=(150, 170, 194))
    d.text((W - 60, 1306), "SWIPE  >", font=link_f, fill=(255, 189, 89), anchor="ra")

    out = os.path.join(OUT, "episode-02-carousel-1.jpg")
    card.save(out, "JPEG", quality=92, optimize=True, progressive=True, subsampling=1)
    print("carousel 1:", card.size, "->", out, round(os.path.getsize(out) / 1024), "KB")


def build_panel_card(src_name, out_name):
    src = os.path.join(SRC, src_name)
    panel = Image.open(src).convert("RGB")
    bg = cover(panel, W, CH).filter(ImageFilter.GaussianBlur(34))
    bg = ImageEnhance.Brightness(bg).enhance(0.42)
    bg = ImageEnhance.Color(bg).enhance(0.9)
    card = bg.convert("RGBA")

    fg_h = CH
    fg_w = int(round(panel.width * fg_h / panel.height))
    fg = panel.resize((fg_w, fg_h), Image.LANCZOS).convert("RGBA")
    x = (W - fg_w) // 2

    shadow = Image.new("RGBA", (W, CH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rectangle([x - 4, 10, x + fg_w + 4, CH - 10], fill=(0, 0, 0, 190))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    card = Image.alpha_composite(card, shadow)
    card.paste(fg, (x, 0), fg)

    d = ImageDraw.Draw(card, "RGBA")
    d.line([(x, 0), (x, CH)], fill=(95, 231, 255, 70), width=1)
    d.line([(x + fg_w - 1, 0), (x + fg_w - 1, CH)], fill=(95, 231, 255, 70), width=1)

    out = os.path.join(OUT, out_name)
    card.convert("RGB").save(out, "JPEG", quality=92, optimize=True, progressive=True, subsampling=1)
    print(out_name, ":", (W, CH), "->", out, round(os.path.getsize(out) / 1024), "KB")


def main():
    os.makedirs(OUT, exist_ok=True)
    build_full()
    build_cover_card()
    build_panel_card("p06.png", "episode-02-carousel-2.jpg")
    build_panel_card("p08.png", "episode-02-carousel-3.jpg")
    build_panel_card("p11.png", "episode-02-carousel-4.jpg")


if __name__ == "__main__":
    main()
