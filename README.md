# Framed Renderer Demo

A small Python desktop/batch rendering example showing the core patterns used in internal artwork framing pipelines:

- CSV-driven batch processing
- Pillow compositing
- structured asset loading
- deterministic JPG export
- simple Tkinter desktop UI
- logging and per-row validation

## What it demonstrates

This is a portfolio/demo project meant to show:

1. batch ingestion from CSV
2. artwork loading from a folder
3. frame asset loading from a structured library
4. compositing with configurable margins / reveals / shadows
5. output export to JPG
6. a minimal desktop operator interface

## Structure

```text
framed_renderer_demo/
  app.py
  renderer.py
  models.py
  sample_data.py
```

## Run locally

```bash
pip install -r requirements.txt
python framed_renderer_demo/sample_data.py
python framed_renderer_demo/app.py
```

This will generate sample assets under `demo_assets/` and let you run the batch renderer from the UI.

## CSV schema

Expected columns:

- `artwork_file`
- `frame_color`
- `output_name`
- `frame_width`
- `mat_size`
- `shadow_strength`

## Notes

This is intentionally lightweight, but the architecture is organized the same way I’d structure a larger production tool:

- data validation separated from render logic
- compositing isolated in a render engine
- UI isolated from rendering core
- batch processing with logging and failure isolation
