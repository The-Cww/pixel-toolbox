from pathlib import Path

import pytest

from pixel_toolbox.palette import load_gpl,nearest

GPL = Path(__file__).parent / "fixtures" / "palette.gpl"


def test_load_count():
    assert len(load_gpl(GPL)) == 16


def test_first_last():
    p = load_gpl(GPL)
    assert p[0].hex == "#1a1c2c"
    assert p[-1].hex == "#333c57"


def test_nearest_known():
    assert nearest(load_gpl(GPL), (20, 30, 50)).hex == "#1a1c2c"


def test_nearest_returns_self():
    p = load_gpl(GPL)
    for c in p:
        assert nearest(p, (c.r, c.g, c.b)) == c      # 每个色都必须找到它自己


def test_empty_palette_raises():
    with pytest.raises(ValueError):
        nearest([], (1, 2, 3))


def test_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_gpl("D:/Work/pixel-art/这一看就不存在.gpl")