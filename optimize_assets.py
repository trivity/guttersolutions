"""Download self-hosted woff2 fonts, convert oversized PNGs to WebP, and generate favicons/OG image."""
from __future__ import annotations

import io
import re
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
IMAGES = ROOT / "images"
FONTS = ROOT / "fonts"
ICONS = ROOT / "icons"
FONTS.mkdir(exist_ok=True)
ICONS.mkdir(exist_ok=True)

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as res:
        return res.read()


def download_fonts() -> None:
    css_url = (
        "https://fonts.googleapis.com/css2?"
        "family=Ubuntu:wght@300;400;700&"
        "family=Exo+2:wght@400;600;700&"
        "family=Poppins:ital,wght@0,300;0,400;0,500;0,600;1,400&display=swap"
    )
    css = fetch(css_url).decode("utf-8")
    mapping = {
        ("Ubuntu", "300", "normal"): "ubuntu-300.woff2",
        ("Ubuntu", "400", "normal"): "ubuntu-400.woff2",
        ("Ubuntu", "700", "normal"): "ubuntu-700.woff2",
        ("Exo 2", "400", "normal"): "exo2-400.woff2",
        ("Exo 2", "600", "normal"): "exo2-600.woff2",
        ("Exo 2", "700", "normal"): "exo2-700.woff2",
        ("Poppins", "300", "normal"): "poppins-300.woff2",
        ("Poppins", "400", "normal"): "poppins-400.woff2",
        ("Poppins", "500", "normal"): "poppins-500.woff2",
        ("Poppins", "600", "normal"): "poppins-600.woff2",
        ("Poppins", "400", "italic"): "poppins-400-italic.woff2",
    }
    best: dict[str, tuple[int, str]] = {}
    blocks = re.split(r"@font-face\s*", css)
    for block in blocks:
        family = re.search(r"font-family:\s*'([^']+)'", block)
        weight = re.search(r"font-weight:\s*(\d+)", block)
        style = re.search(r"font-style:\s*(\w+)", block)
        src = re.search(r"src:\s*url\(([^)]+)\)", block)
        urange = re.search(r"unicode-range:\s*([^;]+)", block)
        if not (family and weight and style and src):
            continue
        key = (family.group(1), weight.group(1), style.group(1))
        filename = mapping.get(key)
        if not filename:
            continue
        score = 2 if urange and "U+0000-00FF" in urange.group(1) else 1
        prev = best.get(filename)
        if not prev or score > prev[0]:
            best[filename] = (score, src.group(1))
    for filename, (_score, url) in best.items():
        dest = FONTS / filename
        dest.write_bytes(fetch(url))
        print(f"font saved {filename} ({dest.stat().st_size} bytes)")


MAX_W = {
    "hero-1-roof": 1200,
    "hero-2-cleaning": 1000,
    "hero-3-downspout": 900,
    "hero-4-tiles": 900,
    "hero-bg-pattern": 1400,
    "hero-bg-right-overlay": 1200,
    "cta-bg": 1600,
    "svc-bg-pattern": 1400,
    "svc-1-roofing": 900,
    "svc-2-cleaning": 900,
    "svc-3-downpipe": 900,
    "svc-4-inspection": 900,
    "svc-roofing": 900,
    "svc-gutter-cleaning": 900,
    "gal-1": 800,
    "gal-2": 800,
    "gal-3": 800,
    "gal-4": 800,
    "gal-5": 800,
    "gal-6": 800,
    "gal-7": 800,
    "about-photo": 1000,
    "about-hex-overlay": 1400,
    "test-bg-worker": 1000,
    "test-avatar": 160,
    "nav-logo": 400,
}

BG_NAMES = {
    "hero-bg-pattern",
    "hero-bg-right-overlay",
    "cta-bg",
    "svc-bg-pattern",
    "about-hex-overlay",
}


def convert_images() -> None:
    for path in sorted(IMAGES.glob("*.png")):
        stem = path.stem
        out = IMAGES / f"{stem}.webp"
        try:
            im = Image.open(path)
            im.load()
        except Exception as exc:
            print(f"skip {path.name}: {exc}")
            continue
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA") if "A" in im.getbands() else im.convert("RGB")
        max_w = MAX_W.get(stem, 1600)
        if im.width > max_w:
            ratio = max_w / im.width
            im = im.resize((max_w, int(im.height * ratio)), Image.Resampling.LANCZOS)
        quality = 68 if stem in BG_NAMES else 78
        save_kwargs = {"format": "WEBP", "quality": quality, "method": 6}
        if im.mode == "RGBA":
            save_kwargs["lossless"] = False
        im.save(out, **save_kwargs)
        print(f"{path.name:28} {path.stat().st_size:9,} -> {out.name:28} {out.stat().st_size:9,}")


def crop_mark(logo: Image.Image) -> Image.Image:
    """Tight crop of the circular G mark, no wordmark."""
    w, h = logo.size
    # Icon sits in the left ~42% of the 394x200 logo
    box = (0, 8, 120, h - 4)
    crop = logo.crop(box)
    # Square canvas, keep transparency
    side = max(crop.size)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2), crop)
    return canvas


def make_icons() -> None:
    logo = Image.open(IMAGES / "nav-logo.png").convert("RGBA")
    mark = crop_mark(logo)
    # Place mark on brand teal for contrast in browser chrome
    def on_teal(size: int) -> Image.Image:
        canvas = Image.new("RGBA", (size, size), (26, 65, 66, 255))
        padded = int(size * 0.12)
        inner = mark.resize((size - padded * 2, size - padded * 2), Image.Resampling.LANCZOS)
        canvas.paste(inner, (padded, padded), inner)
        return canvas

    sizes_png = {
        ICONS / "favicon-16.png": 16,
        ICONS / "favicon-32.png": 32,
        ICONS / "favicon-48.png": 48,
        ROOT / "apple-touch-icon.png": 180,
        ICONS / "android-chrome-192x192.png": 192,
        ICONS / "android-chrome-512x512.png": 512,
    }
    for dest, size in sizes_png.items():
        on_teal(size).save(dest, "PNG", optimize=True)
        print(f"icon {dest.name}")

    ico_images = [on_teal(s).convert("RGBA") for s in (16, 32, 48)]
    ico_images[0].save(
        ROOT / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48)],
        append_images=ico_images[1:],
    )
    print("icon favicon.ico")

    # Open Graph 1200x630 — photo left, white logo card right
    og = Image.new("RGB", (1200, 630), (26, 65, 66))
    draw = ImageDraw.Draw(og)
    hero = IMAGES / "hero-2-cleaning.webp"
    if hero.exists():
        photo = Image.open(hero).convert("RGB")
        ratio = 630 / photo.height
        photo = photo.resize((int(photo.width * ratio), 630), Image.Resampling.LANCZOS)
        photo = photo.crop((0, 0, 560, 630))
        og.paste(photo, (0, 0))
    draw.rounded_rectangle((600, 150, 1140, 430), radius=18, fill=(255, 255, 255))
    logo_w = 460
    logo_h = int(logo.height * (logo_w / logo.width))
    logo_resized = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
    lx = 600 + (540 - logo_w) // 2
    ly = 150 + (280 - logo_h) // 2
    og.paste(logo_resized, (lx, ly), logo_resized)
    draw.rectangle((0, 540, 1200, 630), fill=(116, 207, 79))
    try:
        font = ImageFont.truetype("arial.ttf", 28)
    except OSError:
        font = ImageFont.load_default()
    draw.text((40, 568), "Atlanta Gutter Cleaning  |  (470) 450-8128", fill=(26, 65, 66), font=font)
    og.save(IMAGES / "og-cover.jpg", "JPEG", quality=85, optimize=True)
    print("og-cover.jpg")


if __name__ == "__main__":
    download_fonts()
    convert_images()
    make_icons()
    print("done")
