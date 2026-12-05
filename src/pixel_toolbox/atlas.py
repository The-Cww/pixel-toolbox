from __future__ import annotations

import json
from pathlib import Path

from PIL import Image


def build_atlas(frames: list[Path], out_png: Path, cols: int | None = None) -> dict:
    """把同尺寸的帧按网格拼成一张图，返回可写成 JSON 的字典"""
    if not frames:
        raise ValueError("目录里没有 png 文件")
    ims = [Image.open(p).convert("RGBA") for p in frames]
    w, h = ims[0].size
    if any(im.size != (w, h) for im in ims):
        raise ValueError("帧尺寸不统一，先用 slice_trim 统一裁边")
    n = len(ims)
    cols = cols or (min(n, 8))
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * w, rows * h), (0, 0, 0, 0))
    meta = {"image": out_png.name, "size": {"w": cols * w, "h": rows * h}, "frames": {}}
    for i, (p, im) in enumerate(zip(frames, ims)):
        x, y = (i % cols) * w, (i // cols) * h
        sheet.paste(im, (x, y))
        meta["frames"][p.stem] = {"x": x, "y": y, "w": w, "h": h}
    out_png.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_png)
    out_png.with_suffix(".json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return meta
