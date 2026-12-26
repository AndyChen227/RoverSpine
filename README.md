<p align="right"><a href="README.zh.md"><img src="docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<div align="center">

# 🧠 RoverSpine

**Circuit boards I am designing for my robot car, starting from no experience at all.**<br>
The car is [RoverPi](https://github.com/AndyChen227/RoverPi). Its computer is the brain; these boards become its spine.

![Boards made](https://img.shields.io/badge/boards%20made-0-64748B) ![KiCad 10](https://img.shields.io/badge/KiCad-10-314CB6) [![Hardware license](https://img.shields.io/badge/hardware-CERN--OHL--S--2.0-2F80ED)](LICENSE.md) [![Code license](https://img.shields.io/badge/code-MIT-27AE60)](LICENSE.md)

[📘 Docs](docs/README.md) &nbsp;·&nbsp; [🔌 The first board](hardware/stage1-signal-adapter/README.md) &nbsp;·&nbsp; [🗺️ Roadmap](docs/roadmap.md) &nbsp;·&nbsp; [📅 Journal](docs/journal/README.md) &nbsp;·&nbsp; [🚗 RoverPi](https://github.com/AndyChen227/RoverPi)

</div>

## 👀 Why a car needs a spine

<img src="docs/assets/spine.en.svg" alt="The Raspberry Pi is the brain, the RoverSpine boards are the spine, the motor driver and motors are the muscles; if the brain freezes, the board stops the motors" width="100%">

When you touch something hot, your hand pulls back before your brain has thought about it. That reflex runs through the spine. My car has no such reflex: all its safety rules live in a Python program, and **if the computer freezes, the motors keep turning**. Better Python cannot fix that. It takes a circuit.

## 🔌 The first board

<img src="docs/assets/adapter.en.svg" alt="Today ten loose wires connect the Raspberry Pi and the motor driver; with the first board there are two ribbon cables and one small board" width="100%">

Before the clever boards comes a simple one. It teaches me every step from drawing to ordering to testing, and it removes a real weak spot. → [See its circuit](hardware/stage1-signal-adapter/README.md)

## 🚦 Where it stands

<img src="docs/assets/progress.en.svg" alt="Road with seven stages: learning the basics and the signal adapter are in progress, the other five are planned" width="100%">

| | Part | Today |
| :-: | --- | --- |
| ✅ | ✏️ Circuit of the first board | Drawn. All 14 connections match the plan |
| 🔨 | 📐 Layout of the first board | All 14 parts are chosen and placed. The copper lines come next |
| 🔨 | 🧪 A simpler version, without resistors | Lines drawn, automatic check passes. [How the two differ](hardware/stage1-signal-adapter/kicad/README.md) |
| ⏳ | 🏭 A real board | None made yet |
| ⏳ | 💾 Chip programs | None yet. The first board does not need one |

## 🔍 Three things worth a look

- 🕵️ **A checker for mistakes the software cannot see.** Swap two motor signals and the design program reports nothing. My script compares every connection with a written list. → [Wiring checker](hardware/stage1-signal-adapter/tools/README.md)
- 🐛 **Mistakes stay in the record.** Six tiny resistors once carried the outline of a 160-pin chip. How that was found is written down. → [Journal](docs/journal/README.md)
- 🔁 **The car must be able to drive at the end of every session.** Each replaced part is kept in a labelled bag, so going back takes five minutes. → [Roadmap](docs/roadmap.md)

## 🗂️ What is in this repository

| <a href="docs/README.md"><img src="docs/assets/folder-docs.svg" alt="docs" width="150"></a> | <a href="hardware/README.md"><img src="docs/assets/folder-hardware.svg" alt="hardware" width="150"></a> | <a href="firmware/README.md"><img src="docs/assets/folder-firmware.svg" alt="firmware" width="150"></a> |
| :-: | :-: | :-: |
| **[`docs/`](docs/README.md)** | **[`hardware/`](hardware/README.md)** | **[`firmware/`](firmware/README.md)** |
| What the boards do, the plan, how a board gets made, the journal | One folder per board: the design files, the parts, the checker | Programs for chips on the boards. Empty for now |

<sub>Facts about the car itself, such as its wiring and its driving program, live in [RoverPi](https://github.com/AndyChen227/RoverPi). Facts about the boards live here.</sub>

## ▶️ Open the design

Install [KiCad 10](https://www.kicad.org/), which is free, and open `hardware/stage1-signal-adapter/kicad/RoverSpine_Signal_Adapter_RevA.kicad_pro`.

> [!CAUTION]
> These designs are untested. The car uses a lithium battery and strong motor currents. **Never power a board you designed yourself from a battery the first time.** Use a bench supply with a low current limit, so a short circuit is a number on a display and not a burnt board.

---

<sub>Built by Andy. Hardware under CERN-OHL-S-2.0, code and documents under MIT: [License](LICENSE.md).</sub>
