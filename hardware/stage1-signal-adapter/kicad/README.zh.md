<p align="right"><a href="README.md"><img src="../../../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 RoverSpine](../../../README.zh.md) › [🔧 硬件](../../README.zh.md) › [🔌 第一块板](../README.zh.md)</sub>

# 📐 两个设计

> 💡 **一句话**：两块板都用来代替同样的十根散线。完整版还用十二个电阻保护信号；简化版只负责连接，但离做成实物更近。

| 完整版 | 简化版 |
| :-: | :-: |
| <img src="../images/full-board-parts.png" alt="完整版：两个插座和十二个电阻已摆好，还没有铜线" width="380"> | <img src="../images/simple-board.png" alt="简化版：两个插座之间已连好铜线" height="330"> |
| `RoverSpine_Signal_Adapter_RevA` | `RoverSpineVersion1_RevA/` |

<sub>图片由设计文件在电脑上生成，目前还没有实物。完整版还没有画板框，所以图里的边缘只是预览。</sub>

| | 完整版 | 简化版 |
| --- | --- | --- |
| 🔌 连接树莓派和电机驱动板 | ✅ | ✅ 引脚相同 |
| 🛡️ 信号线上的六个电阻 | ✅ | ❌ |
| 🛑 树莓派启动时让电机保持关闭的六个电阻 | ✅ | ❌ |
| 📐 元件摆放 | ✅ 14 个元件 | ✅ 2 个插座 |
| ✏️ 铜线 | ⏳ 还没画 | ✅ 已画完 |
| 📏 板子尺寸 | ⏳ 未定 | 45 × 70 mm |
| 🔍 自动布局检查（DRC） | 提示缺少板框和连线 | ✅ 没有错误 |

> [!IMPORTANT]
> 两块板现在都不能下单。还需要实际测量电机驱动板的哪个引脚是 1 号脚，见[检查清单](../README.zh.md)。[接线核对脚本](../tools/README.zh.md)对应的是完整版，用在简化版上会把缺少的电阻报成错误。

## 📂 文件

每个设计有三个文件，必须放在一起。用 [KiCad 10](https://www.kicad.org/) 打开 `.kicad_pro` 文件。

| 后缀 | 内容 |
| --- | --- |
| `.kicad_pro` | 工程：设置和规则 |
| `.kicad_sch` | 电路图 |
| `.kicad_pcb` | 电路板：元件、板框和铜线 |
