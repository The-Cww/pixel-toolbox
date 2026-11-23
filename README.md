# pixel-toolbox

像素画素材工具箱：切图 / 调色板 / 图集打包。
目标：把 GameJam 的素材准备时间从半天压到 1 小时。

## 状态

- 2026-11-19 项目骨架（uv + ruff + src 布局）
- 2026-11-23 调色板模块：解析 `.gpl`、按 RGB 找最近色，6 个测试

## 为什么做这个

GameJam 只有 16 天，素材准备是最容易失控的一环：分辨率不统一、颜色跑偏、图集拼错，每次都要手工返工。这个工具把这几个动作固定成命令，让素材阶段可重复。

## 用法

```powershell
uv sync
uv run pytest -q                                    # 6 passed
uv run python -c "from pixel_toolbox.palette import load_gpl, nearest; p = load_gpl(r'D:\Work\pixel-art\palette.gpl'); print(len(p), nearest(p, (20, 30, 50)).hex)"
```

## 路线

- [x] `.gpl` 解析 + 最近色查找
- [ ] 图集切图（按网格 / 按标记）
- [ ] 图集打包（TexturePacker JSON 格式）
- [ ] `palette show` 命令行子命令