#!/usr/bin/env python3
"""Menu bar glyph: the emoji as a one-colour template image (light parts solid, dark details see-through).
Usage: menubar_glyph.py <emoji> <out_dir> -> out_dir/glyph@1x.png (18px), @2x (36px), @3x (54px)"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

EMOJI_FONT = "/System/Library/Fonts/Apple Color Emoji.ttc"


def glyph(emoji, px):
    canvas = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    ImageDraw.Draw(canvas).text((100, 100), emoji, font=ImageFont.truetype(EMOJI_FONT, 160), anchor="mm", embedded_color=True)
    art = canvas.crop(canvas.getbbox())
    scale = px / max(art.size)
    art = art.resize((max(1, round(art.width * scale)), max(1, round(art.height * scale))), Image.LANCZOS)
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    r, g, b, a = art.split()
    light = Image.merge("RGB", (r, g, b)).convert("L").point(lambda v: min(255, int(max(0, v - 40) * 2.2)))
    alpha = Image.composite(light, Image.new("L", art.size, 0), a).point(lambda v: 255 if v > 90 else int(v * 255 / 90))
    white = Image.new("RGBA", art.size, (255, 255, 255, 255))
    white.putalpha(alpha)
    out.alpha_composite(white, ((px - art.width) // 2, (px - art.height) // 2))
    return out


if __name__ == "__main__":
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for scale in (1, 2, 3):
        glyph(sys.argv[1], 18 * scale).save(out / f"glyph@{scale}x.png")
