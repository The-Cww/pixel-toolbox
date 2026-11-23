import sys

from .palette import load_gpl


def _swatch(c, use_color: bool) -> str:
    if use_color:
        # \x1b[48;2;R;G;Bm  = 背景刷成这个色；\x1b[0m = 立刻重置
        block = f"\x1b[48;2;{c.r};{c.g};{c.b}m    \x1b[0m"
        return f"{block} {c.hex} {c.name}"
    return f"{c.hex} {c.name}"

def main() -> int:
    args = sys.argv[1:]                 # 去掉命令名本身

    if not args or args[0] != "palette":
        print("用法：pixel-toolbox palette show <文件.gpl>")
        return 1

    rest = args[1:]                     # 掐掉 "palette"，剩下的是 ["show", "路径"]
    if not rest or rest[0] != "show":
        print("用法：pixel-toolbox palette show <文件.gpl>")
        return 1

    path = rest[1] if len(rest) > 1 else "tests/fixtures/palette.gpl"
    colors = load_gpl(path)
    print(f"{path}: {len(colors)} 色")

    use_color = sys.stdout.isatty()      # ① 见下
    for c in colors:
        print(_swatch(c, use_color))     # ② 不再直接 print(c.hex, c.name)
    return 0