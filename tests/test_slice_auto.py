import pytest
from PIL import Image

from pixel_toolbox.slice import content_box, slice_trim


def test_content_box_square():
    im = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
    for y in range(15, 25):
        for x in range(15, 25):
            im.putpixel((x, y), (255, 0, 0, 255))
    assert content_box(im) == (15, 15, 25, 25)


def test_content_box_transparent_returns_none():
    im = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
    assert content_box(im) is None


def test_trim_all_transparent_returns_empty(tmp_path):
    src = tmp_path / "blank.png"
    Image.new("RGBA", (72, 48), (0, 0, 0, 0)).save(src)
    assert slice_trim(src, 36, 48, tmp_path / "out") == []


def test_trim_invalid_cell_raises(tmp_path):
    src = tmp_path / "any.png"
    Image.new("RGBA", (72, 48), (255, 255, 255, 255)).save(src)
    with pytest.raises(ValueError):
        slice_trim(src, 0, 48, tmp_path / "out")


def test_trim_row_major_order(sheet2x2, tmp_path):
    """2×2 图集：帧顺序必须是行优先（红绿蓝黄）"""
    src, colors = sheet2x2
    paths = slice_trim(src, 36, 48, tmp_path / "out")
    got = [Image.open(p).convert("RGBA").getpixel((3, 3)) for p in paths]
    assert got == colors

    paths = slice_trim(src, 36, 48, tmp_path / "out")
    got = [Image.open(p).convert("RGBA").getpixel((3, 3)) for p in paths]
    assert got == colors


def test_trim_rgb_sheet_without_alpha(tmp_path):
    """没有 alpha 通道的图集也要能切"""
    src = tmp_path / "rgb.png"
    im = Image.new("RGB", (72, 48), (200, 200, 200))
    for y in range(10, 30):
        for x in range(10, 30):
            im.putpixel((x, y), (255, 0, 0))
    im.save(src)

    paths = slice_trim(src, 36, 48, tmp_path / "out")
    assert len(paths) == 2


@pytest.mark.parametrize("cell_w,cell_h", [(0, 48), (36, 0), (-1, 48), (36, 100)])
def test_bad_cell_size_raises(tmp_path, cell_w, cell_h):
    src = tmp_path / "any.png"
    Image.new("RGBA", (72, 48), (255, 255, 255, 255)).save(src)
    with pytest.raises(ValueError):
        slice_trim(src, cell_w, cell_h, tmp_path / "out")
