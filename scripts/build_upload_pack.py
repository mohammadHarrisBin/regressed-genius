#!/usr/bin/env python3
"""Generate exports/upload-pack.md and exports/index.html from the real export files.

Run from the repo root after scripts/build_canvas.py and scripts/make_canvas_art.py:
    python3 scripts/build_upload_pack.py
"""
from PIL import Image
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPORTS = os.path.join(ROOT, "exports")
CANVAS_DIR = "webtoon-canvas"
ART_DIR = "webtoon-art"

SERIES_TITLE = "SECOND BUILD"
PROJECT_NAME = "Regressed Genius"
EPISODE_NUMBER = "01"
EPISODE_TITLE = "The Second Compile"
AUTHOR_NAME = "Mohammad Harris"
AUTHOR_HANDLE = "mohammadHarrisBin"
LIVE_URL = "https://mohammadharrisbin.github.io/regressed-genius/"
REPO_URL = "https://github.com/mohammadHarrisBin/regressed-genius"
PACK_URL = LIVE_URL + "exports/index.html"

SYNOPSIS = (
    "Yoon Jae-min builds a trillion-won AI company from a broken laptop — then his best friend and his investor vote him out, and he dies on the drive home. "
    "He wakes up in 2019 as a broke 22-year-old with QUILL, the AI he has not invented yet, in his head. "
    "QUILL remembers every mistake from his first life, and it has a plan to rebuild it better."
)

LONG_DESCRIPTION = """Yoon Jae-min was 29 when he lost everything. Halcyon Labs, the trillion-won AI company he built from a broken laptop, was taken from him in a single board vote. His best friend sold him out. His investor signed the paper. Then his brakes failed on the drive home.

He wakes up at 07:12 on 4 March 2019 — twenty-two, broke, and seven years before Halcyon exists. In his old student room, the air lights up. QUILL, the AI Jae will build in 2025, followed him back. It remembers the crash. It remembers every mistake. And it has a plan: use what is coming, build a war chest, and rewrite the future.

But the future fights back. Every change creates drift, and some people arrive early.

A full-colour vertical-scroll webtoon about genius, betrayal and a second chance, with an AI in your head. Start with Episode 01: The Second Compile."""

CANVAS_KEYWORDS = [
    "Time Travel", "Regression", "Artificial Intelligence", "Second Chance", "Revenge",
    "Betrayal", "Genius", "Startup", "Sci-Fi", "Thriller",
    "Mystery", "Drama", "University", "Growth", "Technology",
]

INSTAGRAM_CAPTION = """He built a trillion-won AI company from a broken laptop. Then his best friend and his investor took it from him. 💀

Yoon Jae-min dies at 29 — and wakes up in 2019 with QUILL, the AI he hasn't invented yet, in his head. 🔁

Episode 01 of SECOND BUILD is live. Read it free: mohammadharrisbin.github.io/regressed-genius (link in bio).

Swipe for the AI, the first trade, and the cliffhanger. ➡️

#webtoon #webtooncanvas #originalwebtoon #webtoonrecommendation #manhwa #koreanwebtoon #scifiwebtoon #timetravel #regression #secondchance #aistory #startup #revenge #comicstagram #indiecomic #webtoonartist #secondbuild #regressedgenius"""

# --- File groups -----------------------------------------------------------------

CANVAS_SLICES = [
    ("001.jpg", "Panels 01–02 · Cold open + the betrayal", "Two panels: Jae removed from Halcyon Labs, then Tae-ho and Chairman Seo in the boardroom."),
    ("002.jpg", "Panel 03 + reboot strip · The crash to 2019", "The crash and the reboot transition into 2019."),
    ("003.jpg", "Panel 04 · Wake up", "Jae wakes up in his old student room in 2019."),
    ("004.jpg", "Panel 05 · Seven years back", "Jae checks his old phone and sees the date."),
    ("005.jpg", "Panel 06 · First contact", "QUILL appears in the air for the first time."),
    ("006.jpg", "Panel 07 · QUILL", "QUILL introduces itself, close-up."),
    ("007.jpg", "Panel 08 · The proof", "Jae tests QUILL; QUILL predicts the Hanul Pay crash."),
    ("008.jpg", "Panel 09 · The decision", "Jae decides to short the stock and build a war chest."),
    ("009.jpg", "Panel 10 · The first trade", "The first trade doubles Jae's money."),
    ("010.jpg", "Panel 11 · The early call", "Tae-ho calls eight months early."),
    ("011.jpg", "Panel 12 · Cliffhanger", "Tae-ho arrives at Jae's door with the name 'Halcyon'."),
]

ART_FILES = [
    ("canvas-cover-square-1080x1080.jpg", "Square series thumbnail (required)", "Webtoon field: Square thumbnail", "1080 × 1080", 500 * 1024, "Text-free key art of Jae and QUILL."),
    ("canvas-cover-vertical-1080x1920.jpg", "Vertical series thumbnail (required)", "Webtoon field: Vertical thumbnail", "1080 × 1920", 700 * 1024, "Text-free vertical key art of Jae and QUILL."),
    ("canvas-episode-thumbnail-202x142.jpg", "Panel 01 crop (202 × 142)", "Webtoon field: Episode thumbnail", "202 × 142", 500 * 1024, "Cropped from Episode 01, panel 01."),
    ("series-icon-1080x1080.jpg", "Square series icon (1:1)", "Instagram profile / link preview / avatar", "1080 × 1080", None, "QUILL emblem on dark navy."),
    ("banner-1280x640.jpg", "README / banner", "README, Open Graph, link preview, press", "1280 × 640", None, "Episode 01 banner with title lock-up."),
]

CAROUSEL_FILES = [
    ("episode-01-carousel-1.jpg", "Slide 1 · Cover + hook", "Episode title, panel 01 and read-free link."),
    ("episode-01-carousel-2.jpg", "Slide 2 · QUILL", "QUILL reveal, panel 07."),
    ("episode-01-carousel-3.jpg", "Slide 3 · First trade", "Hanul Pay trade, panel 10."),
    ("episode-01-carousel-4.jpg", "Slide 4 · Cliffhanger", "Tae-ho at the door, panel 12."),
]


def file_meta(rel_path):
    full = os.path.join(EXPORTS, rel_path)
    im = Image.open(full)
    w, h = im.size
    size = os.path.getsize(full)
    return w, h, size


def kb(size):
    if size >= 1024 * 1024:
        return f"{size / 1024 / 1024:.2f} MB"
    return f"{round(size / 1024)} KB" if size >= 1024 else f"{size} bytes"


def check_files():
    problems = []
    total = 0
    count = len(CANVAS_SLICES)
    for name, _, _ in CANVAS_SLICES:
        full = os.path.join(EXPORTS, CANVAS_DIR, name)
        if not os.path.exists(full):
            problems.append(f"missing {full}")
            continue
        im = Image.open(full)
        size = os.path.getsize(full)
        total += size
        if im.width > 800 or im.height > 1280:
            problems.append(f"{name}: {im.width}x{im.height} exceeds 800x1280")
        if im.width != 800:
            problems.append(f"{name}: width is {im.width}, expected exactly 800")
        if size > 2 * 1024 * 1024:
            problems.append(f"{name}: {size} bytes exceeds 2 MB")
    if count > 100:
        problems.append(f"{count} images exceeds 100")
    if total > 20 * 1024 * 1024:
        problems.append(f"total {total} bytes exceeds 20 MB")
    for name, *_ in ART_FILES:
        full = os.path.join(EXPORTS, ART_DIR, name)
        if not os.path.exists(full):
            problems.append(f"missing {full}")
    for name, *_ in CAROUSEL_FILES:
        full = os.path.join(EXPORTS, name)
        if not os.path.exists(full):
            problems.append(f"missing {full}")
    if problems:
        raise SystemExit("File validation failed:\n  " + "\n  ".join(problems))


# --- upload-pack.md ---------------------------------------------------------------

def build_markdown():
    L = []
    a = L.append
    a(f"# {SERIES_TITLE} — Episode 01 Upload Pack")
    a("")
    a(f"**Episode {EPISODE_NUMBER} · {EPISODE_TITLE}** · Series by {AUTHOR_NAME} (@{AUTHOR_HANDLE})")
    a("")
    a(f"Open the phone-friendly file page: **{PACK_URL}**")
    a("")
    a("Everything in this folder is ready to upload. No edits are needed. The Canvas episode images are in "
      f"**`exports/{CANVAS_DIR}/`**, numbered `001.jpg` to `011.jpg`. Cover art, icon and banner are in "
      f"**`exports/{ART_DIR}/`**. The Instagram carousel is in `exports/`.")
    a("")
    a("---")
    a("")
    a("## 1. Series details to paste")
    a("")
    a("| Field | Value |")
    a("|---|---|")
    a(f"| **Series title** | {SERIES_TITLE} |")
    a(f"| **Project / repo name** | {PROJECT_NAME} (`regressed-genius`, used in the live URL and hashtag) |")
    a(f"| **Episode title** | {EPISODE_TITLE} (shown as Episode {EPISODE_NUMBER}: {EPISODE_TITLE}) |")
    a(f"| **Author name to show** | {AUTHOR_NAME} (handle: @{AUTHOR_HANDLE}) |")
    a("| **Primary category (required)** | Sci-Fi |")
    a("| **Secondary category (optional)** | Thriller |")
    a("| **Content rating** | Teen (13+) — recommended self-assessment answers below |")
    a("| **Language** | English |")
    a(f"| **Character count of short synopsis** | {len(SYNOPSIS)} characters (Canvas limit: 500 or fewer) |")
    a(f"| **Character count of Instagram caption** | {len(INSTAGRAM_CAPTION)} characters (Instagram limit: 2,200) |")
    a("")
    a("### Where to change the author name")
    a("")
    a(f"- **In this pack:** replace `{AUTHOR_NAME}` / `@{AUTHOR_HANDLE}` in this file (`exports/upload-pack.md`) and in `exports/index.html`. The same strings are at the top of `scripts/build_upload_pack.py` if you regenerate the page.")
    a("- **On WEBTOON:** the name shown on your series page is your account's **Creator Nickname** (a pen name). Change it in your WEBTOON account settings / Creator Profile before you publish. The series page and episode pages read that name.")
    a("- **On Instagram:** set your display name or bio to `Mohammad Harris` / `@mohammadHarrisBin`.")
    a("")
    a("### Short synopsis (2–3 sentences — use as the WEBTOON Series Summary)")
    a("")
    a("> " + SYNOPSIS)
    a("")
    a(f"*{len(SYNOPSIS)} characters. Fits the official 500-character Series Summary limit.*")
    a("")
    a("### Longer description (creator profile, link-in-bio page, press, Instagram alt text)")
    a("")
    for para in LONG_DESCRIPTION.split("\n\n"):
        a(para)
        a("")
    a("### Genre and tags")
    a("")
    a("- **WEBTOON categories:** Primary = **Sci-Fi**; Secondary = **Thriller**. Choose the primary category first; the secondary is optional. Both are official Canvas categories. If Thriller is not offered in your dashboard, choose **Drama**.")
    a("- **WEBTOON Keywords** (up to 15, picked from WEBTOON's suggested list if the Keywords section is shown in your dashboard): "
      + ", ".join(CANVAS_KEYWORDS) + ".")
    a("- **Instagram hashtags** (18, included in the caption below): `#webtoon #webtooncanvas #originalwebtoon #webtoonrecommendation #manhwa #koreanwebtoon #scifiwebtoon #timetravel #regression #secondchance #aistory #startup #revenge #comicstagram #indiecomic #webtoonartist #secondbuild #regressedgenius`")
    a("")
    a("### Content rating and language")
    a("")
    a("- **Recommended rating:** **Teen (13+)**. The rating comes from WEBTOON's self-assessment questionnaire, not from a menu pick.")
    a("- **Suggested questionnaire answers for Episode 01:** Violence = **Mild** (a car crash and a non-graphic death; no blood or weapons); Sexual Content = **None**; Nudity = **None**; Profanity = **None**; Alcohol, Tobacco and Substance = **None**; leave all optional theme checkboxes unticked.")
    a("- If Episode 02 adds blood or stronger violence, re-take the questionnaire and move to Young Adult (16+) with Violence = Moderate.")
    a("- **Language:** English.")
    a("")
    a("---")
    a("")
    a("## 2. WEBTOON Canvas rules used (checked 28 December 2026)")
    a("")
    a("| Item | Official rule | Source |")
    a("|---|---|---|")
    a("| Episode image width / height | An image must be **under 800 px wide and 1280 px long** (max **800 × 1280 px**). Larger images are auto-sliced and resized by WEBTOON. | WEBTOON *Before You Publish Checklist*, item 6; *Creators Resource Handbook*; WEBTOON notice 1766 (800×1280) |")
    a("| Images per episode | Up to **100 images** per episode. | *Before You Publish Checklist*, item 6; *Creators Resource Handbook* |")
    a("| File size | Max **2 MB per image** (after slicing/resizing); max **20 MB per episode**. | *Before You Publish Checklist*, item 6; *Creators Resource Handbook* |")
    a("| Accepted formats | **JPG, JPEG or PNG** only. | *Before You Publish Checklist*, item 6; *Creators Resource Handbook* |")
    a("| Series thumbnail — square | **1080 × 1080 px**, **under 500 KB**, JPG/JPEG/PNG. Use English letters and numbers in the filename. | Canvas Help Center, *Designing Your Series & Episode Thumbnails* (updated 15 Dec 2026); *Before You Publish Checklist*, item 4 |")
    a("| Series thumbnail — vertical | **1080 × 1920 px**, **under 700 KB**, JPG/JPEG/PNG. | Canvas Help Center, *Designing Your Series & Episode Thumbnails* (updated 15 Dec 2026); *Before You Publish Checklist*, item 4 |")
    a("| Episode thumbnail | **202 × 142 px** recommended, **under 500 KB**, JPG/JPEG/PNG; filename in English letters and numbers only. | Canvas Help Center, *Designing Your Series & Episode Thumbnails* (updated 15 Dec 2026). Older 2022 checklist says 160×151; the help centre is newer and says 202×142. |")
    a("| Series title | **Under 50 characters**. Avoid multiple special characters, unexpected spaces, trademarked or inappropriate words. | Canvas Help Center, *Series Title and Summary Guidelines* (updated 15 Oct 2025) |")
    a("| Series summary | **500 characters or less**. | *Before You Publish Checklist*, item 3; *Creators Resource Handbook* |")
    a("| Genres / categories | A **primary category is required**; a **secondary category is optional** (up to 2 total). There are **25 categories** after Romance Fantasy and LGBTQ+ were added in January 2026. | Canvas Help Center, *Introducing New Categories for CANVAS Creators* (updated 7 Jan 2026); *How to Publish on WEBTOON* (updated 24 Nov 2025) |")
    a("| Content rating | A self-assessment questionnaire is required: Violence, Sexual Content, Nudity, Profanity, Alcohol/Tobacco/Substance, plus optional theme checkboxes. Ratings: All-Ages, Teen (13+), Young Adult (16+), Mature (18+). Since 1 June 2026 a series must have a rating before you can add episodes. | Canvas Help Center, *WEBTOON CANVAS Content Rating Updates* (updated 27 May 2026) |")
    a("| Publishing access | Series and episode publishing work on the **WEBTOON website (desktop browser)**, not in the WEBTOON app. | Canvas Help Center, *How to Publish on WEBTOON* (updated 24 Nov 2025) |")
    a("| Thumbnail text | Official pro-tip: **do not include text in thumbnails**. Our Canvas covers and series icon are text-free. | *Creators Resource Handbook* / *Before You Publish Checklist*, item 4 |")
    a("| Keywords (optional) | Up to **15 keywords**, chosen from a set list, editable in Manage Series → Edit Series. | Canvas Help Center, *Select Keywords for your CANVAS Series!* (updated 5 Oct 2026) |")
    a("")
    a("**Sources**")
    a("")
    a("- Canvas Help Center — Designing Your Series & Episode Thumbnails: https://webtooncanvas.zendesk.com/hc/en-us/articles/32913712749588-Designing-Your-Series-Episode-Thumbnails-Sizes-Guidelines-and-Help")
    a("- Canvas Help Center — Series Title and Summary Guidelines: https://webtooncanvas.zendesk.com/hc/en-us/articles/35572676527124-Series-Title-and-Summary-Guidelines")
    a("- Canvas Help Center — How to Publish on WEBTOON: https://webtooncanvas.zendesk.com/hc/en-us/articles/18556588863380-How-to-Publish-on-WEBTOON")
    a("- WEBTOON — Before You Publish Checklist (official PDF): https://webtoons-static.pstatic.net/creator101/en/pdf/Before-you-publish-Checklist-Updated.pdf")
    a("- WEBTOON — Creators Resource Handbook (official PDF): https://webtoons-static.pstatic.net/creator101/en/pdf/Creators-Resource-Handbook-Updated.pdf")
    a("- Canvas Help Center — Introducing New Categories for CANVAS Creators: https://webtooncanvas.zendesk.com/hc/en-us/articles/45061327110036-Introducing-New-Categories-for-CANVAS-Creators")
    a("- Canvas Help Center — WEBTOON CANVAS Content Rating Updates: https://webtooncanvas.zendesk.com/hc/en-us/articles/48337973227412-WEBTOON-CANVAS-Content-Rating-Updates")
    a("- Canvas Help Center — Select Keywords for your CANVAS Series!: https://webtooncanvas.zendesk.com/hc/en-us/articles/54272181067796-Select-Keywords-for-your-CANVAS-Series")
    a("- WEBTOON notice — automatic slicing at 800×1280: https://www.webtoons.com/en/notice/detail?noticeNo=1766")
    a("")
    a("**Notes**")
    a("")
    a("- The official checklist recommends having **3 episodes ready** when a series launches. That is a recommendation, not an upload limit; Episode 01 can go up now and Episode 02 can be added later.")
    a("- Our Canvas images are pre-sliced at 800 px wide, so WEBTOON does not need to resize or re-slice them. Each slice cuts only between panels (or between a panel and the reboot strip), so **no speech bubble or caption is split across two images**.")
    a("")
    a("---")
    a("")
    a("## 3. What to upload in each field")
    a("")
    a("| # | WEBTOON Canvas field | What to upload / enter |")
    a("|---|---|---|")
    a(f"| 1 | Series title | `{SERIES_TITLE}` |")
    a("| 2 | Primary category | `Sci-Fi` |")
    a("| 3 | Secondary category | `Thriller` |")
    a("| 4 | Language | `English` |")
    a("| 5 | Series Summary | Paste the Short synopsis above |")
    a(f"| 6 | Square series thumbnail | `exports/{ART_DIR}/canvas-cover-square-1080x1080.jpg` |")
    a(f"| 7 | Vertical series thumbnail | `exports/{ART_DIR}/canvas-cover-vertical-1080x1920.jpg` |")
    a("| 8 | Content Rating | Complete the questionnaire (answers above), then click Approve |")
    a(f"| 9 | Keywords (if shown) | Pick up to 15 from the list above |")
    a(f"| 10 | Episode title | `{EPISODE_TITLE}` |")
    a(f"| 11 | Episode thumbnail | `exports/{ART_DIR}/canvas-episode-thumbnail-202x142.jpg` |")
    a(f"| 12 | Episode images | `exports/{CANVAS_DIR}/001.jpg` → `011.jpg` in order |")
    a("")
    a("Art files in `exports/webtoon-art/`:")
    a("")
    a("| File | Field / use | Size | Dimensions |")
    a("|---|---|---|---|")
    for name, use, field, dims, _limit, _desc in ART_FILES:
        w, h, size = file_meta(os.path.join(ART_DIR, name))
        a(f"| `{name}` | {field} — {use} | {kb(size)} | {w} × {h} |")
    a("")
    a("`series-icon-1080x1080.jpg` is for Instagram/profile icons and link previews (Canvas has no separate icon field; use the square thumbnail there). `banner-1280x640.jpg` is the README / Open Graph / banner image and is not uploaded to a Canvas field. Both are 1:1 or 1280×640 in the same art style as the episode.")
    a("")
    a("### Canvas episode images (upload in this exact order)")
    a("")
    a("Folder: **`exports/webtoon-canvas/`**")
    a("")
    a("| Order | File | Dimensions | Size | Content |")
    a("|---|---|---|---|---|")
    total = 0
    for name, desc, _alt in CANVAS_SLICES:
        w, h, size = file_meta(os.path.join(CANVAS_DIR, name))
        total += size
        a(f"| {int(name[:3])} | `{name}` | {w} × {h} | {kb(size)} | {desc} |")
    a(f"| **Total** | **11 images** | max 800 × 1280 | **{kb(total)}** (limit 20 MB) | Fits all Canvas limits: 800 px wide, max 1088 px tall, max 232 KB per image, 11 of 100 images |")
    a("")
    a("---")
    a("")
    a("## 4. Ordered checklist — WEBTOON Canvas")
    a("")
    a("1. On a computer, open https://www.webtoons.com/en/challenge/publish and sign in. Publishing is not available in the WEBTOON app.")
    a("2. Start a new series. Enter the **Series title** `SECOND BUILD`, **Primary category** `Sci-Fi`, **Secondary category** `Thriller`, **Language** `English`, and paste the **Short synopsis** as the Series Summary.")
    a(f"3. Upload the **Square series thumbnail** `exports/{ART_DIR}/canvas-cover-square-1080x1080.jpg` and the **Vertical series thumbnail** `exports/{ART_DIR}/canvas-cover-vertical-1080x1920.jpg`.")
    a("4. Complete the **Content Rating** questionnaire (answers in section 1), click **Approve**, accept the policies, and click **Create Series**. If the **Keywords** section appears, select up to 15 from the list in section 1.")
    a(f"5. Add an episode: title **{EPISODE_TITLE}**, upload the **Episode thumbnail** `exports/{ART_DIR}/canvas-episode-thumbnail-202x142.jpg`, then upload the 11 images `001.jpg` to `011.jpg` from `exports/{CANVAS_DIR}/` in order. Open **Preview**, check the mobile view, then click **Publish**. (Optional: post the Instagram carousel with the caption below.)")
    a("")
    a("## 5. Ordered checklist — Instagram carousel")
    a("")
    a("1. Open Instagram → **New post** → select these four images in this order:")
    a("")
    a("| Slide | File | Dimensions | Size |")
    a("|---|---|---|---|")
    for name, label, _desc in CAROUSEL_FILES:
        w, h, size = file_meta(name)
        a(f"| {label} | `exports/{name}` | {w} × {h} | {kb(size)} |")
    a("")
    a("2. Keep the 4:5 crop (1080 × 1350) — no edits are needed.")
    a(f"3. Paste the caption below. It is {len(INSTAGRAM_CAPTION)} characters, under Instagram's 2,200-character limit.")
    a("4. Post, and put the live link in your bio: " + LIVE_URL)
    a("")
    a("### Instagram caption (copy everything in the block)")
    a("")
    a("```text")
    a(INSTAGRAM_CAPTION)
    a("```")
    a("")
    a("---")
    a("")
    a("## 6. Quick links")
    a("")
    a(f"- Live episode: {LIVE_URL}")
    a(f"- Phone-friendly upload file page: {PACK_URL}")
    a(f"- Canvas episode images folder: `exports/{CANVAS_DIR}/`")
    a(f"- Canvas art folder: `exports/{ART_DIR}/`")
    a(f"- Repository: {REPO_URL}")
    a("")
    return "\n".join(L) + "\n"


# --- exports/index.html -----------------------------------------------------------

CSS = """
:root{--bg:#050912;--panel:#0a1220;--panel2:#0d1728;--line:rgba(140,180,220,.16);--text:#eaf1f8;--muted:#9db0c6;--cyan:#5fe7ff;--amber:#ffbd59;--red:#ff4d5a;--display:"Bebas Neue","Arial Narrow",Impact,"Helvetica Neue",Arial,sans-serif;--cond:"Barlow Condensed","Arial Narrow","Helvetica Neue",Arial,sans-serif;--mono:"Share Tech Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;--sans:"Barlow",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--sans);font-size:15.5px;line-height:1.55}
body::before{content:"";position:fixed;inset:0;z-index:-1;background:radial-gradient(900px 500px at 85% -5%,rgba(95,231,255,.12),transparent 60%),radial-gradient(700px 420px at 0% 20%,rgba(255,189,89,.08),transparent 60%),linear-gradient(180deg,#050912,#070d18 55%,#050912);pointer-events:none}
a{color:var(--cyan);text-decoration:none}
a:hover{text-decoration:underline}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1040px;margin:0 auto;padding:0 16px 56px}
header.hero{padding:26px 0 18px;border-bottom:1px solid var(--line)}
.kicker{font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:var(--amber);text-transform:uppercase;margin:0 0 8px}
h1{font-family:var(--display);font-weight:400;font-size:clamp(48px,14vw,86px);line-height:.95;letter-spacing:.025em;margin:0 0 10px}
h1 span{color:var(--cyan)}
.lede{color:#c7d6e6;max-width:62ch;margin:0 0 12px;font-size:16px;line-height:1.55}
.byline{font-family:var(--mono);font-size:11px;letter-spacing:.04em;color:var(--muted);margin:0 0 16px}
.byline b{color:#eaf1f8;font-weight:400}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}
.jump a{font-family:var(--mono);font-size:11px;letter-spacing:.05em;border:1px solid var(--line);border-radius:999px;padding:7px 11px;color:#d7e4f2;background:rgba(10,18,32,.75)}
.jump a:hover{border-color:rgba(95,231,255,.55);text-decoration:none;color:var(--cyan)}
.note{background:rgba(255,189,89,.08);border:1px solid rgba(255,189,89,.28);border-radius:10px;padding:10px 12px;font-size:13px;color:#f0dfc4;margin:14px 0 0}
section{margin-top:30px}
.sec-head{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:0 0 4px}
.sec-num{font-family:var(--mono);color:var(--amber);font-size:12px;letter-spacing:.08em}
h2{font-family:var(--cond);font-weight:600;font-size:clamp(24px,6.5vw,34px);line-height:1.08;margin:0}
.sub{color:var(--muted);font-size:14px;margin:6px 0 14px;max-width:74ch}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:12px}
.card{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column;min-width:0}
.thumb{display:flex;align-items:center;justify-content:center;background:#070d17;border-bottom:1px solid var(--line);min-height:110px;max-height:280px;overflow:hidden}
.thumb img{width:100%;height:auto;max-height:280px;object-fit:contain}
.card-body{padding:10px 10px 11px;display:flex;flex-direction:column;gap:3px;flex:1}
.card h3{font-family:var(--cond);font-size:19px;font-weight:600;margin:0;line-height:1.15;overflow-wrap:anywhere}
.card .tag{font-family:var(--mono);font-size:10px;letter-spacing:.07em;color:var(--cyan);text-transform:uppercase}
.card .meta{font-family:var(--mono);font-size:10.5px;color:var(--muted);margin:0}
.card .desc{font-size:12.5px;color:#b9c9da;margin:2px 0 6px;line-height:1.42}
.btns{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto}
.btn{display:inline-flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:11px;letter-spacing:.04em;padding:8px 10px;border-radius:8px;border:1px solid var(--line);color:#dce9f6;background:rgba(5,9,18,.5);cursor:pointer;line-height:1.1;min-height:34px}
.btn:hover{text-decoration:none;border-color:rgba(95,231,255,.55);color:var(--cyan)}
.btn.primary{background:var(--cyan);border-color:var(--cyan);color:#04101b;font-weight:700}
.btn.primary:hover{background:#9af0ff;color:#04101b}
.btn.amber{background:var(--amber);border-color:var(--amber);color:#1a1205;font-weight:700}
.btn.amber:hover{background:#ffd083;color:#1a1205}
.wide-card{grid-column:1/-1}
.copy-grid{display:grid;grid-template-columns:1fr;gap:12px}
.copy-box{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:13px 13px 12px}
.copy-head{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:7px;flex-wrap:wrap}
.copy-head h3{margin:0;font-family:var(--cond);font-weight:600;font-size:19px;line-height:1.15}
.copy-head .meta{font-family:var(--mono);font-size:10.5px;color:var(--muted)}
.copytext{margin:0;font-size:14.5px;line-height:1.55;color:#dce7f3;white-space:pre-wrap;overflow-wrap:anywhere}
.copytext.small{font-size:14px;color:#c6d4e3}
ol.steps{margin:8px 0 0;padding-left:22px}
ol.steps li{margin:0 0 9px;color:#d5e1ee;font-size:14.5px}
ol.steps li b{color:#fff}
code{font-family:var(--mono);font-size:.88em;background:rgba(95,231,255,.09);border:1px solid rgba(95,231,255,.16);padding:1px 4px;border-radius:4px;overflow-wrap:anywhere}
.rules{width:100%;border-collapse:collapse;font-size:12.5px;margin-top:10px}
.rules th,.rules td{text-align:left;vertical-align:top;padding:8px 7px;border-bottom:1px solid var(--line)}
.rules th{font-family:var(--mono);font-size:10px;letter-spacing:.07em;color:var(--amber);text-transform:uppercase;font-weight:400}
.rules td:first-child{color:#fff;width:34%}
details.src{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin-top:12px;font-size:12.5px;color:#bccddd}
details.src summary{cursor:pointer;color:#dbe9f7;font-family:var(--mono);font-size:11px;letter-spacing:.05em}
details.src li{margin:5px 0;overflow-wrap:anywhere}
.footer{margin-top:34px;border-top:1px solid var(--line);padding-top:16px;font-family:var(--mono);font-size:10.5px;letter-spacing:.04em;color:var(--muted);display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:space-between}
.btn.copy-ok{background:var(--cyan)!important;border-color:var(--cyan)!important;color:#04101b!important}
@media (max-width:370px){.grid{grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:9px}.card-body{padding:9px}.btn{font-size:10px;padding:7px 8px}}
@media (min-width:720px){.grid{grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:14px}.copy-grid{grid-template-columns:1fr 1fr}.wide-card{grid-column:span 2}}
"""

JS = """
(function(){
  function flash(btn, ok){
    var old = btn.getAttribute('data-label') || btn.textContent;
    btn.setAttribute('data-label', old);
    btn.textContent = ok ? 'Copied!' : 'Press Ctrl+C';
    btn.classList.toggle('copy-ok', ok);
    setTimeout(function(){ btn.textContent = btn.getAttribute('data-label'); btn.classList.remove('copy-ok'); }, 1600);
  }
  function legacyCopy(text){
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly','');
    ta.style.position='fixed'; ta.style.top='-1000px'; ta.style.opacity='0';
    document.body.appendChild(ta); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch(e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  document.addEventListener('click', function(ev){
    var btn = ev.target.closest ? ev.target.closest('[data-copy]') : null;
    if(!btn) return;
    var el = document.getElementById(btn.getAttribute('data-copy'));
    if(!el) return;
    var text = el.innerText.trim();
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(function(){ flash(btn, true); }).catch(function(){
        flash(btn, legacyCopy(text));
      });
    } else {
      flash(btn, legacyCopy(text));
    }
  });
})();
"""


def esc(s):
    return html.escape(str(s), quote=True)


def copy_block(cid, title, text, meta="", mono=False, small=False, wide=False, button_label="Copy"):
    cls = "copytext small" if small else "copytext"
    meta_html = f'<span class="meta">{esc(meta)}</span>' if meta else ""
    return (
        f'<div class="copy-box{" wide-card" if wide else ""}">'
        f'<div class="copy-head"><h3>{esc(title)}</h3><div>{meta_html} '
        f'<button class="btn amber" type="button" data-copy="{cid}">{esc(button_label)}</button></div></div>'
        f'<p class="{cls}" id="{cid}">{esc(text)}</p></div>'
    )


def file_card(rel_path, title, meta_text, desc, tag="", alt="", wide=False):
    full = os.path.join(EXPORTS, rel_path)
    im = Image.open(full)
    w, h = im.size
    return (
        f'<article class="card{" wide-card" if wide else ""}">'
        f'<a class="thumb" href="{esc(rel_path)}" target="_blank" rel="noopener" aria-label="Open {esc(rel_path)}">'
        f'<img src="{esc(rel_path)}" width="{w}" height="{h}" loading="lazy" alt="{esc(alt or title)}"></a>'
        f'<div class="card-body">'
        + (f'<span class="tag">{esc(tag)}</span>' if tag else "")
        + f'<h3>{esc(title)}</h3><p class="meta">{esc(meta_text)}</p>'
        + (f'<p class="desc">{esc(desc)}</p>' if desc else "")
        + f'<div class="btns"><a class="btn primary" href="{esc(rel_path)}" download="{esc(os.path.basename(rel_path))}">Download</a>'
        f'<a class="btn" href="{esc(rel_path)}" target="_blank" rel="noopener">Open</a></div>'
        f'</div></article>'
    )


def build_html():
    parts = []
    a = parts.append
    a('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n')
    a(f'<title>{esc(SERIES_TITLE)} — Episode 01 Upload Pack</title>\n')
    a('<meta name="description" content="Download every file for SECOND BUILD Episode 01: WEBTOON Canvas episode images, covers, icon and Instagram carousel.">\n')
    a('<meta name="theme-color" content="#050912">\n')
    a('<script>window.SECOND_BUILD_FONT_BASE = "../assets/fonts/";</script>\n')
    a('<script src="../assets/js/fonts.js"></script>\n')
    a('<style>' + CSS + '</style>\n</head>\n<body>\n<div class="wrap">\n')
    a('<header class="hero">\n')
    a('<p class="kicker">Episode 01 · Upload Pack</p>\n')
    a(f'<h1>{esc(SERIES_TITLE.split()[0])} <span>{esc(" ".join(SERIES_TITLE.split()[1:]))}</span></h1>\n')
    a(f'<p class="lede">Every file you need to post <b>Episode 01: {esc(EPISODE_TITLE)}</b> to WEBTOON Canvas and Instagram. Tap <b>Download</b> to save a file. Everything is pre-sized and in order.</p>\n')
    a(f'<p class="byline">Series by <b>{esc(AUTHOR_NAME)}</b> · <b>@{esc(AUTHOR_HANDLE)}</b> · <a href="../index.html">Read Episode 01</a> · <a href="upload-pack.md">upload-pack.md</a></p>\n')
    a('<div class="note"><b>Order:</b> WEBTOON Canvas images are <code>001.jpg</code> to <code>011.jpg</code>. On a phone, tap <b>Download</b>; if the image opens instead, press and hold it and choose <b>Save Image</b>.</div>\n')
    a('<nav class="jump" aria-label="Jump to section"><a href="#steps">Upload order</a><a href="#canvas-images">Canvas images</a><a href="#canvas-art">Covers &amp; icon</a><a href="#instagram">Instagram</a><a href="#copy">Copy text</a><a href="#rules">Rules</a></nav>\n')
    a('</header>\n')

    # 1. Steps
    a('<section id="steps">\n')
    a('<div class="sec-head"><span class="sec-num">01</span><h2>Upload order</h2></div>\n')
    a('<p class="sub">Use the WEBTOON website on a computer — Canvas publishing does not work in the WEBTOON app.</p>\n')
    a('<div class="copy-box">\n<h3 style="margin:0 0 6px;font-family:var(--cond);font-size:21px;font-weight:600;line-height:1.15">WEBTOON Canvas — 5 steps</h3>\n<ol class="steps">\n')
    a('<li>Open <a href="https://www.webtoons.com/en/challenge/publish" target="_blank" rel="noopener">webtoons.com/en/challenge/publish</a> on a computer and sign in.</li>\n')
    a(f'<li>Create a series: title <b>{esc(SERIES_TITLE)}</b>, Primary category <b>Sci-Fi</b>, Secondary category <b>Thriller</b>, Language <b>English</b>, and paste the <a href="#c-synopsis">short synopsis</a> as the Summary.</li>\n')
    a('<li>Upload the <a href="#canvas-art">square and vertical series thumbnails</a>.</li>\n')
    a('<li>Complete the <b>Content Rating</b> questionnaire (Teen 13+ answers are in <a href="upload-pack.md">upload-pack.md</a>), click Approve, and click Create Series.</li>\n')
    a(f'<li>Add an episode: title <b>{esc(EPISODE_TITLE)}</b>, upload the <a href="#canvas-art">episode thumbnail</a>, then upload <code>001.jpg</code> to <code>011.jpg</code> from the <a href="#canvas-images">Canvas images</a> below. Preview, then Publish.</li>\n')
    a('</ol>\n</div>\n')
    a('<div class="copy-box" style="margin-top:12px">\n<h3 style="margin:0 0 6px;font-family:var(--cond);font-size:21px;font-weight:600;line-height:1.15">Instagram — 4 steps</h3>\n<ol class="steps">\n')
    a('<li>New post, then choose the <a href="#instagram">4 carousel images</a> in order (1 to 4).</li>\n')
    a('<li>Keep the 4:5 crop (1080 × 1350). No edits needed.</li>\n')
    a('<li>Paste the <a href="#c-caption">Instagram caption</a>.</li>\n')
    a(f'<li>Post, and put the live link in your bio: <a href="{LIVE_URL}">{esc(LIVE_URL.replace("https://", ""))}</a></li>\n')
    a('</ol>\n</div>\n</section>\n')

    # 2. Canvas images
    total = 0
    cards = []
    for name, desc, alt in CANVAS_SLICES:
        rel = f"{CANVAS_DIR}/{name}"
        w, h, size = file_meta(rel)
        total += size
        cards.append(file_card(rel, name, f"{w} × {h} · {kb(size)}", desc, tag="WEBTOON Canvas · episode", alt=alt))
    a('<section id="canvas-images">\n')
    a('<div class="sec-head"><span class="sec-num">02</span><h2>WEBTOON Canvas — episode images</h2></div>\n')
    a(f'<p class="sub">Upload in this order: <b>001.jpg to 011.jpg</b>. Folder: <code>exports/{CANVAS_DIR}/</code>. Each image is exactly 800 px wide and under 1280 px tall (max 1088 px), max 232 KB each, {kb(total)} total — inside the Canvas limits of 800×1280 px, 2 MB per image, 20 MB and 100 images per episode. Every cut falls between panels, so no speech bubble is split.</p>\n')
    a('<div class="grid">\n' + "\n".join(cards) + '\n</div>\n</section>\n')

    # 3. Canvas art
    art_cards = []
    for name, use, field, dims, limit, desc in ART_FILES:
        rel = f"{ART_DIR}/{name}"
        w, h, size = file_meta(rel)
        lim = f" · limit < {limit // 1024} KB" if limit else ""
        if name.startswith("canvas-cover"):
            tag = "WEBTOON Canvas · cover"
        elif "episode-thumbnail" in name:
            tag = "Episode thumbnail"
        elif "icon" in name:
            tag = "Series icon"
        else:
            tag = "Banner"
        art_cards.append(file_card(rel, name, f"{w} × {h} · {kb(size)}{lim}", f"{field}. {desc}", tag=tag))
    a('<section id="canvas-art">\n')
    a('<div class="sec-head"><span class="sec-num">03</span><h2>Covers, thumbnail, icon &amp; banner</h2></div>\n')
    a('<p class="sub">All in the same art style as Episode 01. Folder: <code>exports/webtoon-art/</code>. The Canvas covers and icon are text-free (WEBTOON recommends no text in thumbnails). Use the square and vertical covers in the two thumbnail fields, the 202 × 142 file as the episode thumbnail, the series icon as an avatar, and the 1280 × 640 banner for README / link previews.</p>\n')
    a('<div class="grid">\n' + "\n".join(art_cards) + '\n</div>\n</section>\n')

    # 4. Instagram
    ig_cards = []
    for idx, (name, label, desc) in enumerate(CAROUSEL_FILES, start=1):
        w, h, size = file_meta(name)
        ig_cards.append(file_card(name, name, f"{w} × {h} · {kb(size)}", f"{label}. {desc}", tag=f"Instagram slide {idx}"))
    a('<section id="instagram">\n')
    a('<div class="sec-head"><span class="sec-num">04</span><h2>Instagram — carousel</h2></div>\n')
    a('<p class="sub">Post these four images in order, left to right. They are already 4:5 (1080 × 1350). Folder: <code>exports/</code>.</p>\n')
    a('<div class="grid">\n' + "\n".join(ig_cards) + '\n</div>\n')
    a('<div class="copy-grid" style="margin-top:14px">\n')
    a(copy_block("c-caption", "Instagram caption", INSTAGRAM_CAPTION, meta=f"{len(INSTAGRAM_CAPTION)} / 2,200 characters", button_label="Copy caption", wide=True))
    a('</div>\n</section>\n')

    # 5. Copy text
    a('<section id="copy">\n')
    a('<div class="sec-head"><span class="sec-num">05</span><h2>Copy-ready text</h2></div>\n')
    a('<p class="sub">Tap a button to copy. These values match <code>exports/upload-pack.md</code>.</p>\n')
    a('<div class="copy-grid">\n')
    a(copy_block("c-title", "Series title", SERIES_TITLE, meta="WEBTOON title field"))
    a(copy_block("c-episode", "Episode title", EPISODE_TITLE, meta="WEBTOON episode field"))
    a(copy_block("c-synopsis", "Short synopsis (Canvas Series Summary)", SYNOPSIS, meta=f"{len(SYNOPSIS)} / 500 characters"))
    a(copy_block("c-author", "Author name", f"{AUTHOR_NAME}\n@{AUTHOR_HANDLE}", meta="Display name + handle"))
    a(copy_block("c-genre", "Genres / categories", "Primary: Sci-Fi\nSecondary: Thriller\nLanguage: English", meta="Choose up to 2 categories"))
    a(copy_block("c-rating", "Content rating", "Recommended: Teen (13+)\nViolence: Mild\nSexual Content: None\nNudity: None\nProfanity: None\nAlcohol / Tobacco / Substance: None\nLeave optional theme boxes unticked.", meta="Self-assessment answers"))
    a(copy_block("c-keywords", "WEBTOON keywords (up to 15)", ", ".join(CANVAS_KEYWORDS), meta="If the Keywords section is shown", button_label="Copy keywords", wide=True))
    a(copy_block("c-long", "Longer description", LONG_DESCRIPTION, meta=f"{len(LONG_DESCRIPTION)} characters", wide=True))
    a(copy_block("c-hashtags", "Instagram hashtags", "#webtoon #webtooncanvas #originalwebtoon #webtoonrecommendation #manhwa #koreanwebtoon #scifiwebtoon #timetravel #regression #secondchance #aistory #startup #revenge #comicstagram #indiecomic #webtoonartist #secondbuild #regressedgenius", meta="18 hashtags", button_label="Copy hashtags"))
    a('</div>\n</section>\n')

    # 6. Rules
    rules_rows = [
        ("Episode image size", "Max 800 px wide × 1280 px tall per image. Larger images are auto-sliced by WEBTOON."),
        ("Images per episode", "Up to 100."),
        ("File size", "Max 2 MB per image; max 20 MB per episode."),
        ("Formats", "JPG, JPEG or PNG only."),
        ("Square series thumbnail", "1080 × 1080 px, under 500 KB, JPG/JPEG/PNG."),
        ("Vertical series thumbnail", "1080 × 1920 px, under 700 KB, JPG/JPEG/PNG."),
        ("Episode thumbnail", "202 × 142 px recommended, under 500 KB, JPG/JPEG/PNG. (Older 2022 checklist says 160 × 151; the Dec 2026 help centre uses 202 × 142.)"),
        ("Series title", "Under 50 characters; no trademarked or inappropriate words; avoid multiple special characters."),
        ("Series summary", "500 characters or less."),
        ("Genres / categories", "Primary required, secondary optional (up to 2). 25 categories as of January 2026."),
        ("Content rating", "Required self-assessment; ratings are All-Ages, Teen (13+), Young Adult (16+), Mature (18+). Must be rated before adding episodes."),
        ("Publishing", "Use the WEBTOON website on a computer; publishing is not available in the app."),
    ]
    a('<section id="rules">\n')
    a('<div class="sec-head"><span class="sec-num">06</span><h2>Canvas rules used</h2></div>\n')
    a('<p class="sub">Checked on 28 December 2026 from WEBTOON\'s official Canvas help centre and the official Creators 101 PDFs.</p>\n')
    a('<table class="rules"><thead><tr><th>Rule</th><th>Official limit</th></tr></thead><tbody>\n')
    for k, v in rules_rows:
        a(f'<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>\n')
    a('</tbody></table>\n')
    a('<details class="src"><summary>Official sources</summary><ul>\n')
    sources = [
        ("Designing Your Series & Episode Thumbnails (updated 15 Dec 2026)", "https://webtooncanvas.zendesk.com/hc/en-us/articles/32913712749588-Designing-Your-Series-Episode-Thumbnails-Sizes-Guidelines-and-Help"),
        ("Series Title and Summary Guidelines (updated 15 Oct 2025)", "https://webtooncanvas.zendesk.com/hc/en-us/articles/35572676527124-Series-Title-and-Summary-Guidelines"),
        ("How to Publish on WEBTOON (updated 24 Nov 2025)", "https://webtooncanvas.zendesk.com/hc/en-us/articles/18556588863380-How-to-Publish-on-WEBTOON"),
        ("Before You Publish Checklist (official PDF)", "https://webtoons-static.pstatic.net/creator101/en/pdf/Before-you-publish-Checklist-Updated.pdf"),
        ("Creators Resource Handbook (official PDF)", "https://webtoons-static.pstatic.net/creator101/en/pdf/Creators-Resource-Handbook-Updated.pdf"),
        ("Introducing New Categories for CANVAS Creators (updated 7 Jan 2026)", "https://webtooncanvas.zendesk.com/hc/en-us/articles/45061327110036-Introducing-New-Categories-for-CANVAS-Creators"),
        ("WEBTOON CANVAS Content Rating Updates (updated 27 May 2026)", "https://webtooncanvas.zendesk.com/hc/en-us/articles/48337973227412-WEBTOON-CANVAS-Content-Rating-Updates"),
        ("Select Keywords for your CANVAS Series! (updated 5 Oct 2026)", "https://webtooncanvas.zendesk.com/hc/en-us/articles/54272181067796-Select-Keywords-for-your-CANVAS-Series"),
        ("WEBTOON notice: automatic slicing at 800×1280", "https://www.webtoons.com/en/notice/detail?noticeNo=1766"),
    ]
    for label, url in sources:
        a(f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a></li>\n')
    a('</ul></details>\n')
    a('<p class="sub" style="margin-top:12px">Official note: the checklist recommends having 3 episodes ready for launch. That is advice, not a limit — Episode 01 can go up now.</p>\n')
    a('</section>\n')

    a(f'<footer class="footer"><span>© 2026 {esc(AUTHOR_NAME)} · {esc(SERIES_TITLE)}</span><span><a href="../index.html">Read Episode 01</a> · <a href="upload-pack.md">upload-pack.md</a> · <a href="{esc(REPO_URL)}" target="_blank" rel="noopener">GitHub</a></span></footer>\n')
    a('</div>\n<script>' + JS + '</script>\n</body>\n</html>\n')
    return "".join(parts)


def main():
    check_files()
    md = build_markdown()
    html_text = build_html()
    with open(os.path.join(EXPORTS, "upload-pack.md"), "w", encoding="utf-8") as f:
        f.write(md)
    with open(os.path.join(EXPORTS, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_text)
    print("upload-pack.md:", len(md.encode("utf-8")), "bytes")
    print("index.html:", len(html_text.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
