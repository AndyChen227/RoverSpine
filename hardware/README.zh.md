<p align="right"><a href="README.md"><img src="../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.zh.md)</sub>

# 🔧 硬件

> 💡 **一句话**：每块电路板一个文件夹。目前只有一块，而且还在图纸阶段。

<img src="../docs/assets/board-1.zh.svg" alt="第一块板的步骤：电路图和元件封装已完成，正在布局" width="100%">

每块板一个目录。**改版不覆盖旧版**：B 版和 A 版并排放着。

## 板子索引

| 板子 | 阶段 | 状态 | 说明 |
|---|:---:|:---:|---|
| [`stage1-signal-adapter`](stage1-signal-adapter/README.zh.md) | 1 | `[ ]` Rev A——元件已摆好，铜线未画。另有一个已画完的[简化版](stage1-signal-adapter/kicad/README.zh.md) | 被动信号转接板，10 个连接 / 14 个网络，Pi ↔ D50A |

目前还没有打样过任何板子。第 0 阶段有意不做板。

## 这里没有一块板是 HAT

树莓派 5 上装了主动散热器，**40 针排针上不能再叠任何东西**。这个目录里的每一块板都是装在自己小外壳里的独立板，用排线连接。这是车的物理事实——见[机械约束](../docs/roadmap.zh.md#mechanical)。

## 目录约定

```text
hardware/
└── <阶段>-<板名>/
    ├── README.md              # 这块板做什么、版本历史、状态
    ├── kicad/                 # KiCad 工程
    ├── bom.md                 # 物料清单
    ├── tools/                 # 每次改动后要跑的核对脚本
    ├── fab/
    │   ├── revA.zip           # 真正发给工厂的那份 Gerber
    │   └── revB.zip
    └── bringup.md             # 首次上电的结果与测量
```

## 规矩

1. **提交真正上传给打样厂的那个 Gerber 压缩包**，按版本存。以后从改过的工程重新导出，得到的是从来没被制造过的文件，那样就没法排查手里这块实体板了。下单流程和上传前清单在 [`../docs/fabrication.zh.md`](../docs/fabrication.zh.md)。
2. **`bringup.md` 在第一次上电的过程中写，不是事后补**。记下电流、实测电压和每一个意外。
3. **每块板的 `README.md` 用三态标注状态**： `[x]` 已在车上通过完成判据 ·
   `[~]` 存在并且能上电 · `[ ]` 待办。**原理图看起来没问题，永远不能标成 `[x]`**。
4. **每块板在装车前都要拍空板和焊好之后的照片**，放在 [`../docs/photos/`](../docs/photos/README.zh.md)。
5. **KiCad 工程放在对应板子的目录下**，不放在仓库根目录。`*.kicad_prl` 和编辑器的本地历史目录已被 gitignore；原理图、布局和工程文件要提交。
6. **板上有空地不是加电路的理由**。每块板的 README 都列出它有意不做的事，让"没有"成为一个被记录的决定，而不是一次遗漏。
