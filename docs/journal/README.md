<p align="right"><a href="README.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../../README.md) › [📘 Docs](../README.md)</sub>

# 📅 Journal

One page per working day: what was done, what was measured, what went wrong and what comes next.

| Day | Topic | In short |
| :-: | --- | --- |
| [2026-09-11](2026-09-11.md) | 📐 The first board is defined | I decided what the first board is: a small adapter that replaces the loose wires. |
| [2026-09-12](2026-09-12.md) | ✏️ Circuit drawn, two mistakes corrected | The circuit was drawn and checked. Two wrong facts about the motor driver were found in time, and twelve missing resistors too. |
| [2026-09-13](2026-09-13.md) | 🛒 Circuit finished, parts ordered | The circuit is complete, one wrong label was caught by eye, and all parts were ordered. |
| [2026-09-14](2026-09-14.md) | 🐛 A 160-pin mistake | Six tiny resistors had the outline of a large 160-pin chip. I fixed them and taught the checker to notice this. |

## 🐛 Mistakes worth remembering

| What went wrong | How it was found | What changed |
| --- | --- | --- |
| The notes said the driver's `V` pin must stay unconnected. In fact it needs 3.3 V, or nothing works | Checking the driver again before drawing | Two mistakes corrected in [the entry of 12 September](2026-09-12.md) |
| Twelve resistors were in the plan but missing in the drawing | Comparing the drawing with the plan | The wiring checker was added to the repository |
| One wire was labelled `P1` instead of `B2`, which would have joined two signals | By eye. The design software reported nothing | [The checker](../../hardware/stage1-signal-adapter/tools/README.md) compares every connection |
| Six resistors had the outline of a 160-pin chip | Reading the error list item by item, not just counting it | The checker now compares part outlines too |

## ✍️ Rules for an entry

- One file per day, named `YYYY-MM-DD.md`, with a Chinese twin `YYYY-MM-DD.zh.md`.
- Write what was done, decided, measured or found, with numbers, and what is still open.
- Days that ended in failure get an entry too. A board that did not work, with the cause written down, is worth as much as one that did.
