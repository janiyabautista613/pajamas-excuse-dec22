"""Render screenshots/preview.png: the excuse as a cozy pajama-day card."""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINE = open(os.path.join(ROOT, "line.txt"), encoding="utf-8").read().strip()

W, H = 1400, 900
BG = (24, 27, 58)          # deep night navy
CARD = (255, 248, 235)     # warm cream
INK = (38, 34, 64)
ACCENT = (232, 116, 97)    # coral
MUTED = (110, 104, 140)
STRIPE = (255, 205, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # scattered stars / moon
    stars = [(90, 80), (240, 150), (1210, 90), (1310, 220), (150, 760),
             (1260, 790), (420, 70), (980, 60), (70, 430), (1330, 480)]
    for x, y in stars:
        draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 226, 160))
    draw.ellipse([1180, 70, 1290, 180], fill=(255, 226, 160))
    draw.ellipse([1215, 55, 1315, 165], fill=BG)

    # card with pajama stripes along the top
    draw.rounded_rectangle([110, 150, W - 110, H - 130], radius=36, fill=CARD)
    for i, x in enumerate(range(150, W - 150, 56)):
        color = ACCENT if i % 2 == 0 else STRIPE
        draw.rounded_rectangle([x, 182, x + 30, 214], radius=10, fill=color)

    draw.text((W // 2, 285), "THE FUNNIEST ONE-LINE EXCUSE FOR",
              font=font(SANS_BOLD, 34), fill=MUTED, anchor="mm")
    draw.text((W // 2, 335), "WEARING PAJAMAS ALL DAY",
              font=font(SANS_BOLD, 34), fill=MUTED, anchor="mm")

    y = 425
    for chunk in textwrap.wrap(LINE, width=38):
        draw.text((W // 2, y), chunk, font=font(SERIF, 52),
                  fill=INK, anchor="mm")
        y += 74

    draw.line([W // 2 - 90, y + 18, W // 2 + 90, y + 18],
              fill=ACCENT, width=5)
    draw.text((W // 2, y + 66),
              f"one line  ·  {len(LINE)} characters  ·  noon to dinner, no costume change",
              font=font(SANS, 27), fill=MUTED, anchor="mm")

    out = os.path.join(ROOT, "screenshots", "preview.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "PNG")
    print(out)


if __name__ == "__main__":
    main()
