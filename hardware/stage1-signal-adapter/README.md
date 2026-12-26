<p align="right"><a href="README.zh.md"><img src="../../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../../README.md) › [🔧 Hardware](../README.md)</sub>

# 🔌 Board 1: signal adapter

> 💡 **In short:** ten loose wires between the Raspberry Pi and the motor driver become one small board with two proper plugs. It has no chip and no program, so there is very little that can go wrong.

<img src="../../docs/assets/adapter.en.svg" alt="Today ten loose wires; with the first board two ribbon cables and one small board" width="100%">

Replaces the ten loose dupont control wires between the Raspberry Pi 5 and the
WHEELTEC D50A motor driver with one small passive board and two ribbon cables.

## 🔍 The circuit

![The circuit drawing of the first board: a 40-pin connector to the Raspberry Pi, a 10-pin connector to the motor driver, and six identical pairs of resistors](images/schematic-revA.png)

<sub>Exported straight from the design file. Left: the plug to the Raspberry Pi. Middle: the plug to the motor driver. Right: six identical resistor pairs, one per motor signal.</sub>

<img src="../../docs/assets/signal.en.svg" alt="One signal passes a 33 ohm series resistor; a 10 kilo-ohm resistor pulls the line to ground" width="100%">

## Status

`[ ]` **Rev A — parts chosen and placed, copper lines not drawn.** A simpler version without resistors is fully drawn: [the two designs](kicad/README.md).

| Item | State |
|---|---|
| Schematic | Complete — 14 nets |
| ERC | 30 / 0 — the 30 unused Pi-header pins, by design |
| Netlist check | `ALL PASS` |
| Footprint check | `FAIL` — 8 of 14 match. `R7`–`R12` use the same 0805 part with larger pads for hand soldering, which the written map does not list |
| PCB layout | Parts placed. No board outline and no copper lines yet |
| Parts | Bought 2026-09-13, not delivered |
| D50A pin 1 | **Assumed** |
| Boards fabricated | 0 |

Three-state notation, same as the rest of the project: `[x]` met its exit
criteria **on the rover** · `[~]` exists and powers up · `[ ]` pending.
**Never `[x]` because the schematic looks right.**

## What it does

- **10 connections to the D50A forming 14 nets:** 6 motor-control signals, `GND`
  (two pins), `+3V3` (two pins). Each signal passes through a series resistor,
  which splits it into a Pi-side net (`PWM1`, `INA1`, …) and a driver-side net
  named after the D50A's own silkscreen (`P1`, `A1`, …). See
  [the net structure](../../docs/roadmap.md#nets).
- **`+3V3` sourced only from Pi physical pins 1 and 17.** 5 V (pins 2 and 4)
  would destroy the driver's isolated input — a copper trace makes that mis-plug
  impossible.
- **Boxed headers (`DC3-40P` / `DC3-10P`)**, so both ends of the D50A ribbon are
  keyed — the D50A's own control header is shrouded.
- Made-up ribbon harnesses instead of friction-fit jumpers.
- Readable silkscreen on every signal — the D50A's own short-form names at J2:
  `V` `P1` `A1` `B1` `G`.
- **6 series resistors, through-hole, 33 Ω — populated, not optional.** They sit
  in the signal path, so an empty series pad is an open signal and a dead board.
  Through-hole for two reasons: leads through plated holes hold better than two
  solder fillets on a vehicle that vibrates, and a lead is something you can clip
  a probe to or desolder without hot air.
- **6 pull-down pads, 0805, 10 kΩ — the genuinely optional ones**, and Rev A may
  ship with them empty. Populated, they make the driver inputs low while Pi GPIO
  is still high-impedance, so the window between Pi power-on and the Python
  starting means *stopped* rather than undefined.

## What it deliberately does NOT do

Rev A is minimal on purpose. Future power, sensing, safety and motor-driver
boards are separate projects, and **they will not be added to Rev A merely
because empty PCB area exists.**

- No microcontroller, no firmware.
- No battery input, no voltage regulator, no active component of any kind.
- No motor current, no motor power.

It does route the Pi's 3.3 V to the driver's isolated side, because that rail is
**required**. That is a copper net, not a power stage.

## Revision history

| Rev | Date | State | What changed |
|---|---|---|---|
| A | 2026-09-12 | `[ ]` | First revision. Schematic drawn: 10 connections, 8 nets, verified against the signal map. Carries a text annotation recording the unverified pin-1 assumption |
| A | 2026-09-12 | `[ ]` | Same revision. The 12 reserved resistors were specified but **not present on the schematic**; adding them splits each signal into a Pi-side and a driver-side net, so Rev A is **14 nets, not 8**. Series resistors changed from 0805 to **through-hole and mandatory** |
| A | 2026-09-13 | `[ ]` | R1–R12 drawn. **14 nets, netlist check `ALL PASS`.** A mislabelled driver-side net (`INB2` wired to `P1` instead of `B2`) was found and fixed during review — ERC reported nothing about it. Six 50-mil dangling wire ends traced to KiCad's Grid Override for wires and removed |
| A | 2026-09-13 | `[ ]` | ERC severities raised: `footprint_filter` `ignore` → **error**, `pin_to_pin` warning → **error**. ERC against the files is **44 / 0**, not the 30 / 0 first recorded — an empty footprint field is compared like any other value and matches no filter |
| A | 2026-09-14 | `[ ]` | **No change to the circuit.** `R7`–`R12` had carried `Package_QFP:PQFP-160_28x28mm_P0.65mm` since R1–R12 were drawn; cleared. **The ERC count did not change: 44 before, 44 after.** Footprint comparison added to [the checker](tools/README.md). Design rules from `fabrication.md` committed to the project file |
| A | 2026-12-26 | `[ ]` | Local work merged: all 14 footprints assigned, parts placed on the board. A second, simpler design `RoverSpineVersion1_RevA` added |

A revision is **never overwritten** — Rev B will sit next to Rev A.

## Files

```text
stage1-signal-adapter/
├── README.md     # this file
├── images/       # pictures of the circuit and the boards
├── kicad/        # the two KiCad designs, compared in its README
├── bom.md        # bill of materials
├── tools/        # the checker, run after every schematic change
├── fab/          # the exact Gerber zip sent to the fab (not yet)
└── bringup.md    # first-power results (not yet)
```

## Gating checks — before footprints are frozen

- [ ] Both cables confirmed female-to-female, 2.54 mm pitch, sockets seating into
      a boxed header.
- [ ] **Which physical D50A pin is pin 1 — resolved with a meter, not assumed.**
      Both ends keyed means one possible orientation: plug the ribbon on and find
      by continuity which conductor reaches each signal. `G` is continuous with
      the motor-power negative `P-`, which cross-checks the map.
- [ ] Pin 1 / red-stripe direction identified at both ends of both cables.
- [ ] Continuity checked pin by pin **before either cable touches the rover**.
- [ ] Connector body size and clearance checked against the enclosure.
- [ ] **Axial resistor body length and lead diameter measured.**

## Next steps

1. **Settle the last six footprints** (`R7`–`R12`): keep the larger hand-soldering
   pads and update the map, or go back to the standard ones. **Two completion tests, not one:** ERC at
   exactly **30 / 0**, *and* [the checker](tools/README.md) at **`ALL PASS`**
   including its footprint block. ERC alone is not enough — `R1`–`R12` all declare
   the filter `R_*`, so an 0805 on a series resistor passes it silently.

   | Symbol | Part | KiCad footprint | Courtyard |
   |---|---|---|---|
   | J1 | `DC3-40P` boxed | `Connector_IDC:IDC-Header_2x20_P2.54mm_Vertical` | 59.46 × 9.90 mm |
   | J2 | `DC3-10P` boxed | `Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical` | 21.36 × 9.90 mm |
   | R1–R6 | 33 Ω, THT, 1/4 W | `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal` | 12.26 × 3.00 mm |
   | R7–R12 | 10 kΩ, 0805 | `Resistor_SMD:R_0805_2012Metric` | 3.36 × 1.90 mm |

2. **PCB layout, board-first.** The board's long side is set by J1 at 59.46 mm —
   a floor no enclosure choice can lower — so the outline is decided here and the
   enclosure is bought to fit it.
3. **When the cables arrive, run the gating checks above.**
