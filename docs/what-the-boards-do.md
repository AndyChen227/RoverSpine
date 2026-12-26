<p align="right"><a href="what-the-boards-do.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.md) › [📘 Docs](README.md)</sub>

# 🧠 What the boards do

> 💡 **In short:** one place where every wire of the rover meets, and a safety layer between the computer and the motors. It does not make the rover smarter. It makes it more reliable.

<img src="assets/spine.en.svg" alt="The Raspberry Pi is the brain, the boards are the spine, the motors are the muscles; if the brain freezes, the board stops the motors" width="100%">

## First, a principle: it replaces boxes, not wires

A board is **rigid** and lives in one place. The motors sit at four corners of
the chassis, the lidar at the front, the battery on the lower deck. Any two
parts that are physically apart need a flexible connection between them, and
that is a wire. Geometry decides this, not design skill.

So "replacing the dupont wires" does not mean the wires go away:

| | Today | With the board |
|---|---|---|
| Form | Loose dupont jumpers, held on by friction | Latching connectors and a made-up harness |
| Labelling | Memory and wire colour | Silkscreen on the board: `PWM1`, `INA1`, … |
| Count | 10 | **Possibly more** — the encoders arrive too |
| What changes | | **Reliability.** The rover vibrates, a dupont jumper works loose, and a loose direction pin means undefined motor behavior |

The same applies at the other end. When Stage 5 replaces the motor driver, the
wires from the driver to the motors are still wires — only what sits at the end
of them changes.

## 1 · Replaces existing parts

| # | What it replaces | Stage | The problem today | How the board solves it |
|---:|---|:---:|---|---|
| 1 | The 10 dupont control wires | 1 | Vibration works them loose; a detached direction pin is undefined behavior; and `V` can be mis-plugged into 5 V, which destroys the driver's isolated input | Keyed boxed connectors, silkscreen labels, and 3.3 V hard-wired in copper |
| 2 | CH9102F USB serial adapter | 3 | Unsecured, occupies a USB port, one more thing to fail | Lidar UART goes straight into the on-board MCU |
| 3 | USB power bank | 4 | Charges separately, runs out, takes up space | On-board 11.1 V → 5 V / 5 A, one battery for the whole rover |
| 4 | WHEELTEC motor driver | 5 | Two motors paralleled per channel — no per-wheel control, no current feedback | Four independent H-bridge channels |
| 5 | Inline fuse — **augmented, never removed** | 5 | A fuse only protects against one failure mode | Electronic over-current added; **the physical fuse stays** |

> [!CAUTION]
> **Item 1 buys more than tidiness, and this is the strongest single argument for
> the whole board.** One of the ten wires is `V`, the 3.3 V supply for the
> driver's *isolated* control side. On the Pi header, 3.3 V is pins 1 and 17 —
> while 5 V is pins 2 and 4, one row over and immediately adjacent.
>
> A dupont wire can be moved onto pin 2 by mistake in a second, and 5 V into a
> 3.3 V isolated input is a **damaged part**, not a stall or a twitch. A copper
> trace from pin 1 to `V` cannot be mis-plugged at all, so that failure mode
> disappears permanently. Details in
> [the correction devlog](journal/2026-09-12.md).


## 2 · Adds — safety that software cannot provide

| # | Function | Stage | The problem today | How it works |
|---:|---|:---:|---|---|
| 6 | **Heartbeat watchdog** | 3 | If the Pi hangs, the last PWM value stays on the pins and the rover keeps driving | The Pi must toggle a pin continuously; stop for ~200 ms and hardware pulls the driver enable low |
| 7 | **Safe state at power-on** | 1 | Between Pi power-on and the script starting, GPIO states are undefined — the motors can twitch | Pull-down resistors on the driver inputs, so unattended means **stopped**. Pads are reserved on Rev A and may ship unpopulated |
| 8 | Physical E-stop button | 3 | Only Ctrl+C or the main switch | The button sits in the enable path, bypassing software entirely |
| 9 | Battery voltage monitor | 3 | **Nothing is watching.** A 3S pack below 9.9 V is permanent damage | Resistor divider into an ADC, with a warning threshold well above the damage point |
| 10 | Motor over-current / stall cutoff | 5 | Stall current is bounded only by the fuse | Per-channel current sense feeding a fast cutoff |

> Item 7 is the cheapest safety feature on this list — a few resistors — and it
> closes a real class of power-on twitch that no amount of Python can reach,
> because the Python is not running yet.

## 3 · Adds — sensing and interaction

| # | Function | Stage | Why it needs a board |
|---:|---|:---:|---|
| 11 | Four-channel hardware quadrature decoding | 3 | ~28 000 edges/s across four wheels at full speed. Python drops counts **silently**, and a lying odometer is worse than none |
| 12 | Battery voltage reading | 3 | **The Raspberry Pi has no ADC at all.** Without added silicon it can never read any analog quantity |
| 13 | Per-wheel current sensing | 5 | Required by Phase 3's PID and by honest stall detection |
| 14 | Four status LEDs | 2 | Serves the "run without SSH" milestone — you need to see the state with no terminal |
| 15 | Buzzer | 2 | Audible state changes, without watching a screen |
| 16 | User button | 2 | Start and mode-switch without a login session |
| 17 | Regulated supply for sensors | 2+ | Today every new sensor needs its own power arrangement invented for it |

## 4 · Reserved for what comes later

Headers and footprints cost almost nothing to add and cannot be added after the
board is fabricated. These are placed now and populated when the rover needs them.

| # | What is reserved | Serves | Note |
|---:|---|---|---|
| 18 | I2C header and IMU footprint | Phase 4 | Heading. The decision waits on the Phase 3 square-test error, but **the interface is free to reserve** |
| 19 | Servo header, separately powered | Phase 4 | Lidar sweep. Servo current spikes must not share a rail with logic |
| 20 | Two bumper switch inputs | Phase 1 / 4 | **Covers the lidar's blind spot** — the ≤2 mm beam cannot see a chair leg; a bumper can |
| 21 | Cliff / drop sensor inputs | Phase 4 | Stops the rover driving off a step |
| 22 | Ultrasonic or IR range header | Phase 4 | Much wider coverage than a single beam; complementary, not a replacement |
| 23 | Spare GPIO, UART, and I2C brought out | All | The cheapest insurance on the board. Unused pads are free; missing ones cost a fabrication run |

## 5 · Out of scope — never replaced

Saying this up front keeps the project honest and stops it growing into
"rebuild the whole rover":

| Part | Why it stays |
|---|---|
| **Raspberry Pi 5** | Replacing the main computer is a different project, not an upgrade to this one |
| **Main power switch** | A physical cutoff must never depend on any board working correctly |
| **Inline fuse** | Electronic protection can fail. A fuse cannot |

## 6 · Out of scope — things a board cannot help with

| Planned capability | Board involved? | Why not |
|---|:---:|---|
| Camera (Phase 5) | ❌ | Uses the Pi's own CSI ribbon, bypassing the board |
| 2D scanning lidar | ❌ | USB, straight into the Pi |
| Wi-Fi, Bluetooth, the gamepad | ❌ | Built into the Pi |
| ROS 2 (Phase 6) | ❌ | Pure software |
| SLAM and path planning (Phase 7) | ❌ | Pure software and compute |
| Automatic controller discovery | ❌ | Pure software — a Phase 1 item this project cannot help with |
| More compute for the Pi | ❌ | The on-board MCU is a co-processor, not an accelerator |

## In one sentence

> The board is the **meeting point** for every electrical connection on the
> rover, and the **protective layer** between the brain and the muscles.

It adds **no autonomy** — that all lives in software. What it adds is
**reliability** and **observability**.
