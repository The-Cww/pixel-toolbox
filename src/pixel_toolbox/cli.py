import logging
import sys
from pathlib import Path

from .palette import load_gpl, nearest

USAGE = """用法：
  pixel-toolbox palette show <文件.gpl>
  pixel-toolbox palette nearest <文件.gpl> R G B
  pixel-toolbox slice <图集.png> <格宽> <格高> <输出目录>
  pixel-toolbox atlas <帧目录> <输出.png>"""

log = logging.getLogger("pixel-toolbox")


def _swatch(c, use_color: bool) -> str:
    if use_color:
        # \x1b[48;2;R;G;Bm  = 背景刷成这个色；\x1b[0m = 立刻重置
        block = f"\x1b[48;2;{c.r};{c.g};{c.b}m    \x1b[0m"
        return f"{block} {c.hex} {c.name}"
    return f"{c.hex} {c.name}"


def _cmd_palette(rest: list[str]) -> int:
    use_color = sys.stdout.isatty() and not "plain"
    if rest[0] == "show":
        path = rest[1] if len(rest) > 1 else "tests/fixtures/palette.gpl"
        if not Path(path).exists():
            print(f"错误：文件不存在 {path}")
            return 1
        colors = load_gpl(path)
        print(f"{path}: {len(colors)} 色")
        for c in colors:
            print(_swatch(c, use_color))
        return 0

    if rest[0] == "nearest":
        path = rest[1]
        if not Path(path).exists():
            print(f"错误：文件不存在 {path}")
            return 1
        r, g, b = int(rest[2]), int(rest[3]), int(rest[4])
        hit = nearest(load_gpl(path), (r, g, b))
        print(f"#{r:02x}{g:02x}{b:02x} → {hit.hex} {hit.name}")
        return 0


def _cmd_slice(rest: list[str]) -> int:
    if len(rest) != 4:
        print(USAGE)
        return 1
    sheet, cw, ch, out_dir = rest[0], rest[1], rest[2], rest[3]
    from .slice import slice_grid

    paths = slice_grid(sheet, cw, ch, out_dir)
    log.info("切出 %d 帧 → %s", len(paths), out_dir)
    print(f"{sheet} → {len(paths)} 帧，输出到 {out_dir}")
    return 0


def _cmd_atlas(rest: list[str]) -> int:
    if len(rest) < 2 or len(rest) > 3:
        print(USAGE)
        return 1
    src = Path(rest[0])
    out_png = Path(rest[1])
    cols = int(rest[2]) if len(rest) > 2 else None
    frames = sorted(src.glob("*.png"))
    log.info("读到 %d 帧", len(frames))
    from .atlas import build_atlas

    meta = build_atlas(frames, out_png, cols)
    log.info("输出 %s 与 %s", out_png.name, out_png.with_suffix(".json").name)
    print(f"{len(meta['frames'])} 帧 → {meta['size']['w']}×{meta['size']['h']}")
    return 0


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    args = sys.argv[1:]

    if not args:
        print(USAGE)
        return 1

    cmd, rest = args[0], args[1:]
    handlers = {"palette": _cmd_palette, "slice": _cmd_slice, "atlas": _cmd_atlas}
    fn = handlers.get(cmd)
    if fn is None:
        print(f"未知子命令: {cmd}\n{USAGE}")
        return 1
    return fn(rest)
