from __future__ import annotations

import csv
import logging
from pathlib import Path
from typing import List, Tuple

from PIL import Image, ImageDraw, ImageFilter

from models import RenderSpec

LOGGER = logging.getLogger(__name__)


class RenderError(Exception):
    pass


REQUIRED_COLUMNS = {
    "artwork_file",
    "frame_color",
    "output_name",
    "frame_width",
    "mat_size",
    "shadow_strength",
}


def load_specs(csv_path: Path) -> List[RenderSpec]:
    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(set(reader.fieldnames)):
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            raise RenderError(f"CSV missing required columns: {sorted(missing)}")

        specs: List[RenderSpec] = []
        for row in reader:
            specs.append(
                RenderSpec(
                    artwork_file=row["artwork_file"].strip(),
                    frame_color=row["frame_color"].strip(),
                    output_name=row["output_name"].strip(),
                    frame_width=int(row["frame_width"]),
                    mat_size=int(row["mat_size"]),
                    shadow_strength=int(row["shadow_strength"]),
                )
            )
        return specs


def _load_frame_asset(asset_dir: Path, color_name: str) -> Image.Image:
    path = asset_dir / f"frame_{color_name}.png"
    if not path.exists():
        raise RenderError(f"Frame asset not found: {path}")
    return Image.open(path).convert("RGBA")


def _build_drop_shadow(size: Tuple[int, int], strength: int) -> Image.Image:
    shadow = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(shadow)
    inset = 10
    draw.rounded_rectangle(
        (inset, inset, size[0] - inset, size[1] - inset),
        radius=12,
        fill=(0, 0, 0, max(20, min(140, strength))),
    )
    return shadow.filter(ImageFilter.GaussianBlur(radius=10))


def render_one(spec: RenderSpec, artwork_dir: Path, asset_dir: Path, output_dir: Path) -> Path:
    artwork_path = artwork_dir / spec.artwork_file
    if not artwork_path.exists():
        raise RenderError(f"Artwork not found: {artwork_path}")

    artwork = Image.open(artwork_path).convert("RGB")
    frame = _load_frame_asset(asset_dir, spec.frame_color)

    max_side = 1200
    artwork.thumbnail((max_side, max_side))

    frame_w = spec.frame_width
    mat = spec.mat_size
    art_w, art_h = artwork.size

    canvas_w = art_w + 2 * (frame_w + mat) + 80
    canvas_h = art_h + 2 * (frame_w + mat) + 80

    base = Image.new("RGBA", (canvas_w, canvas_h), (245, 245, 242, 255))

    shadow = _build_drop_shadow((art_w + 2 * (frame_w + mat), art_h + 2 * (frame_w + mat)), spec.shadow_strength)
    base.alpha_composite(shadow, dest=(40, 46))

    mat_box = Image.new("RGBA", (art_w + 2 * mat, art_h + 2 * mat), (251, 248, 243, 255))
    base.alpha_composite(mat_box, dest=(40 + frame_w, 40 + frame_w))

    art_rgba = artwork.convert("RGBA")
    base.alpha_composite(art_rgba, dest=(40 + frame_w + mat, 40 + frame_w + mat))

    frame_resized = frame.resize((art_w + 2 * (frame_w + mat), art_h + 2 * (frame_w + mat)))
    base.alpha_composite(frame_resized, dest=(40, 40))

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / spec.output_filename
    base.convert("RGB").save(out_path, quality=92)
    return out_path


def run_batch(csv_path: Path, artwork_dir: Path, asset_dir: Path, output_dir: Path) -> List[Path]:
    specs = load_specs(csv_path)
    results: List[Path] = []

    for spec in specs:
        try:
            out = render_one(spec, artwork_dir, asset_dir, output_dir)
            results.append(out)
            LOGGER.info("Rendered %s", out.name)
        except Exception as exc:
            LOGGER.exception("Failed row for artwork=%s: %s", spec.artwork_file, exc)

    return results
