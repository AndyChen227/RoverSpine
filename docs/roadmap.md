<p align="right"><a href="roadmap.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.md) › [📘 Docs](README.md)</sub>

# 🗺️ Roadmap

> 💡 **In short:** seven stages, one board at a time, each replacing one part of the rover. A stage counts as finished only when the board works on the moving rover.

<img src="assets/progress.en.svg" alt="Road with seven stages; stages 0 and 1 are in progress" width="100%">

A twelve-month plan to design the rover's own electronics from scratch, starting
from zero PCB experience. It runs as two parallel tracks: seven hardware stages,
and [a firmware track](#c-track) that starts in month 1 on a breadboard Pico
rather than waiting for the board that will need it.

RoverSpine is a **parallel track** to the rover itself, not a replacement for the
[RoverPi roadmap](https://github.com/AndyChen227/RoverPi/blob/main/docs/roadmap.md).
The two advance independently and meet at Stage 3, where the encoder co-processor
unblocks Phase 2.

## The one rule

**The rover must be drivable at the end of every session.**

Every stage keeps the part it replaces. A new board is installed only after it
has passed its own bring-up on the bench, and the old part goes into a labeled
bag, not into the bin. If a board fails on the floor, the fallback is a
five-minute swap, not a redesign.

<a id="mechanical"></a>

## The mechanical constraint: no HATs

The Raspberry Pi 5 sits on the rover's upper deck and already carries an active
cooler, so **nothing can be stacked on its 40-pin header.** Every RoverSpine
board is a separate board in its own small enclosure, connected by ribbon cable.

```text
Raspberry Pi 5 (upper deck, active cooler on top)
    │  2×20, 40-pin female-to-female ribbon, 10–15 cm
    ▼
RoverSpine board (upper deck, in an enclosure, double-sided tape)
    │  ribbon cables out to whatever this board serves
    ▼
Driver / encoders / sensors (lower deck and chassis corners)
```

This costs one extra cable and buys three things: the cooler keeps working, the
board can be any size the circuit wants, and a failed board is unplugged rather
than unbolted.

## What the board can replace

| # | Current part | Replaceable? | Stage | Note |
|---:|---|:---:|:---:|---|
| 1 | Raspberry Pi 5 | ❌ No | — | Replacing it is a different project |
| 2 | 10 dupont control wires | ✅ Yes | **1** | Highest safety value. Removes the 3.3 V / 5 V mis-plug hazard |
| 3 | CH9102F USB serial adapter | ✅ Yes | 3 | The lidar UART goes to the on-board MCU |
| 4 | USB power bank | ✅ Yes | 4 | Needs a 5 V / 5 A buck. The riskiest replacement |
| 5 | WHEELTEC motor driver | ✅ Yes | 5 | The graduation project. May slip past month 12 |
| 6 | Inline fuse | ⚠️ Partly | 5 | Add electronic current limiting, **keep the physical fuse** |
| 7 | Main power switch | ❌ Never | — | A physical cutoff must never depend on a board working |

## Capability menu

The stages below are the plan of record. This is the menu they were chosen from,
ranked by value per unit of difficulty.

### Tier A — high value, low difficulty

| Function | How | 难度 | Stage |
|---|---|:---:|:---:|
| Replace the 10 dupont wires | Passive adapter, keyed boxed headers | ⭐ | 1 |
| **Safe state at power-on** | 6 pull-down resistors on the driver inputs | ⭐ | 1 |
| Series protection resistors | 33 Ω on every Pi-facing signal | ⭐ | 1 |
| **Physical E-stop button** | Button in series with the driver enable path | ⭐ | 3 |
| Status LEDs, buzzer, button | GPIO + current-limiting resistors | ⭐ | 2 |
| Encoder interface | Connectors + pull-ups (**measure the level first**) | ⭐⭐ | 2 |
| Regulated sensor supply | Off-the-shelf LDO or buck module | ⭐ | 2 |
| Test points, silkscreen, spare pads | Free at draw time; impossible after fabrication | ⭐ | all |

### Tier B — high value, medium difficulty

| Function | How | Firmware? | 难度 | Stage |
|---|---|:---:|:---:|:---:|
| **Battery voltage monitor** | Divider + ADS1115 (I2C 16-bit ADC), read from Python | ❌ | ⭐⭐ | 3 |
| **Current monitor** | INA226 / INA219 + shunt | ❌ | ⭐⭐ | 3 / 5 |
| **Heartbeat watchdog** | Pure hardware: retriggerable monostable (CD4538) or a watchdog IC (TPS3813 / MAX6369) | ❌ | ⭐⭐⭐ | 3 |
| IMU (heading) | MPU6050 / ICM-42688 on I2C | ❌ | ⭐⭐ | 3+ |
| Bumper switches | Microswitch + pull-up + series resistor | ❌ | ⭐ | 3 |
| Cliff / drop detection | Reflective IR sensor | ❌ | ⭐⭐ | 3+ |
| Ultrasonic range | HC-SR04 class — covers the lidar's blind spot | ❌ | ⭐⭐ | 3+ |
| Lidar UART onto the board | On-board USB-UART, retires the CH9102F | ❌ | ⭐⭐⭐ | 3 |
| **4-channel quadrature decode** | RP2040 PIO | ✅ **required** | ⭐⭐⭐⭐ | 3 |

### Tier C — hard, and the real craft

| Function | The hard part | 难度 | Stage |
|---|---|:---:|:---:|
| Power board 11.1 V → 5 V / 5 A | Switching layout. **Never first-power it into the Pi** | ⭐⭐⭐⭐ | 4 |
| 4-channel H-bridge driver | Power, thermals, copper width, dead time | ⭐⭐⭐⭐⭐ | 5 |
| Over-current / stall cutoff | Current sense into a fast comparator cutoff | ⭐⭐⭐⭐ | 5 |
| Four-layer mainboard | Layout craft; bare RP2040 instead of a module | ⭐⭐⭐⭐⭐ | 6 |

**The microcontroller has exactly one irreplaceable job in this project:
four-channel high-speed quadrature decode** — roughly 28 000 edges/s across four
wheels at full speed, which Python drops silently. Everything else in Tier B has
a no-firmware path. Tier A and most of Tier B are reachable without writing a
line of firmware.

<a id="c-track"></a>

## The parallel firmware track

**The language is not decided.** It is an end-of-month-1 decision made from a
measurement, not from reading.

<a id="lang-eval"></a>

### The month-1 evaluation

Buy two Raspberry Pi Picos (≈¥25 each) and write **the same blink program** in
each candidate. The Pico carries the same chip as the Stage 3 board but needs no
PCB, so this costs ¥50 and no schedule.

| Candidate | What it gives | What it costs |
|---|---|---|
| **C** on the Pico SDK | The language every chip datasheet's reference code is written in | CMake, and the steepest toolchain of the three |
| **C++** on arduino-pico | No CMake, `setup()`/`loop()`, one-click upload. Exposes PIO, so Stage 3 stays reachable | You still need to *read* C — the vendor examples are C |
| **MicroPython** | A REPL. Change a line, see it immediately | Every vendor example translated by hand; high-speed work goes through PIO |

**The criterion:** after finishing blink, which one makes you want to write a
second program?

**Buy two Picos, not one.** The second, flashed with `debugprobe` firmware, is an
SWD debugger for the first. Embedded crashes are usually silent hangs.

The firmware track runs from month 1 on a breadboard, so quadrature decode, the
watchdog timing and the UART protocol are proven before the Stage 3 board exists.

## Tools and budget

Buy Stage 0 and Stage 1 tools now; defer the rest to the stage that needs them.
The full inventory — owned, ordered, still to buy, with a running total — is in
[`tools-and-parts.md`](tools-and-parts.md). How a project becomes a physical
board is in [`fabrication.md`](fabrication.md).

**Year total: roughly ¥2000–3000.**

The current-limited bench supply is the single best purchase on the list. Set the
limit to 100 mA, power a new board for the first time, and a short becomes a
reading on a display instead of a dead board. **Never first-power a board you
designed from a battery.** Stage 1 is passive and draws nothing, so the supply is
needed from Stage 2.

## Stage 0 — Fundamentals, no PCB

**Month 1, weeks 1–3.** Nothing is fabricated in this stage.

**Hardware**

- [ ] **Learn to judge a solder joint**: shiny, concave, wetting both pad and
      lead — and what a cold joint, a bridge and a starved joint look like.
      Assembly is done in the home workshop, so producing joints is not on this
      track; accepting them is.
- [ ] Learn the multimeter: continuity, resistance, DC voltage, and **diode mode
      for finding shorts.** This is the one tool on this track that cannot be
      borrowed — it is needed at the rover.
- [x] Install KiCad. *(10.0.6, 2026-09-08.)* Work through one beginner tutorial.
- [ ] **Redraw something that already exists**: capture the rover's 10-wire
      Pi-to-driver connection as a KiCad schematic, from
      [`RoverPi/hardware/wiring.md`](https://github.com/AndyChen227/RoverPi/blob/main/hardware/wiring.md).
      Draw it from the **physical pin numbers**, not the BCM numbers.
- [ ] Read the datasheet of one part you own and find: supply range, logic
      thresholds, absolute maximum ratings.

**Firmware**

- [ ] Buy two Picos and a breadboard.
- [ ] Install the toolchain for **each** candidate and build `blink` in each.
- [ ] Modify `blink` until the LED pattern is one you chose. The milestone is a
      working edit-build-flash loop, not clever code.
- [ ] Flash the second Pico with `debugprobe` and step through a line on the first.
- [ ] **Decide the language** and record the decision in a devlog entry.

**Exit criterion:** you can look at a solder joint and say whether you are
willing to put it on a moving vehicle; you can point at any pin in your KiCad
schematic and say which physical wire it is on the rover; you can change one line
of code, build it, flash it, and see the change; and the language question is
closed, with a written reason.

<a id="stage-1"></a>

## Stage 1 — First board: passive signal adapter

**Months 1–2.**

The first board must be **too simple to fail** in an interesting way. Its purpose
is to teach the whole pipeline — schematic, footprint, layout, DRC, Gerber,
ordering, assembly, bring-up, installation — not circuit design.

- **Passive. Nothing on it can burn.**
- It teaches the entire pipeline end to end.
- It replaces a real failure mode: vibration works a dupont jumper loose, and a
  detached direction pin is undefined motor behaviour.
- The fallback is five minutes — unplug the ribbon, put the dupont wires back.

### Specification — Rev A

- Two-layer board, small, in its own enclosure — **not a HAT**.
- **Through-hole as built.** The 6 series resistors are through-hole axial parts
  and **must be populated** — they sit in the signal path, so an empty series pad
  is an open signal. The 6 pull-downs are the only optional parts: 0805 pads that
  Rev A may ship empty.
- 1 × 2×20 connector to the Pi, via a 10–15 cm female-to-female ribbon.
- 1 × **2×5 boxed header (`DC3-10P`)** to the D50A, via a ≈35 cm ribbon. Boxed,
  not plain — the D50A's own control header is shrouded, so a matching boxed
  header makes both ends keyed.
- **10 connections to the D50A, forming 14 nets:** 6 motor-control signals, `GND`
  (two pins), `+3V3` (two pins). Each signal passes through a series resistor,
  splitting it into a Pi-side net and a driver-side net. `GND` and `+3V3` stay
  direct copper. See [the net structure](#nets).
- Readable silkscreen on every signal. **Use the D50A's own short-form names at
  J2** — `V` `P1` `A1` `B1` `G`. Pi-side names stay `PWM1` / `INA1` / ….
- No microcontroller, no firmware, no battery input, no regulator, no motor power.
- Test points on every signal.
- **Both GND positions connected.** The D50A header has two. Connecting one means
  the return current for all six signals goes through a single IDC contact.

> **`V` is a 3.3 V input, and 5 V will damage it.** On the Pi header, 3.3 V is
> physical pins 1 and 17; 5 V is pins 2 and 4, one row over and immediately
> adjacent. The `+3V3` net must originate **only** at pins 1 and 17. A dupont wire
> can be moved onto pin 2 in a second; a copper trace cannot be mis-plugged at
> all, so the failure mode disappears permanently.

### Gating checks — before footprints are frozen

- [ ] The cables have arrived, and both are confirmed female-to-female.
- [ ] Pitch confirmed 2.54 mm, and the socket confirmed to mate with a boxed header.
- [ ] **Which physical D50A pin is pin 1 — resolved, not assumed.** Both ends are
      keyed, so only one orientation is possible: plug the ribbon on and find by
      continuity which conductor reaches each signal. `G` is continuous with the
      motor-power negative `P-`, which cross-checks the map. **This is the one
      unknown that can silently swap `PWM1` onto the driver's `P2` input.**
- [ ] Pin 1 / red-stripe direction identified at both ends of both cables.
- [ ] Continuity checked pin by pin, **before either cable touches the rover**.
- [ ] Connector body size and clearance checked against the enclosure — a boxed
      header is taller than plain pins.
- [ ] **Axial resistor body length and lead diameter measured** before the
      footprint is frozen.

### Confirmed signal map

| D50A silkscreen | Signal | Pi physical pin | BCM / rail | Channel |
|:---:|---|---:|---|---|
| `P1` | `PWM1` | 32 | GPIO12 | 1 — left |
| `A1` | `INA1` | 16 | GPIO23 | 1 |
| `B1` | `INB1` | 18 | GPIO24 | 1 |
| `P2` | `PWM2` | 33 | GPIO13 | 2 — right |
| `A2` | `INA2` | 29 | GPIO5 | 2 |
| `B2` | `INB2` | 31 | GPIO6 | 2 |
| `G` (×2) | `GND` | 34, 39 | GND | both |
| `V` (×2) | `+3V3` | **1, 17** | **3.3 V — never 5 V** | both |

<a id="nets"></a>

### The net structure

Fourteen nets. Each signal is split by its series resistor into a Pi-side net and
a driver-side net; the pull-down sits on the driver side.

```
PWM1 ──[ R1 · 33 Ω ]──┬── P1
                      │
                  [ R7 · 10 kΩ ]
                      │
                     GND
```

| Pi-side net | Series | Driver-side net | Pull-down | D50A pin |
|---|:---:|---|:---:|:---:|
| `PWM1` | `R1` | `P1` | `R7` | 7 |
| `INA1` | `R2` | `A1` | `R8` | 5 |
| `INB1` | `R3` | `B1` | `R9` | 3 |
| `PWM2` | `R4` | `P2` | `R10` | 8 |
| `INA2` | `R5` | `A2` | `R11` | 6 |
| `INB2` | `R6` | `B2` | `R12` | 4 |
| `+3V3` | — | direct copper | — | 9, 10 |
| `GND` | — | direct copper | — | 1, 2 |

**`R1`–`R6` are the series resistors; `R7`–`R12` are the pull-downs.**

Three decisions in this structure:

1. **Driver-side nets are named `P1` / `A1` / `B1`, not `PWM1_D`.** The label on
   the net becomes the label on the silkscreen at the end that plugs into the
   D50A, and that end reads `P1`.
2. **The pull-down sits on the driver side, after the series resistor.** If a
   series resistor is missing or its joint cracks, a driver-side pull-down still
   holds the driver input low. A Pi-side pull-down leaves it floating.
3. **Pull-downs make the power-on state safe.** Between Pi power-on and the
   Python starting, GPIO is high-impedance; the pull-downs make that window mean
   *stopped* rather than undefined. If Rev A ships without them, mark those six
   **DNP** in KiCad rather than noting it in the BOM.

### The direction truth table

From WHEELTEC's own STM32 example (`moto.c` v5.7):

| Action | `A` | `B` | PWM duty |
|---|:---:|:---:|---|
| Forward | high | low | 3000/7200 ≈ 42% |
| Reverse | low | high | 4000/7200 ≈ 56% |

PWM runs at 10 kHz. **The vendor never drives both direction pins to the same
level**, which is exactly what the pull-downs do. Both-low is expected to mean
"stopped" for this class of H-bridge, but it is neither documented nor
demonstrated — it is an assumption until measured.

### New skills

Schematic symbols and footprints · net names · ERC · design rules · the 2-layer
ground pour · Gerber export and the 嘉立创 ordering flow · writing an assembly
spec someone else builds from · inspecting a board you did not solder ·
ribbon-cable pin-1 discipline

### Exit criterion

- [ ] ERC reports **30 errors / 0 warnings**, every one accounted for, **run by
      command and not read off a panel.**
- [ ] **All 14 nets compared against [the net structure](#nets)** one by one, by
      [the checker](../hardware/stage1-signal-adapter/tools/README.md).
- [ ] **All 14 footprints compared against the same map.** ERC cannot do this:
      `R1`–`R12` all declare the filter `R_*`, which the 0805 and the axial
      footprint match equally, so swapping them passes ERC at a clean 30 / 0.
- [ ] Continuity verified on the fabricated board, pin to pin, before it touches
      the Pi.
- [ ] **Pi-side to driver-side reads ≈33 Ω, not 0 Ω.** Read the value; do not just
      listen for the buzzer. 0 Ω means a bridged resistor; an open means a missing
      one.
- [ ] **Each pull-down measured to `GND`:** ≈10 kΩ if populated, open if
      deliberately empty. A value that is neither is a fault.
- [ ] **`+3V3` verified to reach `V` from Pi pins 1 and 17 only**, and verified
      *not* continuous with pins 2 or 4.
- [ ] **Current drawn by the D50A's isolated side, measured and recorded.**
- [ ] **Wheels lifted: hold both direction pins low, apply PWM, confirm the motor
      does not turn.** If both-low is not "stopped", the pull-down plan is
      redesigned before Rev B.
- [ ] All seven previously verified movement tests re-run through this board,
      wheels lifted, results identical to the dupont-wire era.
- [ ] Then the ground driving test, re-run.
- [ ] The dupont wires bagged and labeled, not discarded.

## Stage 2 — Signal & status board

**Months 3–4.** A functional superset of Stage 1. When it goes on the rover, the
Stage 1 adapter comes off into a labeled bag as the five-minute fallback.

### Gating measurements — before drawing anything

These are design inputs and need no new hardware, so they can be done while
Stage 1 is at the fab: the encoder output level, the encoder PPR, and whether the
encoders need pull-ups.

### Specification

- Two-layer board in an enclosure, through-hole plus 0805 passives. **Not a HAT.**
- **Everything from Stage 1 carried forward**, with the 6 pull-downs **populated**
  rather than reserved, so the power-on safe state stops being optional.
- 4 × encoder input, 4-pin connector each, with pull-ups as the measurement says.
- 4 × status LED with series resistors: `POWER` · `ARMED` · `DRIVING` · `FAULT`.
- 1 × passive buzzer on a GPIO.
- 1 × momentary push button, with a pull-up.
- Regulated sensor supply rail, from an off-the-shelf module.
- Spare GPIO, UART and I2C brought out to pads.

### The measurement this stage produces

With encoders wired directly to the Pi, **measure whether Python keeps up.** Drive
one wheel at 100% and compare counted pulses against true revolutions — roughly
7000 counts/s per wheel, 28 000 edges/s across four.

If counts are dropped, that is the data that justifies Stage 3. If not, Stage 3's
quadrature decoding becomes optional. **Either answer is a result.**

### Exit criterion

- [ ] All four LEDs and the buzzer driven from Python on the Pi.
- [ ] All seven movement tests re-run, wheels lifted, results identical.
- [ ] Ground driving test re-run, LEDs correctly showing armed / driving / stopped.
- [ ] A/B signals visible from all four wheels.
- [ ] The Python-keeps-up measurement recorded, whichever way it came out.
- [ ] The Stage 1 adapter bagged and labeled as the fallback.
- [ ] A devlog entry.

**Cost:** ≈ ¥100. Expect a v2. This is the first board that draws current, so the
bench supply is needed from here.

## Stage 3 — Co-processor board

**Months 5–7.** The biggest jump in the plan. By the time it starts, the firmware
should already exist on a breadboard Pico.

### Specification

- RP2040 module, talking to the Pi over **UART** — simpler to get right on both
  ends than I2C, and costs nothing in capability here.
- **4 × quadrature decode in PIO.** The one job on this board with no
  no-firmware alternative.
- **Heartbeat watchdog:** the Pi toggles a pin continuously; if it stops for more
  than ~200 ms, hardware pulls the driver's enable low. **A hardware-only
  implementation is preferred** — it has no firmware that can itself hang.
- **Battery monitor:** divider from the 3S pack into an ADC, with a low-voltage
  warning well above the 9.9 V damage threshold.
- Physical E-stop button input, into the same enable path.
- 2 × bumper switch inputs, 2 × spare digital inputs.
- Level-shifted UART header for the STP-23L, retiring the CH9102F.
- Servo header, powered separately, for the Phase 4 lidar sweep.
- I2C breakout for a future IMU.

### New skills

SMD soldering with hot air · decoupling · ADC input scaling and protection ·
designing a UART message format · firmware that must not depend on the host
being alive · **a safety interlock that fails closed**

### Exit criterion

- [ ] Hand-turn each wheel ten revolutions; the reported count matches PPR × 10
      on all four.
- [ ] Drive at full speed with no dropped counts, against Stage 2's numbers.
- [ ] **On the ground, mid-drive, unplug the heartbeat line. All four wheels stop
      within 200 ms.** Verified on the ground, under the rover's own weight, or
      not claimed at all.
- [ ] Press the E-stop mid-drive. Same result.
- [ ] Battery reading agrees with the multimeter within 0.1 V across a discharge.
- [ ] The lidar reads correctly through the on-board UART.
- [ ] The CH9102F bagged and labeled.

**Cost:** ≈ ¥150. **Plan for two board revisions.**

## Stage 4 — Power board

**Months 8–9.** Retires the USB power bank.

This stage deliberately breaks the power-domain separation the rover has relied
on since day one, and the thing on the other side of the regulator is a Pi 5.
**The power bank stays on the rover, unplugged, until this board has run for a
month.**

### Specification

- 11.1 V (3S, 9.0–12.6 V) → 5 V, 5 A continuous.
- An integrated switching regulator IC, **not** a discrete controller plus FETs.
- Reverse-polarity protection on the input.
- Input fuse **in addition to** the existing inline fuse, not instead of it.
- Output over-current and thermal shutdown.
- A large unbroken ground pour; the switching loop kept physically tiny.
- Load test points, and a place to clip a scope probe on the output.

### The rule for this stage

**Never first-power this board into the Pi.** The order is:

1. Bench supply with current limit, no load — check the output voltage.
2. Resistive dummy load at 1 A, then 3 A, then 5 A for one hour.
3. Measure ripple. Above ~100 mV, fix the layout before going further.
4. Measure the temperature rise of the inductor and the IC.
5. Only after all four pass, connect a Pi.

### Exit criterion

- [ ] One hour at 5 A with a dummy load, ripple under 100 mV, temperature rise
      under 40 K.
- [ ] The Pi boots and stays up through a full driving session, no undervoltage
      warnings in `dmesg`.
- [ ] Motor stall on the LiPo does not brown out the Pi — test it deliberately.
- [ ] The power bank kept on the rover, unplugged, for a month.

**Cost:** ≈ ¥120.

## Stage 5 — Power stage: your own motor driver

**Months 10–12.** The graduation project. It may slip past month twelve, which is
a normal outcome rather than a failure.

The current driver runs two motors in parallel per channel. **Design for four
channels** — one half-bridge pair per motor. It costs board area and buys
per-wheel speed control and per-wheel current sensing, which is what Phase 3's
PID and any honest stall detection need.

### Specification

- 4 × integrated H-bridge driver IC with built-in gate drive, current sense and
  fault reporting — integrated parts, not discrete MOSFETs, for a first power
  board.
- Copper width and thermal relief sized from the **measured** stall current.
- Per-channel current sense into the Stage 3 ADC.
- Fault line into the watchdog's enable path.
- The physical fuse and main switch stay in the path, untouched.

### Exit criterion

Escalate one step at a time, and stop at the first surprise:

- [ ] One channel, no motor, scope on the output.
- [ ] One channel, one motor, wheel lifted.
- [ ] All four channels, all wheels lifted, the full movement truth table.
- [ ] Stall current measured, and the over-current trip verified by deliberately
      stalling a wheel.
- [ ] Ground driving, with the WHEELTEC driver in a bag on the bench.

**Cost:** ≈ ¥200, and probably three revisions.

## Stage 6 — Integration (stretch)

Merge Stages 2 through 5 into one four-layer RoverPi mainboard, with the bare
RP2040 instead of a module. Every circuit in it will already have been verified
as a separate board, so this stage is about layout craft and manufacturability.

"Mainboard" still does not mean a HAT — it means one board instead of four,
still ribbon-connected to the Pi.

## Timeline

```mermaid
flowchart LR
    S0["Stage 0<br/>Fundamentals<br/>M1"] --> S1["Stage 1<br/>Signal adapter<br/>M1-2"]
    S1 --> S2["Stage 2<br/>Signal & status<br/>M3-4"]
    S2 --> S3["Stage 3<br/>Co-processor<br/>M5-7"]
    S3 --> S4["Stage 4<br/>Power board<br/>M8-9"]
    S4 --> S5["Stage 5<br/>Motor driver<br/>M10-12"]
    S5 --> S6["Stage 6<br/>Integration<br/>stretch"]

    classDef near fill:#166534,color:#fff,stroke:#22c55e,stroke-width:2px;
    classDef mid fill:#92400e,color:#fff,stroke:#f59e0b,stroke-width:2px;
    classDef far fill:#1f2937,color:#e5e7eb,stroke:#64748b,stroke-width:2px;
    class S0,S1,S2 near;
    class S3,S4 mid;
    class S5,S6 far;
```

## How this track meets the main roadmap

| PCB stage | Unblocks / affects |
|:---:|---|
| 1 | Nothing is unblocked — this one buys **mechanical reliability** |
| 2 | Phase 1 — run without an active SSH session |
| 2 | Phase 2 — encoder wiring, and the first PPR and level measurements |
| 3 | Phase 2 and 3 — reliable counts, so odometry can be trusted |
| 3 | Phase 1 — a fail-safe that survives a hung Pi |
| 5 | Phase 3 — per-wheel current, for PID and stall detection |

## Documentation rules for this track

- Every board revision gets a devlog entry, including the ones that failed.
- A **bad board is worth more than a good one** if you write down why it was bad.
- Photograph every board before and after assembly.
- KiCad projects, Gerbers and the BOM go under `hardware/<stage>-<board-name>/`.
- A board is `[x]` only after its exit criteria have been met **on the rover**.
  `[~]` means it exists and powers up. `[ ]` is pending. **Never `[x]` because the
  schematic looks right.**
