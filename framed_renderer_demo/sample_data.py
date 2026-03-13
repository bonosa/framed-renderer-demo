from __future__ import annotations

import csv
from pathlib import Path

from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parent.parent / "demo_assets"
ART = BASE / "artwork"
FRAMES = BASE / "frames"
OUT = BASE / "output"


def make_dirs() -> None:
    for path in [ART, FRAMES, OUT]:
        path.mkdir(parents=True, exist_ok=True)


def create_artwork() -> None:
    for idx, color in enumerate([(196, 80, 72), (73, 115, 171), (136, 166, 96)], start=1):
        image = Image.new("RGB", (900, 700), color)
        draw = ImageDraw.Draw(image)
        draw.rectangle((80, 80, 820, 620), outline=(255, 255, 255), width=10)
        draw.text((100, 100), f"Sample Artwork {idx}", fill=(255, 255, 255))
        image.save(ART / f"art_{idx}.jpg", quality=92)


def create_frames() -> None:
    configs = {
        "black": (35, 35, 35, 255),
        "oak": (132, 102, 66, 255),
        "white": (238, 238, 235, 255),
    }
    for name, rgba in configs.items():
        img = Image.new("RGBA", (1100, 900), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.rectangle((0, 0, 1099, 899), outline=rgba, width=70)
        img.save(FRAMES / f"frame_{name}.png")


def create_csv() -> None:
    csv_path = BASE / "render_jobs.csv"
    rows = [
        ["art_1.jpg", "black", "catalog_black_01", 55, 28, 90],
        ["art_2.jpg", "oak", "catalog_oak_02", 70, 18, 105],
        ["art_3.jpg", "white", "catalog_white_03", 60, 24, 75],
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["artwork_file", "frame_color", "output_name", "frame_width", "mat_size", "shadow_strength"])
        writer.writerows(rows)


if __name__ == "__main__":
    make_dirs()
    create_artwork()
    create_frames()
    create_csv()
    print(f"Sample data created under: {BASE}")
