<p align="right"><a href="tools-and-parts.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.md) › [📘 Docs](README.md)</sub>

# 🧰 Tools and parts

> 💡 **In short:** the shopping list. What I already have, what is on its way, and what can wait.

Everything the project needs, with its state, so "what do I still have to buy"
has one answer in one place. Items are added only after a real need is
identified — everything below is traceable to a specific board or a specific
measurement. **This is not a wish list.**

Why each item was chosen, and on which day, is in [the devlog](journal/README.md).

State: ✅ have it · 🛒 ordered, in transit · ⬜ to buy

<a id="inventory"></a>

## Inventory

### Software

| Item | Version | State | Needed from |
|---|---|:---:|:---:|
| KiCad | 10.0.6 | ✅ | Stage 0 |
| Git and GitHub | — | ✅ | Stage 0 |
| Pico SDK / arduino-pico / MicroPython | — | ⬜ | Stage 0 — all three, for [the language evaluation](roadmap.md#lang-eval) |

### Tools

Assembly is done in the home workshop, which already has the soldering
equipment, so no soldering tool has to be bought. **The multimeter is the
exception and the one tool that must be yours** — it is needed at the rover, for
the D50A pin-1 gate, the bare-board continuity check, and every bring-up
measurement.

| Item | 工具 | State |
|---|---|:---:|
| **Multimeter, continuity and diode mode** | **万用表，蜂鸣档和二极管档** | ✅ **— must be yours** |
| Temperature-controlled iron (T12 / 936) | 恒温烙铁 | ✅ workshop |
| Solder wire — Sn63Pb37, 0.8 mm, rosin core | 焊锡丝，含铅 0.8 mm 松香芯 | ✅ workshop |
| No-clean rosin flux | 免洗松香助焊剂 | ✅ workshop |
| Desoldering wick | 吸锡带 | ✅ workshop |
| Tweezers, flush cutters | 镊子、斜口钳 | ✅ workshop |
| Tip cleaner | 清洁钢丝球或海绵 | ✅ workshop |

Leaded solder melts about 40 °C lower than lead-free and wets more willingly.
Wash your hands; do not eat at the bench.

### Stage 1 — the signal adapter

| # | Item | Qty | ¥ | State |
|---:|---|---:|---:|:---:|
| 1 | PCB fabrication, 2-layer, 5 pcs | 1 order | 20–50 | ⬜ |
| 2 | Courier | — | 10–20 | ⬜ |
| 3 | 2×20 boxed header (`DC3-40P`), 2.54 mm straight | 5/pack | 3.17 | ✅ |
| 4 | 2×5 boxed header (`DC3-10P`), 2.54 mm straight | 5/pack | 2.21 | ✅ |
| 5 | 0805 resistors, **10 kΩ**, 1%, 100 pcs | 100 | 3.38 | ✅ — for `R7`–`R12` |
| 5b | THT metal-film resistors, 1/4 W, **33 Ω**, 1%, 200 pcs | 200 | 5.56 | ✅ — for `R1`–`R6`. Listing gives body 6.0 × 2.3 mm, lead ød 0.35 mm; **measure on arrival before freezing the footprint** |
| 6 | FC-10P 2×5 IDC ribbon, F–F, **30 cm and 40 cm** | 2 | ~20 | ✅ — the one that fits is chosen at test-fit, the other is the spare |
| 7 | Pi 40-pin GPIO ribbon, 2×20 F–F, **15 cm** | 1 | 3.89 | 🛒 — plain F–F, no flying lead |
| 8 | Small enclosure | 1 | 5–15 | ⬜ — **buy once the layout fixes the board outline** |
| 9 | Double-sided tape | 1 | 0 | ✅ |
| 10 | Cable ties / clips — **strain relief** | few | 0 | ✅ |

Item 10 is not an afterthought. The connector is on the PCB, but the strain
relief is a cable tie; without it the ribbon's weight hangs on the connector,
which is the failure mode this board exists to remove.

### Firmware track

| Item | Qty | ¥ | State | Needed from |
|---|---:|---:|:---:|:---:|
| Raspberry Pi Pico | **2** | 50 | ⬜ | Stage 0 — [language evaluation](roadmap.md#lang-eval) |
| Breadboard and jumper wires | 1 | 30 | ⬜ | Stage 0 |

### Deferred — buy at the stage that needs it

| Item | 工具 | ¥ | Needed from |
|---|---|---:|:---:|
| **Bench supply with current limit** | **带限流的可调直流电源** | 200–400 | **Stage 2** |
| USB logic analyzer (8 ch) | USB 逻辑分析仪 | 30–80 | Stage 3 |
| Hot air station | 热风枪 | 200 | Stage 3 |
| Solder paste, steel stencil | 锡膏、钢网 | 50–100 | Stage 3, optional |
| Entry digital oscilloscope | 入门数字示波器 | 800+ | Stage 4 |

Stage 1 has no power source of its own — no battery input, no regulator, not one
active component — so there is nothing for a bench supply to protect. It does
route a 3.3 V rail from the Pi to the driver's isolated side, and that rail's
current is measured at bring-up, but a bare copper net cannot run away. Buy the
supply before Stage 2, the first board that draws its own current.

### Running total

| Bucket | ¥ |
|---|---:|
| Software | 0 |
| Stage 0 tools | 0 — workshop, plus the multimeter already owned |
| Stage 1 board, parts, cables | 75–165 |
| Firmware track (2 Picos + breadboard) | 80 |
| **To the end of Stage 1** | **≈ 155–245** |
| Stage 2 onward (bench supply first) | 200–400, then per the roadmap |

Against the roadmap's ¥2000–3000 for the year.

<a id="connectors"></a>

## The connector decision

Both ribbons are **female-to-female**, so the board needs **male** headers at
both positions. Two kinds exist at 2.54 mm pitch:

| | Plain header | **Boxed header** |
|---|---|---|
| Part | 排针 2×20 / 2×5 | **DC3-40P / DC3-10P** |
| Keyed? | ❌ the socket can be pushed on reversed | ✅ a notch in the shroud means one orientation only |
| Height | Low | Taller, bigger footprint — affects enclosure height |
| Cost | ¥1–2 | ¥2–5 |

**Boxed headers at both positions.** At J2 this is not a preference: a reversed
2×5 ribbon swaps `P`/`A`/`B` wholesale and drives the wrong motors, and a
mis-plugged `V` destroys the driver's isolated input.

The D50A's own 2×5 control header is a boxed, shrouded header, so that end is
keyed by the manufacturer. Fitting J2 with a matching `DC3-10P` makes **both ends
keyed**, and the ribbon orientation becomes a single solution rather than a habit.
The Pi's 40-pin header is unshrouded, so the Pi end still relies on the red stripe.

**The socket must mate with a boxed header — this is a requirement on the cable.**
The D50A end has a shroud, so a ribbon whose sockets do not seat into one does not
fit the rover. If the delivered cable turns out that way, replace the cable.

<a id="arrival"></a>

## Arrival checks

### The two cables

- Both cables are truly female-to-female.
- 2.54 mm pitch, and the keyed-plug orientation identified.
- **The 10P cable is 同向 (same-direction)** — both connector openings facing the
  same way, so neither end has to be twisted 180° to seat. A twist is permanent
  torque on a connector.
- **The sockets seat fully into a boxed header.**
- **Which physical D50A pin is pin 1 is resolved.** Both ends keyed means one
  possible orientation: plug it on and find by continuity which conductor reaches
  each signal. `G` is continuous with the motor-power negative `P-`, which
  cross-checks it. **Until this is done, J2's footprint is not frozen.**
- The red-stripe / pin-1 direction identified at both ends of both cables.
- Continuity checked pin by pin **before either cable touches the rover**.
- Connector body size and clearance checked against the enclosure.

### The resistors

- **Measure the axial resistors' body length and lead diameter before freezing
  the footprint.** `R_Axial_DIN0207_..._P10.16mm_Horizontal` was chosen from a
  listing drawing, not from calipers. `P7.62mm` and `P15.24mm` are the
  alternatives in the same library.

### The bare PCB

- Photograph it before soldering anything — [`photos/`](photos/README.md).
- Read the silkscreen at real size. If the labels are not legible, the board has
  failed at its one job.
- Continuity-check pin to pin against the signal map, before it touches the Pi.

---

See also: [`fabrication.md`](fabrication.md) — how the board gets made and
ordered · [`roadmap.md`](roadmap.md) — which stage needs what.
