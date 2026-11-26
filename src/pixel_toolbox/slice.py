from pathlib import Path

from PIL import Image


def slice_grid(
    sheet: Path, cell_w: int, cell_h: int, out_dir: Path, prefix: str = "frame"
) -> list[Path]:
    """把横排图按格子切开，返回切出来的文件路径列表

    cell 尺寸不能整除图集宽高时，右侧/底部不足一格的像素会被丢弃
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    with Image.open(sheet) as im:
        cols = im.width // cell_w
        rows = im.height // cell_h
        for r in range(rows):
            for c in range(cols):
                i = r * cols + c
                box = (c * cell_w, r * cell_h, (c + 1) * cell_w, (r + 1) * cell_h)
                frame = im.crop(box)
                save_path = out_dir / f"{prefix}_{i:02d}.png"
                frame.save(save_path)
                paths.append(save_path)
    return paths
