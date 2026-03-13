from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RenderSpec:
    artwork_file: str
    frame_color: str
    output_name: str
    frame_width: int
    mat_size: int
    shadow_strength: int

    @property
    def output_filename(self) -> str:
        return f"{self.output_name}.jpg"


@dataclass(frozen=True)
class BatchPaths:
    csv_file: Path
    artwork_dir: Path
    asset_dir: Path
    output_dir: Path
