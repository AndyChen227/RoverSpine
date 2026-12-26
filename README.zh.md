<p align="right"><a href="README.md"><img src="docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<div align="center">

# 🧠 RoverSpine

**我从零开始，为自己的小车设计的电路板**。<br>
这台车叫 [RoverPi](https://github.com/AndyChen227/RoverPi/blob/main/README.zh.md)。车上的电脑是大脑，这些电路板会成为它的脊髓。

![Boards made](https://img.shields.io/badge/boards%20made-0-64748B) ![KiCad 10](https://img.shields.io/badge/KiCad-10-314CB6) [![Hardware license](https://img.shields.io/badge/hardware-CERN--OHL--S--2.0-2F80ED)](LICENSE.zh.md) [![Code license](https://img.shields.io/badge/code-MIT-27AE60)](LICENSE.zh.md)

[📘 文档](docs/README.zh.md) &nbsp;·&nbsp; [🔌 第一块板](hardware/stage1-signal-adapter/README.zh.md) &nbsp;·&nbsp; [🗺️ 路线图](docs/roadmap.zh.md) &nbsp;·&nbsp; [📅 开发日志](docs/journal/README.zh.md) &nbsp;·&nbsp; [🚗 RoverPi](https://github.com/AndyChen227/RoverPi/blob/main/README.zh.md)

</div>

## 👀 小车为什么需要脊髓

<img src="docs/assets/spine.zh.svg" alt="树莓派是大脑，RoverSpine 电路板是脊髓，驱动板和电机是肌肉；大脑死机时，电路板让电机停下" width="100%">

手碰到烫的东西时，大脑还没反应过来，手就已经缩回来了。这种反射走的是脊髓。我的车没有这种反射：所有安全规则都写在 Python 程序里，**电脑一旦死机，电机还会继续转**。程序写得再好也解决不了，这需要一个电路。

## 🔌 第一块板

<img src="docs/assets/adapter.zh.svg" alt="现在用十根散线连接树莓派和电机驱动板；换上第一块板之后是两根排线加一块小板" width="100%">

在做复杂的板子之前，先做一块简单的。它让我走完从画图、下单到测试的每一步，同时去掉车上一个真实的薄弱点。→ [看它的电路图](hardware/stage1-signal-adapter/README.zh.md)

## 🚦 现在到哪了

<img src="docs/assets/progress.zh.svg" alt="七个阶段的路线图：基本功和信号转接板进行中，其余五个在计划中" width="100%">

| | 部分 | 现在的情况 |
| :-: | --- | --- |
| ✅ | ✏️ 第一块板的电路图 | 已画完，14 条连接全部和计划一致 |
| 🔨 | 📐 第一块板的布局 | 14 个元件都已选定并摆好，接下来画铜线 |
| 🔨 | 🧪 不带电阻的简化版 | 铜线已画完，自动检查通过。[两个版本的区别](hardware/stage1-signal-adapter/kicad/README.zh.md) |
| ⏳ | 🏭 实物电路板 | 还没有做出来 |
| ⏳ | 💾 芯片程序 | 还没有，第一块板也不需要 |

## 🔍 三个值得一看的地方

- 🕵️ **能发现设计软件看不到的错误**。把两路电机信号接反，设计软件不会有任何提示。我的脚本会把每个连接和一份清单逐条比较。→ [接线核对脚本](hardware/stage1-signal-adapter/tools/README.zh.md)
- 🐛 **犯过的错都留着记录**。六个小电阻曾被套上 160 脚芯片的封装，怎么发现的都写了下来。→ [开发日志](docs/journal/README.zh.md)
- 🔁 **每次收工时，车都必须能开**。换下来的零件装进贴好标签的袋子，五分钟就能换回去。→ [路线图](docs/roadmap.zh.md)

## 🗂️ 仓库里有什么

| <a href="docs/README.zh.md"><img src="docs/assets/folder-docs.svg" alt="docs" width="150"></a> | <a href="hardware/README.zh.md"><img src="docs/assets/folder-hardware.svg" alt="hardware" width="150"></a> | <a href="firmware/README.zh.md"><img src="docs/assets/folder-firmware.svg" alt="firmware" width="150"></a> |
| :-: | :-: | :-: |
| **[`docs/`](docs/README.zh.md)** | **[`hardware/`](hardware/README.zh.md)** | **[`firmware/`](firmware/README.zh.md)** |
| 板子做什么、计划、制板过程、开发日志 | 每块板一个文件夹：设计文件、零件、核对脚本 | 板上芯片的程序，目前是空的 |

<sub>关于车本身的内容，例如接线和驾驶程序，在 [RoverPi](https://github.com/AndyChen227/RoverPi/blob/main/README.zh.md)。关于电路板的内容在这里。</sub>

## ▶️ 打开设计文件

安装免费的 [KiCad 10](https://www.kicad.org/)，然后打开 `hardware/stage1-signal-adapter/kicad/RoverSpine_Signal_Adapter_RevA.kicad_pro`。

> [!CAUTION]
> 这些设计还没有经过实物测试。车上有锂电池，电机电流也很大。**自己设计的板子，第一次上电绝不要用电池**。请用电流上限调低的台式电源，这样短路只是屏幕上的一个数字，而不是一块烧坏的板。

---

<sub>作者：Andy。硬件采用 CERN-OHL-S-2.0，代码和文档采用 MIT：[许可证](LICENSE.zh.md)。</sub>
