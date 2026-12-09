#!/usr/bin/env python3
"""Render the site's branded OG image and app icons. No photos."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
NAVY = (11, 27, 51, 255)
ORANGE = (249, 115, 22, 255)
WHITE = (255, 255, 255, 255)
PALE = (191, 219, 254, 255)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(FONT if bold else FONT_REG, size)


def snowflake(draw, cx, cy, r, color, width):
    tips = []
    for i in range(6):
        ang = i * 3.14159265 / 3 - 3.14159265 / 2
        import math
        tips.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    for x, y in tips:
        draw.line((cx, cy, x, y), fill=color, width=width)
    branch = r * 0.38
    for x, y in tips:
        mx, my = (cx + x) / 2, (cy + y) / 2
        dx, dy = x - cx, y - cy
        length = (dx * dx + dy * dy) ** 0.5 or 1
        px, py = -dy / length, dx / length
        draw.line((mx - px * branch, my - py * branch, mx + px * branch, my + py * branch), fill=color, width=max(1, width - 1))


def icon(size, radius_ratio=0.22):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    radius = int(size * radius_ratio)
    draw.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=NAVY)
    snowflake(draw, size * 0.5, size * 0.40, size * 0.28, WHITE, max(2, size // 18))
    bar_h = max(4, int(size * 0.14))
    margin = int(size * 0.14)
    top = int(size * 0.72)
    draw.rounded_rectangle((margin, top, size - margin, top + bar_h), radius=max(2, size // 24), fill=ORANGE)
    return img


def og():
    w, h = 1200, 630
    img = Image.new("RGBA", (w, h), NAVY)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 18, h), fill=ORANGE)
    draw.rectangle((0, h - 16, w, h), fill=ORANGE)
    snowflake(draw, 210, 300, 120, WHITE, 10)
    draw.rounded_rectangle((120, 450, 300, 492), radius=8, fill=ORANGE)
    title = "Seasonal Snow\nContract Pricer"
    draw.multiline_text((390, 150), title, font=font(78), fill=WHITE, spacing=8)
    draw.text((390, 360), "30 winters of NOAA station data", font=font(36), fill=PALE)
    draw.text((390, 430), "Price a seasonal snow contract from local storm counts.", font=font(28, bold=False), fill=WHITE)
    draw.text((392, 520), "Historical guidance, not a guarantee.", font=font(24, bold=False), fill=PALE)
    return img.convert("RGB")


def main():
    ASSETS.mkdir(exist_ok=True)
    og().save(ASSETS / "og.png", "PNG", optimize=True)
    icon(32, 0.22).convert("RGB").save(ASSETS / "favicon-32.png", "PNG", optimize=True)
    icon(180, 0.22).convert("RGB").save(ASSETS / "apple-touch-icon.png", "PNG", optimize=True)
    icon(192, 0.22).convert("RGB").save(ASSETS / "icon-192.png", "PNG", optimize=True)
    icon(512, 0.22).convert("RGB").save(ASSETS / "icon-512.png", "PNG", optimize=True)
    for name in ("og.png", "favicon-32.png", "apple-touch-icon.png", "icon-192.png", "icon-512.png"):
        im = Image.open(ASSETS / name)
        print(f"{name}: {im.size[0]}x{im.size[1]} {im.mode}")


if __name__ == "__main__":
    main()
