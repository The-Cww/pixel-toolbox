from pathlib import Path

from PIL import Image


def slice_grid(
    sheet: Path, cell_w: int, cell_h: int, out_dir: Path, prefix: str = "frame"
) -> list[Path]:
    """把横排图按格子切开，返回切出来的文件路径列表

    cell 尺寸不能整除图集宽高时，右侧/底部不足一格的像素会被丢弃
    """
    if cell_w <= 0 or cell_h <= 0:
        raise ValueError("格子规格错误")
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


def content_box(im: Image.Image) -> tuple[int, int, int, int] | None:
    """返回非透明的外框(left,upper,right,lower);全透明返回None"""
    a = im.getchannel("A")
    box = a.getbbox()
    return box


def slice_trim(
    sheet: Path, cell_w: int, cell_h: int, out_dir: Path, prefix: str = "frame"
) -> list[Path]:
    """按格子切，再根据所有格子的公外框去掉透明边"""
    if cell_w <= 0 or cell_h <= 0:
        raise ValueError("格子规格不正确")

    with Image.open(sheet) as src:
        im = src.convert("RGBA")
        cols = im.width // cell_w
        rows = im.height // cell_h

        if cols == 0 or rows == 0:
            raise ValueError(f"图 {im.size} 比格子的宽 {cell_w} 或高 {cell_h} 还小")

        cells = [
            im.crop((c * cell_w, r * cell_h, (c + 1) * cell_w, (r + 1) * cell_h))
            for r in range(rows)
            for c in range(cols)
        ]
        boxes = [b for b in (content_box(c) for c in cells) if b]
        if not boxes:
            return []
        box = (
            min(b[0] for b in boxes),
            min(b[1] for b in boxes),
            max(b[2] for b in boxes),
            max(b[3] for b in boxes),
        )
        out_dir.mkdir(parents=True, exist_ok=True)
        paths: list[Path] = []
        for i, cell in enumerate(cells):
            p = out_dir / f"{prefix}_{i:02d}.png"
            cell.crop(box).save(p)
            paths.append(p)
        return paths
