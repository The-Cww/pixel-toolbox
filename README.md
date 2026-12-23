# 已废弃



# pixel-toolbox

像素画素材工具箱：切图 / 调色板 / 图集打包
目标：把 GameJam 的素材准备时间从半天压到 1 小时

## 状态

- 2026-11-19 项目骨架（uv + ruff + src 布局）
- 2026-11-23 调色板模块：解析 `.gpl`、按 RGB 找最近色，6 个测试
- 2026-12-02 CLI 三子命令分发表 + `slice` / `atlas` 接入 + logging，21 个测试
- 2026-12-05 错误路径中文提示、`--help` 入口、README 演示段

## 为什么做这个

GameJam 只有 16 天，素材准备是最容易失控的一环：分辨率不统一、颜色跑偏、图集拼错，每次都要手工返工。这个工具把这几个动作固定成命令，让素材阶段可重复

## 安装

```powershell
git clone https://github.com/The-Cww/pixel-toolbox.git
cd pixel-toolbox
uv sync
uv run pixel-toolbox --help
```

## 用法

```powershell
uv run pixel-toolbox palette show tests/fixtures/palette.gpl
uv run pixel-toolbox slice tests/fixtures/idle_sheet.png 36 48 out/
uv run pixel-toolbox atlas out/ atlas.png
```

## 演示

### 帮助

![help](docs/demo_help.png)

### 调色板

![palette](docs/demo_palette.png)

```text
$ uv run pixel-toolbox palette show tests/fixtures/palette.gpl
tests/fixtures/palette.gpl: 16 色
#1a1c2c ink
#5d275d plum
...
```

### 切图

![slice](docs/demo_slice.png)

```text
$ uv run pixel-toolbox slice tests/fixtures/idle_sheet.png 36 48 out
INFO 切出 4 帧 → out
tests/fixtures/idle_sheet.png → 4 帧，输出到 out
```

## 演示用的样例

仓库自带 `tests/fixtures/`（16 色调色板 + 4 帧图集），clone 下来不用准备素材就能跑上面三条命令

## 路线

- [x] `.gpl` 解析 + 最近色查找
- [x] `palette show` / `palette nearest` 命令行子命令
- [x] 图集切图（按网格）
- [x] 图集打包（PNG + 同名 `.json` 元数据）
- [ ] 按标记切图（Aseprite 的 tag / slice）
