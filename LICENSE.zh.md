<p align="right"><a href="LICENSE.md"><img src="docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 RoverSpine](README.zh.md)</sub>

# ⚖️ 许可证

本仓库包含两类不同性质的成果，采用两种不同的许可证——因为一种许可证套不住两者。

| 内容 | 许可证 | 全文 |
| --- | --- | --- |
| 硬件设计：原理图、PCB 布局、KiCad 工程、Gerber、板子物料清单 | **CERN-OHL-S-2.0** | [`docs/licenses/CERN-OHL-S-v2.txt`](docs/licenses/CERN-OHL-S-v2.txt) |
| 固件、脚本与工具代码 | **MIT** | [`docs/licenses/MIT.txt`](docs/licenses/MIT.txt) |
| 文档、开发日志与照片 | **MIT** | [`docs/licenses/MIT.txt`](docs/licenses/MIT.txt) |

Copyright (c) 2026 Andy Chen.

## 为什么用两种

MIT 是为软件写的。它从未定义电路板的"源码"指什么——原理图？布局？Gerber？——也没有处理硬件涉及的专利问题。CERN-OHL-S 是 CERN 专门为开源硬件写的，这两点都有明确答复。

**CERN-OHL-S 是强互惠版本**：任何人基于这些设计制造或分发产品，或者分发修改后的版本，都必须以相同条款公开自己的设计源文件。这是有意选择的——这些板子存在的意义就是被人学习。

## 安全免责

> [!CAUTION]
> 两份许可证都不提供任何担保，**尤其不对实体安全提供任何担保**。
>
> 本项目设计的电路会承载锂聚合物电池电流，后期阶段还包括开关电源与电机 H 桥。
> 这里发布的某个设计可能尚未测试、可能是后来被证明有错的版本、也可能只对它当初
> 服务的那台特定小车成立。
>
> 复现本项目的人，需要自行对接线、电池处理、保险丝、热设计和测试流程的安全负责。
