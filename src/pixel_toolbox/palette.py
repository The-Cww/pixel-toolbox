from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int
    name: str = ""

    @property
    def hex(self) -> str:
        """返回 '#1a1c2c' 类"""
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"

    def distance(self, other: Color) -> int:
        """到另一个颜色的距离的平方"""
        return (
            (self.r - other.r) ** 2 + (self.g - other.g) ** 2 + (self.b - other.b) ** 2
        )


def load_gpl(path: str | Path) -> list[Color]:
    """读gpl文件，返回颜色列表"""
    colors: list[Color] = []
    content = Path(path).read_text(encoding="utf-8").splitlines()
    for raw in content:
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        parts = raw.split()
        if len(parts) < 3:
            continue
        try:
            r, g, b = int(parts[0]), int(parts[1]), int(parts[2])
        except ValueError:
            continue
        colors.append(Color(r=r, g=g, b=b, name=" ".join(parts[3:])))
    return colors


def nearest(palette: list[Color], rgb: tuple[int, int, int]) -> Color:
    """在调色板里找最接近rgb的颜色"""
    if not palette:
        raise ValueError("调色板是空的")
    target = Color(*rgb)
    return min(palette, key=lambda c: c.distance(target))
