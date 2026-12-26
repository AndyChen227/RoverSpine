<p align="right"><a href="README.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.md)</sub>

# 💾 Firmware

> 💡 **In short:** firmware is the small program that lives inside a chip on the board. This folder is **still empty**: the first board has no chip that needs a program.

Code that runs on the microcontrollers in this project.

## The language is not decided yet

It is an **end-of-month-1 decision, made from a measurement**: buy two ¥25 Picos,
write the same `blink` in each candidate, and pick the one that makes you want to
write a second program.

| Candidate | What it gives | What it costs |
|---|---|---|
| **C** on the Pico SDK | The language every chip datasheet's reference code is written in | CMake, and the steepest toolchain of the three |
| **C++** on arduino-pico | No CMake, `setup()`/`loop()`, one-click upload, `Serial.println()` that works. Exposes PIO, so Stage 3 is still reachable | You still have to *read* C — the vendor examples are C |
| **MicroPython** | A REPL. Change a line, see it immediately | Vendor examples must be translated by hand; high-speed work goes through PIO |

**C++ is not the easier one.** It is a superset of C: pointers, memory layout,
fixed-width integers, bit manipulation and manual resource handling are all still
there. On a microcontroller most of what makes C++ convenient is unavailable —
`std::string` and `std::vector` need the heap, exceptions and RTTI are disabled,
`new`/`delete` fragment memory over a long run. Embedded C++ means learning all of
C **plus** a list of C++ features that must not be used.

What is usually painful is the **toolchain**, not the language: CMake,
environment variables, dragging a `.uf2`, no REPL, a crash that presents as a
silent hang. Changing language does not fix that; changing *framework* does.

The evaluation protocol is in [the roadmap](../docs/roadmap.md#lang-eval).

## How much of this project needs firmware

**The microcontroller has exactly one irreplaceable job here: four-channel
high-speed quadrature decode** — roughly 28 000 edges/s across four wheels at
full speed, which Python drops silently.

Everything else has a no-firmware path: battery voltage through an I2C ADC
(ADS1115), current through an I2C monitor (INA226), and the heartbeat watchdog
through a retriggerable monostable or a dedicated watchdog IC — the last is
preferable, since a pure-hardware watchdog has no firmware that can itself hang.

## This directory starts filling in month 1

Not at Stage 3. The firmware track runs on a breadboard Pico from the beginning,
so by the time a board is drawn for this firmware, the firmware has already run.

| Expected contents | From |
|---|:---:|
| `blink/` — the same program in each candidate language | Month 1 |
| The language decision, with its reason, in a devlog entry | End of month 1 |
| Other learning exercises | Month 1–2 |
| Quadrature decode in PIO | Month 3–4 |
| Heartbeat watchdog | Month 3–4 |
| UART message format shared with the Pi | Month 3–4 |
| The assembled Stage 3 firmware | Month 5–7 |

**Stage 1 needs none of this.** The first board is passive with no
microcontroller on it, so the firmware track and the hardware track do not meet
until Stage 3.

## What does not live here

The Pi-side control code belongs to
[RoverPi](https://github.com/AndyChen227/RoverPi) and stays in Python. It is
already written and already physically verified; rewriting it would discard
verified work for unverified work, which this project's one rule forbids. Facts
about the rover live there; facts about the boards live here.

## Status

Empty. Nothing has been written yet, and no Pico has been bought yet.
