#!/usr/bin/env python3
"""Optimize and apply official PUCHA|DEV Vergleich artwork at Pages build time."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "brand-source"
TARGET = ROOT / "assets" / "brand"

ASSETS = (
    ("vergleich-logo-quer.png", "vergleich-logo-quer.webp", 720, 88),
    ("vergleich-logo-schrift.png", "vergleich-logo-schrift.webp", 720, 88),
    ("vergleich-banner.jpeg", "vergleich-banner.webp", 1920, 84),
    ("vergleich-contact-banner.jpeg", "vergleich-contact-banner.webp", 1920, 84),
)

def optimize_image(source_name: str, target_name: str, max_dimension: int, quality: int) -> tuple[int, int]:
    source = SOURCE / source_name
    target = TARGET / target_name
    if not source.is_file():
        raise FileNotFoundError(f"Official brand asset missing: {source}")
    with Image.open(source) as opened:
        image = ImageOps.exif_transpose(opened)
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "A" in image.getbands() else "RGB")
        image.thumbnail((max_dimension, max_dimension), Image.Resampling.LANCZOS)
        image.save(target, "WEBP", quality=quality, method=6)
        return image.size

def apply_page_branding() -> None:
    brand = (
        '<a class="brand brand-mark" href="/" aria-label="PUCHA|DEV Vergleich">'
        '<img class="brand-logo" src="/assets/brand/vergleich-logo-quer.webp" '
        'alt="" width="56" height="56">'
        '<span class="brand-name">PUCHA|DEV<small>VERGLEICH</small></span></a>'
    )
    footer_logo = (
        '<div class="footer-brand"><img class="footer-brand-logo" '
        'src="/assets/brand/vergleich-logo-schrift.webp" alt="PUCHA|DEV Vergleich" '
        'width="92" height="92" loading="lazy" decoding="async"></div>'
    )

    banner_path = TARGET / "vergleich-banner.webp"
    contact_path = TARGET / "vergleich-contact-banner.webp"
    with Image.open(banner_path) as image:
        banner_width, banner_height = image.size
    with Image.open(contact_path) as image:
        contact_width, contact_height = image.size

    banner = (
        '<figure class="brand-banner">'
        f'<img src="/assets/brand/vergleich-banner.webp" alt="Offizielles Markenbanner von PUCHA|DEV Vergleich" '
        f'width="{banner_width}" height="{banner_height}" fetchpriority="high" decoding="async">'
        '<figcaption>PUCHA|DEV VERGLEICH · INTERNET · MOBILFUNK · ENERGIE · SERVICES</figcaption>'
        '</figure>'
    )
    contact_section = (
        '<section class="brand-contact wrap" aria-label="Kontakt zu PUCHA|DEV Vergleich">'
        '<div class="brand-contact-copy"><p class="eyebrow">KONTAKT / PUCHA|DEV</p>'
        '<h2>Fragen zum <em>Vergleichsportal?</em></h2>'
        '<p>Kontakt zum Betreiber David Puchalla:</p>'
        '<p><a href="mailto:contact@puchalla.email">contact@puchalla.email</a><br>'
        '<a href="tel:+4923716589717">+49 23 71 / 65 89 717</a></p></div>'
        f'<img class="contact-banner" src="/assets/brand/vergleich-contact-banner.webp" '
        'alt="PUCHA|DEV Vergleich Kontaktbanner mit Kontaktdaten" '
        f'width="{contact_width}" height="{contact_height}" loading="lazy" decoding="async">'
        '</section>'
    )

    pages = sorted(
        p for p in ROOT.rglob("*.html")
        if ".git" not in p.parts and "node_modules" not in p.parts and "assets" not in p.parts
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
                content = og_url.sub(lambda m: m.group(0) + social, content, count=1)
            else:
                content = content.replace("</head>", social + "</head>", 1)

        if page == ROOT / "index.html":
            if 'class="brand-banner"' not in content:
                strip = re.compile(r'<div class="strip">[\s\S]*?</div>')
                content = strip.sub(lambda m: m.group(0) + banner, content, count=1)
            if 'class="brand-contact"' not in content:
                content = content.replace("</main>", contact_section + "</main>", 1)

        if 'class="footer-brand"' not in content:
            content = content.replace('<div class="links">', footer_logo + '<div class="links">', 1)

        page.write_text(content, encoding="utf-8")

def main() -> None:
    TARGET.mkdir(parents=True, exist_ok=True)
    for source_name, target_name, max_dimension, quality in ASSETS:
        dims = optimize_image(source_name, target_name, max_dimension, quality)
        print(f"Generated assets/brand/{target_name} ({dims[0]}x{dims[1]})")
        (SOURCE / source_name).unlink()

    social_source = SOURCE / "vergleich-social.jpeg"
    social_target = TARGET / "vergleich-social.jpeg"
    if not social_source.is_file():
        raise FileNotFoundError(f"Official social banner missing: {social_source}")
    shutil.copy2(social_source, social_target)
    social_source.unlink()

    mark_source = SOURCE / "pucha-dev-mark.svg"
    if not mark_source.is_file():
        raise FileNotFoundError(f"Official favicon mark missing: {mark_source}")
    shutil.copy2(mark_source, ROOT / "favicon.svg")
    mark_source.unlink()
    SOURCE.rmdir()
    apply_page_branding()

if __name__ == "__main__":
    main()
