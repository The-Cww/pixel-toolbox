import json

import pytest
from PIL import Image

from pixel_toolbox.atlas import build_atlas


def _png(path, size, color):
    """造一张纯色png图片，返回路径"""
    Image.new("RGBA", size, color).save(path)
    return path


def test_atlas_two_frames(tmp_path):
    frames = [
        _png(tmp_path / "1.png", (36, 48), (255, 0, 0, 255)),
        _png(tmp_path / "2.png", (36, 48), (0, 255, 0, 255)),
    ]
    out = tmp_path / "atlas.png"

    meta = build_atlas(frames, out)

    assert out.exists()
    assert Image.open(out).size == (72, 48)
    assert len(meta["frames"]) == 2
    assert meta["frames"]["1"]["x"] == 0
    assert meta["frames"]["2"]["x"] == 36

    data = json.loads((tmp_path / "atlas.json").read_text(encoding="utf-8"))
    assert data["size"] == {"w": 72, "h": 48}


@pytest.mark.parametrize("second_size", [(36, 50), (37, 48), (10, 10)])
def test_atlas_rejects_mixed_size(tmp_path, second_size):
    frames = [
        _png(tmp_path / "a.png", (36, 48), (255, 0, 0, 255)),
        _png(tmp_path / "b.png", second_size, (0, 0, 255, 255)),
    ]
    with pytest.raises(ValueError):
        build_atlas(frames, tmp_path / "atlas.png")
