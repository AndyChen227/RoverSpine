<p align="right"><a href="bom.zh.md"><img src="../../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../../README.md) › [🔧 Hardware](../README.md) › [🔌 Board 1](README.md)</sub>

# 🧾 Parts of board 1

> 💡 **In short:** two plugs, twelve resistors, one bare board and two cables. Everything costs about ¥40 to ¥60.

**Rev A — not finalized.** Part numbers are filled in as they are chosen, not
guessed in advance. Prices and purchase dates are in
[`../../docs/tools-and-parts.md`](../../docs/tools-and-parts.md).

## On-board

| # | Part | Qty | Package | Status |
|---:|---|---:|---|---|
| 1 | 2×20 boxed header (`DC3-40P`), 2.54 mm, to the Pi | 1 | TH, 2.54 mm | Bought. Footprint not frozen — awaiting cable check |
| 2 | 2×5 boxed header (`DC3-10P`), 2.54 mm, to the D50A | 1 | TH, 2.54 mm | **Boxed required** — the D50A's header is shrouded. Bought. Footprint not frozen; **D50A pin 1 must be resolved with a meter first** |
| 3 | Series resistors on Pi-facing signals, `R1`–`R6` | 6 | **TH, axial** | **33 Ω. Must be populated** — in the signal path, so an empty pad is an open signal. Through-hole for mechanical strength on a vehicle that vibrates and for probeable leads. Bought: 1/4 W metal film, 1%, body 6.0 × 2.3 mm, lead ød 0.35 mm per the listing — **confirm with calipers before the footprint is frozen** |
| 4 | Pull-down resistors on driver inputs, `R7`–`R12` | 6 | 0805 | 10 kΩ. **The only genuinely optional parts** — may ship unpopulated on Rev A, in which case mark them **DNP** in KiCad rather than noting it here. Bought: 0805, 1%, 100 pcs of a single value |
| 5 | PCB, 2-layer, HASL | 1 | — | Size TBD after layout |

## Cables

| # | Part | Qty | Status |
|---:|---|---:|---|
| 6 | FC-10P 2×5 IDC ribbon, female-to-female, **30 cm and 40 cm** | 2 | Bought. 35 cm is not a stocked length; the fit is decided at test-fit and the other becomes the spare |
| 7 | Raspberry Pi 40-pin GPIO ribbon, 2×20 female-to-female, **15 cm** | 1 | Ordered. Plain F–F, no flying lead |

## Not on this board

Listed explicitly so the absence is a decision rather than an oversight:
microcontroller, voltage regulator, battery input, motor power path, current
sense, LEDs, buzzer, button. See [the board README](README.md).

**What is on it:** the `+3V3` net that feeds the D50A's `V` pins. It is a copper
net with no components, sourced only from Pi physical pins 1 and 17.

This board is **passive**, not component-free — six series resistors are
mandatory parts on the signal path. Nothing on it can burn: a 33 Ω resistor
passing a GPIO's milliamps is not a thermal event.

## Estimated cost

≈ ¥40–60 including both cables and fabrication.
