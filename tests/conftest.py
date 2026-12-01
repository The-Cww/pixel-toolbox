import pytest
from PIL import Image


@pytest.fixture
def sheet2x2(tmp_path):
    """2×2图集：红 / 绿 / 蓝 / 黄 四块，每块 36×48"""
    colors = [(255, 0, 0, 255), (0, 255, 0, 255), (0, 0, 255, 255), (255, 255, 0, 0)]
    im = Image.new("RGBA", (72, 96), (0, 0, 0, 0))
    for i, color in enumerate(colors):
        row, col = divmod(i, 2)
        for y in range(12, 36):
            for x in range(12, 36):
                im.putpixel((col * 36 + x, row * 48 + y), color)
    path = tmp_path / "order.png"
    im.save(path)
    return path, colors
