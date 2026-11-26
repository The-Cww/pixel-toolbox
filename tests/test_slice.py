from pathlib import Path

from PIL import Image

from pixel_toolbox.slice import slice_grid

FIXTURE = Path(__file__).parent / "fixtures" / "idle_sheet.png"


def test_slice_four_frames(tmp_path):
    paths = slice_grid(FIXTURE, 36, 48, tmp_path, prefix="idle")
    assert len(paths) == 4
    assert [p.name for p in paths] == [f"idle_{i:02d}.png" for i in range(4)]
    assert all(Image.open(p).size == (36, 48) for p in paths)


def test_cell_size_not_hardcoded(tmp_path):
    assert len(slice_grid(FIXTURE, 72, 48, tmp_path)) == 2


def test_first_frame_pixels_match(tmp_path):
    paths = slice_grid(FIXTURE, 36, 48, tmp_path)
    with Image.open(FIXTURE) as src:
        expected = src.crop((0, 0, 36, 48)).tobytes()
    with Image.open(paths[0]) as got:
        assert got.tobytes() == expected
