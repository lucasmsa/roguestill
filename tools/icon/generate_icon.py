#!/usr/bin/env python3
"""App icon: an emoji on a dark tile with a warm glow and a brown frame.
Usage: generate_icon.py <emoji> <out.png> [size]"""
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

EMOJI_FONT = "/System/Library/Fonts/Apple Color Emoji.ttc"
GROUND = (14, 12, 20)
FRAME = (92, 59, 46)
AMBER = (255, 166, 61)


def emoji_image(emoji, box):
    font = ImageFont.truetype(EMOJI_FONT, 160)
    canvas = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    ImageDraw.Draw(canvas).text((100, 100), emoji, font=font, anchor="mm", embedded_color=True)
    glyph = canvas.crop(canvas.getbbox())
    scale = box / max(glyph.size)
    return glyph.resize((round(glyph.width * scale), round(glyph.height * scale)), Image.LANCZOS)


def render(emoji, size):
    tile = Image.new("RGBA", (size, size), GROUND + (255,))
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([size * 0.18, size * 0.18, size * 0.82, size * 0.82], fill=AMBER + (110,))
    tile = Image.alpha_composite(tile, glow.filter(ImageFilter.GaussianBlur(size * 0.09)))
    glyph = emoji_image(emoji, int(size * 0.56))
    tile.alpha_composite(glyph, ((size - glyph.width) // 2, (size - glyph.height) // 2))
    radius = int(size * 0.225)
    frame = max(4, size // 48)
    alpha = Image.new("L", (size, size), 0)
    ImageDraw.Draw(alpha).rounded_rectangle([0, 0, size - 1, size - 1], radius, fill=255)
    border = alpha.copy()
    ImageDraw.Draw(border).rounded_rectangle([frame, frame, size - 1 - frame, size - 1 - frame], radius - frame, fill=0)
    tile = Image.composite(Image.new("RGBA", (size, size), FRAME + (255,)), tile, border)
    tile.putalpha(alpha)
    return tile


if __name__ == "__main__":
    render(sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 1024).save(sys.argv[2])
