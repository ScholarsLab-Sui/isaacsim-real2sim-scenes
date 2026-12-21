# Isaac Sim 5.1 Real2Sim Indoor Scenes

整理自 LMY Real2Sim 场景交付包的 Isaac Sim 5.1 室内物理交互场景集合，共包含 **2 套独立房间布局**（厨房、客厅）、**3 个原始交付压缩包**。

> 所有压缩包均与原始交付文件逐字节一致（完整校验和见 [`SHA256SUMS.txt`](SHA256SUMS.txt)）。为兼容跨平台脚本及 GitHub Releases 下载，`客厅最终版-RTX实时.zip` 在本仓库中保存为 `living-room-rtx-isaac51.zip`（SHA-256 完全一致）。

## 场景清单

| 场景名称 | 压缩包 | 大小 | Isaac Sim 5.1 入口文件 | 说明 |
| --- | --- | ---: | --- | --- |
| 厨房 (`kitchen`) | [`packages/kitchen_isaac51_native_photos_20261116.zip`](packages/kitchen_isaac51_native_photos_20261116.zip) | 40.6 MiB | `scene/kitchen_complete.usda` | 含岛台、上柜门（15 扇柜门）、冰箱（双开门 + 抽屉）、灶台与椅子物理碰撞 |
| 客厅原版 (`living-room`) | [`packages/living-room-isaac51.zip`](packages/living-room-isaac51.zip) | 45.2 MiB | `scene/room.usda` | 含双扇可动移门、电视柜抽屉、中央玻璃翻板、餐桌与工作桌 |
| 客厅 RTX 实时版 (`living-room-rtx`) | [`packages/living-room-rtx-isaac51.zip`](packages/living-room-rtx-isaac51.zip) | 64.4 MiB | `scene/room.usda` | 与原版共用房间几何与物理机构，针对 RTX Real-Time 优化镜墙倒影、玻璃柜门与茶几材质 |

> 注：解压后的 `kitchen/scene/kitchen_complete.usda` 约为 218 MiB（超过 GitHub 单文件 100 MiB 限制），因此仓库内统一以原始完整 ZIP 归档保存，使用下方脚本即可一键解压并自动校验全部文件 SHA-256。

## 场景预览

### 厨房 (`kitchen`)

![Kitchen Overview](previews/kitchen/cold_overview.png)

| 岛台柜门展开 | 上柜门展开 | 冰箱内部抽屉 |
| :---: | :---: | :---: |
| ![Island](previews/kitchen/cabinets_island_open.png) | ![Upper](previews/kitchen/cabinets_upper_open.png) | ![Fridge](previews/kitchen/fridge_all_open.png) |

### 客厅 (`living-room` / `living-room-rtx`)

![Living Room Comparison](previews/living-room-rtx/comparison_overview.png)

| 镜墙与条纹玻璃柜门对比 | 茶几黄绿色薄片对比 |
| :---: | :---: |
| ![Mirror](previews/living-room-rtx/mirror_and_cabinet.jpg) | ![Table](previews/living-room-rtx/table_sheet.jpg) |

## 快速使用

### 1. 解压并校验

克隆仓库（或从 [Releases](https://github.com/ScholarsLab-Sui/isaacsim-real2sim-scenes/releases) 单独下载 ZIP）后，运行解压脚本：

```bash
python3 scripts/unpack.py
```

默认会解压到 `./scenes/` 目录下：

- `./scenes/kitchen/scene/kitchen_complete.usda`
- `./scenes/living-room/scene/room.usda`
- `./scenes/living-room-rtx/scene/room.usda`

也可以指定输出目录或只解压单个场景：

```bash
python3 scripts/unpack.py --out /path/to/output --scenes kitchen living-room-rtx
```

### 2. 在 Isaac Sim 5.1 中打开

1. 启动 **Isaac Sim 5.1** 桌面端（不需要额外脚本或启动器）。
2. 选择 `File -> Open` 打开对应的 `.usda` 入口文件（**不要**使用 `Add Reference` 直接拖入，否则会丢失根文件中的物理与渲染配置）。
3. 点击左侧 **Play** 启动物理；按住 `Shift + 鼠标左键` 拖动柜门、移门或抽屉进行交互；点击 **Stop** 恢复初态。

详细说明见 [`docs/`](docs/) 目录：
- 厨房说明：[`docs/kitchen_START_HERE_zh.txt`](docs/kitchen_START_HERE_zh.txt) · [`docs/kitchen_VALIDATION.txt`](docs/kitchen_VALIDATION.txt)
- 客厅原版说明：[`docs/living-room_README_zh.txt`](docs/living-room_README_zh.txt)
- 客厅 RTX 实时版说明：[`docs/living-room-rtx_README_zh.txt`](docs/living-room-rtx_README_zh.txt)

## 目录结构

```text
isaacsim-real2sim-scenes/
├── README.md
├── SHA256SUMS.txt
├── docs/                  # 各场景包自带的打开与交互说明
├── packages/              # 三个原始完整 ZIP 场景包（含纹理、MDL、物理层与参照素材）
├── previews/              # 预览与原片对照图
└── scripts/
    └── unpack.py          # 自动解压并校验内部 manifest SHA-256
```
