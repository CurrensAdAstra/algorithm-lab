#!/usr/bin/env python3
"""Render the example traces in data/chapters as portable PNG illustrations."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WIDTH = 760
TOP = 60
HEIGHT_PER_STAGE = 82
PANELS = ("#E9F0F9", "#EBF2EE", "#E9F6F3", "#F5EFE4", "#F3E9EE")
INK = "#173B45"


def trace_image(stages, font_path):
    image = Image.new("RGB", (WIDTH, TOP + len(stages) * HEIGHT_PER_STAGE + 10), "#F5F8FA")
    draw = ImageDraw.Draw(image)
    title_font = ImageFont.truetype(font_path, 26)
    draw.text((28, 15), "예제 흐름", font=title_font, fill=INK)

    for index, stage in enumerate(stages):
        y = TOP + index * HEIGHT_PER_STAGE
        if index:
            draw.line((45, y - 15, 45, y + 5), fill="#43777F", width=3)
            draw.polygon([(38, y - 1), (52, y - 1), (45, y + 8)], fill="#43777F")

        draw.rounded_rectangle((77, y, WIDTH - 24, y + 63), radius=14, fill=PANELS[index])
        draw.ellipse((24, y + 10, 65, y + 51), fill="#1E5964")
        draw.text((45, y + 31), str(index + 1), anchor="mm", font=title_font, fill="white")
        size = 33
        font = ImageFont.truetype(font_path, size)
        while draw.textlength(stage, font=font) > WIDTH - 130:
            size -= 1
            font = ImageFont.truetype(font_path, size)
        draw.text((95, y + 31), stage, anchor="lm", font=font, fill=INK)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font", help="path to a Korean TrueType font, such as NanumGothic-Bold.ttf")
    args = parser.parse_args()
    for path in sorted((ROOT / "data" / "chapters").glob("ch*.json")):
        chapter = json.loads(path.read_text(encoding="utf-8"))
        destination = ROOT / "prototype" / "img" / "examples" / chapter["id"]
        destination.mkdir(parents=True, exist_ok=True)
        for number, step in enumerate(chapter["steps"], 1):
            stages = step["explanation"]["diagram"]
            trace_image(stages, args.font).save(destination / f"{number}.png", optimize=True)


if __name__ == "__main__":
    main()
