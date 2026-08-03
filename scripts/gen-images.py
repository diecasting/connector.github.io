#!/usr/bin/env python3
"""
gen-images.py — Generate SEO-friendly WebP placeholder imagery for
Connector Industrial.

These are clean, on-brand geometric placeholders (not photography). Replace
them with real product photos using the SAME filenames and the site markup /
alt text keeps working.

Run: python scripts/gen-images.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "images"
OUT.mkdir(parents=True, exist_ok=True)

# Brand palette (industrial navy / steel / safety amber)
NAVY = (14, 30, 48)
STEEL = (42, 66, 92)
LIGHT = (232, 238, 245)
AMBER = (240, 168, 48)
GREY = (120, 138, 158)


def font(size):
    for name in ("segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def connector_face(d, cx, cy, r, pins, ring=AMBER):
    """Draw a stylised circular connector front face."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=STEEL, outline=ring, width=max(2, r // 18))
    d.ellipse([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78],
              fill=NAVY, outline=GREY, width=max(1, r // 30))
    # knurling ticks
    import math
    for i in range(24):
        a = math.radians(i * 15)
        x1 = cx + math.cos(a) * r * 0.88
        y1 = cy + math.sin(a) * r * 0.88
        x2 = cx + math.cos(a) * r * 0.99
        y2 = cy + math.sin(a) * r * 0.99
        d.line([x1, y1, x2, y2], fill=GREY, width=max(1, r // 40))
    # pins
    pr = r * 0.10
    if pins == 1:
        pts = [(cx, cy)]
    else:
        pts = []
        rr = r * 0.42
        for i in range(pins):
            a = math.radians(-90 + i * (360 / pins))
            pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    for (px, py) in pts:
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=AMBER, outline=LIGHT, width=1)


def make(filename, title, subtitle, pins=6, w=1200, h=675):
    img = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(img)
    # diagonal steel band
    d.polygon([(0, h), (w * 0.62, h), (w * 0.42, 0), (0, 0)], fill=(18, 38, 60))
    # accent bar
    d.rectangle([0, h - 12, w, h], fill=AMBER)

    connector_face(d, int(w * 0.76), int(h * 0.48), int(min(w, h) * 0.28), pins)

    d.text((60, int(h * 0.30)), title, font=font(46), fill=LIGHT)
    d.text((60, int(h * 0.30) + 62), subtitle, font=font(26), fill=GREY)
    d.text((60, h - 78), "CONNECTOR INDUSTRIAL", font=font(22), fill=AMBER)

    path = OUT / filename
    img.save(path, "WEBP", quality=82, method=6)
    return path


IMAGES = [
    ("connector-industrial-logo.webp", "Connector Industrial", "Waterproof Connection Solutions", 4, 600, 600),
    ("waterproof-panel-mount-connector-hero.webp", "Waterproof Panel Mount", "IP67 / IP68 Panel Connectors", 6, 1200, 675),
    ("industrial-connector-kits-hero.webp", "Industrial Connector Kits", "Mating Pairs + Glands + Seals", 8, 1200, 675),
    ("waterproof-circular-connector-m12.webp", "M12 Circular Connector", "Threaded Coupling, IP68", 5, 1200, 675),
    ("panel-mount-connector-assembly.webp", "Panel Mount Assembly", "O-Ring Front Sealing", 4, 1200, 675),
    ("custom-industrial-connector-solutions.webp", "Custom Connectors", "Built to Your Drawing", 7, 1200, 675),
    ("ip67-waterproof-connector.webp", "IP67 Connectors", "Dust-Tight, 1m / 30min", 6, 1200, 675),
    ("ip68-waterproof-connector.webp", "IP68 Connectors", "Continuous Submersion", 3, 1200, 675),
    ("connector-assembly-services.webp", "Assembly Services", "Overmoulding + Hipot Test", 9, 1200, 675),
    ("connector-factory-assembly-line.webp", "Manufacturing", "Automated Assembly Cells", 12, 1200, 675),
    ("waterproof-connector-product-range.webp", "Product Range", "M8 / M12 / M16 / M19 / M25", 10, 1200, 675),
    ("connector-quality-control-testing.webp", "Quality Control", "100% Electrical Testing", 6, 1200, 675),
]

for name, title, sub, pins, w, h in IMAGES:
    p = make(name, title, sub, pins, w, h)
    print(f"  {p.name}  ({p.stat().st_size // 1024} KB)")

print(f"\nGenerated {len(IMAGES)} WebP images in static/images/")
