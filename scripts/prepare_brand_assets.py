#!/usr/bin/env python3
"""Optimize official PUCHA|DEV Vergleich artwork for responsive display."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from statistics import mean

from PIL import Image, ImageChops, ImageOps, ImageStat

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "brand-source"
TARGET = ROOT / "assets" / "brand"

LOGOS = (
    ("vergleich-logo-quer.png", "vergleich-logo-quer.webp", 1100),
    ("vergleich-logo-schrift.png", "vergleich-logo-schrift.webp", 1100),
)
BANNERS = (
    ("vergleich-banner.jpeg", "vergleich-banner", 86),
    ("vergleich-contact-banner.jpeg", "vergleich-contact-banner", 84),
)
RESPONSIVE_WIDTHS = (640, 960, 1440)


def trim_logo(image: Image.Image) -> Image.Image:
    """Trim unused canvas around the visible logo, preserving original artwork."""
    image = ImageOps.exif_transpose(image).convert("RGBA")
    alpha = image.getchannel("A")
    alpha_bbox = alpha.point(lambda value: 255 if value > 12 else 0).getbbox()

    if alpha_bbox and alpha_bbox != (0, 0, image.width, image.height):
        bbox = alpha_bbox
    else:
        rgb = image.convert("RGB")
        patch_size = max(8, min(32, image.width // 32, image.height // 32))
        corners = (
            (0, 0, patch_size, patch_size),
            (image.width - patch_size, 0, image.width, patch_size),
            (0, image.height - patch_size, patch_size, image.height),
            (image.width - patch_size, image.height - patch_size, image.width, image.height),
        )
        background_samples = [
            ImageStat.Stat(rgb.crop(box)).median for box in corners
        ]
        background = tuple(
            int(round(mean(sample[channel] for sample in background_samples)))
            for channel in range(3)
        )
        background_image = Image.new("RGB", rgb.size, background)
        difference = ImageChops.difference(rgb, background_image).convert("L")
        mask = difference.point(lambda value: 255 if value > 34 else 0)
        bbox = mask.getbbox() or (0, 0, image.width, image.height)

    left, top, right, bottom = bbox
    padding_x = max(16, int((right - left) * 0.045))
    padding_y = max(16, int((bottom - top) * 0.10))
    bbox = (
        max(0, left - padding_x),
        max(0, top - padding_y),
        min(image.width, right + padding_x),
        min(image.height, bottom + padding_y),
    )
    return image.crop(bbox)


def save_logo(source_name: str, target_name: str, max_width: int) -> dict[str, int | str]:
    source = SOURCE / source_name
    target = TARGET / target_name
    if not source.is_file():
        raise FileNotFoundError(f"Official logo missing: {source}")

    with Image.open(source) as opened:
        image = trim_logo(opened)
    if image.width > max_width:
        height = round(image.height * max_width / image.width)
        image = image.resize((max_width, height), Image.Resampling.LANCZOS)
    image.save(target, "WEBP", quality=90, method=6)
    result = {"file": target.relative_to(ROOT).as_posix(), "width": image.width, "height": image.height,
              "bytes": target.stat().st_size}
    print(f"LOGO {result['file']}: {image.width}x{image.height}, {result['bytes']:,} bytes")
    source.unlink()
    return result


def save_responsive_banner(source_name: str, stem: str, quality: int) -> list[dict[str, int | str]]:
    source = SOURCE / source_name
    if not source.is_file():
        raise FileNotFoundError(f"Official banner missing: {source}")

    results = []
    with Image.open(source) as opened:
        original = ImageOps.exif_transpose(opened).convert("RGB")
        original_width, original_height = original.size
        for width in RESPONSIVE_WIDTHS:
            if original_width <= width and width != RESPONSIVE_WIDTHS[-1]:
                continue
            height = round(original_height * min(width, original_width) / original_width)
            image = original.resize((min(width, original_width), height), Image.Resampling.LANCZOS)
            target = TARGET / f"{stem}-{min(width, original_width)}.webp"
            image.save(target, "WEBP", quality=quality, method=6)
            results.append({
                "file": target.relative_to(ROOT).as_posix(),
                "width": image.width,
                "height": image.height,
                "bytes": target.stat().st_size,
            })
            print(f"BANNER {target.name}: {image.width}x{image.height}, {target.stat().st_size:,} bytes")

        # Keep a canonical 1440-wide filename for browsers without srcset support.
        canonical = TARGET / f"{stem}-1440.webp"
        if not canonical.exists():
            fallback = TARGET / f"{stem}-{min(1440, original_width)}.webp"
            shutil.copy2(fallback, canonical)

    source.unlink()
    return results


def save_social_preview() -> dict[str, int | str]:
    source = SOURCE / "vergleich-social.jpeg"
    target = TARGET / "vergleich-social.jpeg"
    if not source.is_file():
        raise FileNotFoundError(f"Official social banner missing: {source}")
    with Image.open(source) as opened:
        image = ImageOps.exif_transpose(opened).convert("RGB")
        if image.width > 1440:
            height = round(image.height * 1440 / image.width)
            image = image.resize((1440, height), Image.Resampling.LANCZOS)
        image.save(target, "JPEG", quality=84, optimize=True, progressive=True, subsampling=1)
    result = {"file": target.relative_to(ROOT).as_posix(), "width": image.width,
              "height": image.height, "bytes": target.stat().st_size}
    print(f"SOCIAL {target.name}: {image.width}x{image.height}, {target.stat().st_size:,} bytes")
    source.unlink()
    return result


def build_brand_markup() -> None:
    brand = (
        '<a class="brand brand-mark" href="/" aria-label="PUCHA|DEV Vergleich">'
        '<img class="brand-logo" src="/assets/brand/vergleich-logo-schrift.webp" '
        'alt="PUCHA|DEV Vergleich" width="68" height="68" fetchpriority="high" decoding="async"></a>'
    )
    footer_logo = (
        '<div class="footer-brand"><img class="footer-brand-logo" '
        'src="/assets/brand/vergleich-logo-schrift.webp" alt="PUCHA|DEV Vergleich" '
        'width="220" height="90" loading="lazy" decoding="async"></div>'
    )

    def picture(stem: str, alt: str, loading: str, priority: str = "") -> str:
        source_set = ", ".join(
            f"/assets/brand/{stem}-{width}.webp {width}w"
            for width in RESPONSIVE_WIDTHS
        )
        return (
            f'<picture><source type="image/webp" srcset="{source_set}" '
            'sizes="(max-width: 760px) calc(100vw - 38px), min(1120px, calc(100vw - 48px))">'
            f'<img src="/assets/brand/{stem}-1440.webp" alt="{alt}" '
            f'width="1440" height="720" loading="{loading}" decoding="async" {priority}></picture>'
        )

    banner = (
        '<figure class="brand-banner">'
        + picture("vergleich-banner", "Offizielles Markenbanner von PUCHA|DEV Vergleich", "eager", 'fetchpriority="high"')
        + '<figcaption>PUCHA|DEV VERGLEICH · INTERNET · MOBILFUNK · ENERGIE · SERVICES</figcaption>'
        + '</figure>'
    )
    contact_section = (
        '<section class="brand-contact wrap" aria-label="Kontakt zu PUCHA|DEV Vergleich">'
        '<div class="brand-contact-copy"><p class="eyebrow">KONTAKT / PUCHA|DEV</p>'
        '<h2>Fragen zum <em>Vergleichsportal?</em></h2>'
        '<p>Kontakt zum Betreiber David Puchalla:</p>'
        '<p><a href="mailto:contact@puchalla.email">contact@puchalla.email</a><br>'
        '<a href="tel:+4923716589717">+49 23 71 / 65 89 717</a></p></div>'
        '<div class="contact-banner">'
        + picture("vergleich-contact-banner", "PUCHA|DEV Vergleich Kontaktbanner mit Kontaktdaten", "lazy")
        + '</div></section>'
    )

    pages = sorted(
        path for path in ROOT.rglob("*.html")
        if ".git" not in path.parts and "node_modules" not in path.parts and "assets" not in path.parts
    )
    for page in pages:
        content = page.read_text(encoding="utf-8")
        content = re.sub(
            r'<a class="brand" href="/">[\s\S]*?</a>',
            lambda _match: brand,
            content,
            count=1,
        )
        if 'property="og:image"' not in content and page.name != "404.html":
            social = (
                '<meta property="og:image" content="https://vergleich.pucha.dev/assets/brand/vergleich-social.jpeg">'
                '<meta property="og:image:alt" content="PUCHA|DEV Vergleich Markenbanner">'
                '<meta name="twitter:card" content="summary_large_image">'
                '<meta name="twitter:image" content="https://vergleich.pucha.dev/assets/brand/vergleich-social.jpeg">'
            )
            og_url = re.compile(r'<meta property="og:url" content="[^"]*">')
            if og_url.search(content):
                content = og_url.sub(lambda match: match.group(0) + social, content, count=1)
            else:
                content = content.replace("</head>", social + "</head>", 1)

        if page == ROOT / "index.html":
            if 'class="brand-banner"' not in content:
                strip = re.compile(r'<div class="strip">[\s\S]*?</div>')
                content = strip.sub(lambda match: match.group(0) + banner, content, count=1)
            if 'class="brand-contact"' not in content:
                content = content.replace("</main>", contact_section + "</main>", 1)

        if 'class="footer-brand"' not in content:
            content = content.replace('<div class="links">', footer_logo + '<div class="links">', 1)

        page.write_text(content, encoding="utf-8")


def main() -> None:
    TARGET.mkdir(parents=True, exist_ok=True)
    stats: list[dict[str, int | str]] = []
    for source_name, target_name, max_width in LOGOS:
        stats.append(save_logo(source_name, target_name, max_width))
    for source_name, stem, quality in BANNERS:
        stats.extend(save_responsive_banner(source_name, stem, quality))
    stats.append(save_social_preview())

    mark_source = SOURCE / "pucha-dev-mark.svg"
    if not mark_source.is_file():
        raise FileNotFoundError(f"Official favicon mark missing: {mark_source}")
    shutil.copy2(mark_source, ROOT / "favicon.svg")
    mark_source.unlink()
    SOURCE.rmdir()

    build_brand_markup()
    (TARGET / "optimization-report.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Optimized {len(stats)} image variants and applied responsive markup.")


if __name__ == "__main__":
    main()
