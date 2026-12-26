<p align="right"><a href="README.zh.md"><img src="../../../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../../../README.md) › [🔧 Hardware](../../README.md) › [🔌 Board 1](../README.md)</sub>

# 📐 The two designs

> 💡 **In short:** both boards replace the same ten loose wires. The full version also protects the signals with twelve resistors. The simple version only connects, but it is closer to being ready.

| Full version | Simple version |
| :-: | :-: |
| <img src="../images/full-board-parts.png" alt="Full version: two plugs and twelve resistors placed, no copper lines yet" width="380"> | <img src="../images/simple-board.png" alt="Simple version: two plugs joined by copper lines" height="330"> |
| `RoverSpine_Signal_Adapter_RevA` | `RoverSpineVersion1_RevA/` |

<sub>Computer pictures made from the design files. No real board exists yet, and the full version has no outline yet, so its edge is only a preview.</sub>

| | Full version | Simple version |
| --- | --- | --- |
| 🔌 Connects the Raspberry Pi to the motor driver | ✅ | ✅ Same pins |
| 🛡️ Six resistors in the signal lines | ✅ | ❌ |
| 🛑 Six resistors that keep the motors off while the Pi starts | ✅ | ❌ |
| 📐 Parts placed | ✅ 14 parts | ✅ 2 plugs |
| ✏️ Copper lines | ⏳ Not drawn | ✅ Drawn |
| 📏 Board size | ⏳ Open | 45 × 70 mm |
| 🔍 Automatic layout check (DRC) | Reports the missing outline and lines | ✅ No errors |

> [!IMPORTANT]
> Neither board may be ordered yet. It still has to be measured which pin of the motor driver is pin 1: see [the checks](../README.md). The [wiring checker](../tools/README.md) describes the full version, so it reports the missing resistors as errors when run on the simple one.

## 📂 Files

Each design has three files that belong together. Open the `.kicad_pro` file with [KiCad 10](https://www.kicad.org/).

| Ending | What it holds |
| --- | --- |
| `.kicad_pro` | The project: settings and rules |
| `.kicad_sch` | The circuit drawing |
| `.kicad_pcb` | The board: parts, outline and copper |
