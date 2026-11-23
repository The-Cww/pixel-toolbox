import sys
from pathlib import Path

from .palette import load_gpl,nearest


def _swatch(c, use_color: bool) -> str:
    if use_color:
        # \x1b[48;2;R;G;Bm  = 背景刷成这个色；\x1b[0m = 立刻重置
        block = f"\x1b[48;2;{c.r};{c.g};{c.b}m    \x1b[0m"
        return f"{block} {c.hex} {c.name}"
    return f"{c.hex} {c.name}"

def main() -> int:
    args = sys.argv[1:]

    if not args or args[0] != "palette":
        print("用法：pixel-toolbox palette {show|nearest} <文件.gpl> [R G B]")
        return 1

    rest = args[1:]
    if not rest:                                        # ① 补回守卫
        print("用法：pixel-toolbox palette {show|nearest} <文件.gpl> [R G B]")
        return 1

    use_color = sys.stdout.isatty() and "--plain" not in args   # ② 一行搞定

    if rest[0] == "show":
        path = rest[1] if len(rest) > 1 else "tests/fixtures/palette.gpl"
        if not Path(path).exists():
            print(f'错误：文件不存在 {path}')
            return 1
        colors = load_gpl(path)
        print(f"{path}: {len(colors)} 色")
        for c in colors:
            print(_swatch(c, use_color))
        return 0

    if rest[0] == "nearest":
        path = rest[1]
        if not Path(path).exists():
            print(f'错误：文件不存在 {path}')
            return 1
        r, g, b = int(rest[2]), int(rest[3]), int(rest[4])
        hit = nearest(load_gpl(path), (r, g, b))
        print(f"#{r:02x}{g:02x}{b:02x} → {hit.hex} {hit.name}")
        return 0

    print(f"未知子命令：{rest[0]}")
    return 1