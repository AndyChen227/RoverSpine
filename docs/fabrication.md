<p align="right"><a href="fabrication.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.md) › [📘 Docs](README.md)</sub>

# 🏭 From drawing to real board

> 💡 **In short:** I draw the board on the computer, export a set of pictures (one per layer), and a factory turns them into a real board in a few days. This page is my checklist for that.

How a board goes from KiCad to a physical part on the rover.

```text
KiCad: schematic → ERC → footprints → layout → DRC
  ↓
Export Gerber (.gbr) + drill files (.drl) → one .zip
  ↓
Check the zip yourself, in a Gerber viewer
  ↓
Upload to 嘉立创 → pick the options → pay
  ↓
24–48 h production + 1–3 days courier
  ↓
Board in hand. Commit the exact zip that was uploaded.
```

Typical total for a small two-layer board: **3–5 days, ¥30–60.**

---

## 1 · What the factory needs

The factory does not read the schematic and does not open the KiCad project. It
accepts two kinds of file:

| File | Contents | Count |
|---|---|---|
| **Gerber** (`.gbr`) | One image per layer — top copper, bottom copper, soldermask, silkscreen, and the **board outline** | 6–8 |
| **Drill** (`.drl`) | Where every hole is, and how wide | 1–2 |

**File → Fabrication Outputs → Gerbers…**, then **Drill Files…**. Export both
into the same empty folder and zip that folder's contents.

嘉立创 has a KiCad plugin that reads the project directly. Use the Gerber path
anyway: Gerber works at any factory with any EDA tool; the plugin works at one.

## 2 · Check it yourself, before uploading

The factory manufactures exactly what you send, including your mistakes, and
charges you for them. The whole checking burden is yours.

- [ ] **ERC run from the command line**, with every violation accounted for and
      the count matching the number written down in advance. For Rev A that is
      **30 errors / 0 warnings** — the 30 unused pins on the 2×20 header. "Zero
      errors" is the wrong target and a weaker one: zero is always reachable by
      setting rules to `ignore`.
- [ ] **Every net and every footprint compared** against the map by
      [the checker](../hardware/stage1-signal-adapter/tools/README.md), not by
      reading. ERC does not know that GPIO12 was meant to reach `PWM1`, and stays
      silent if two signals are swapped onto each other's pins.
- [ ] **DRC passes** with zero errors.
- [ ] **Open the exported Gerbers in a separate viewer** — KiCad ships GerbView —
      and step through the layers one at a time. This catches "the outline layer
      never got exported" and "the silkscreen is missing", which are invisible
      inside the PCB editor.
- [ ] **The board outline (`Edge.Cuts`) is a closed shape.**
- [ ] **The drill file's holes line up with the pads.**
- [ ] **Silkscreen is legible at real size** — zoom in on that layer specifically.

## 3 · Ordering at 嘉立创

[jlc.com](https://www.jlc.com) → PCB 打样 → upload the zip. It auto-detects layer
count and board size, then asks for the options below. Chinese accounts need
**实名认证** before the first order; do it in advance.

| Option | Pick | Why |
|---|---|---|
| Layers | **2** | Enough for signals |
| Size | **under 100 × 100 mm** | Price jumps to the next tier above that |
| Quantity | **5** | Minimum order, same price as 1 |
| Thickness | **1.6 mm** | Standard, stiff enough for connector insertion force |
| Soldermask | **green** | Cheapest and fastest |
| Surface finish | **HASL** | Easiest to hand-solder; ENIG is for fine-pitch SMD |
| Copper weight | **1 oz / 35 µm** | Fine for signal currents |
| Impedance control, panelization, SMT | **none** | Through-hole board, soldered by hand |

| | Approx. |
|---|---|
| 2-layer, ≤100 × 100 mm, 5 pcs | **¥20–50** |
| Courier | **¥10–20** |
| Production | **24–48 h** |
| Delivery | 1–3 days |

华秋, PCBWay and JLCPCB's international site take the same Gerber zip. 嘉立创 is
the default here on price and speed within China.

## 4 · Design rules

Set these in KiCad **before** starting layout, so DRC enforces them.

| Rule | Value |
|---|---|
| Trace width, signals | **0.3–0.5 mm** |
| Clearance | **≥ 0.3 mm** |
| Via hole / outer diameter | **0.3 mm / 0.6 mm** |
| Silkscreen text height | **≥ 1 mm** |
| Silkscreen line width | **≥ 0.15 mm** |

The cheap process can do 0.127 mm traces. A logic board does not need the limit,
and wider is more robust and easier to rework.

**Silkscreen rules matter more here than on most projects.** Stage 1 exists so
that every connector is labelled; an unreadable silkscreen means the board failed
at its one job. Check that layer at real scale before ordering, and again on the
bare board.

<a id="per-stage"></a>

## 5 · What changes per stage

| Stage | Board | Change from the defaults |
|:---:|---|---|
| **1** | Passive signal adapter | None. The 6 series resistors are through-hole and must be populated; only the 6 pull-down pads may ship empty |
| **2** | Signal & status board | None in the order. First 0805 parts that are definitely populated |
| **3** | RP2040 co-processor | Denser SMD. **ENIG** worth considering; a **steel stencil** if using solder paste |
| **4** | Power board | **2 oz copper**, wide pours, thermal vias. Keep the switching loop physically tiny |
| **5** | Motor driver | **2 oz copper or heavier**, trace widths from the **measured** stall current |
| **6** | Integration | **4 layers.** Impedance control still not needed |

## 6 · After it arrives

What arrives is a **bare board** — plated holes, soldermask, silkscreen, nothing
else. Assembly is done in the home workshop, not by the author. 嘉立创's PCBA
service is not used for Stage 1: through-hole assembly carries more restrictions,
costs more, takes longer, and needs every part to come from LCSC's library. Worth
reconsidering from Stage 3.

### The steps

1. **Photograph the bare board** before soldering anything. Photos go in
   [`photos/`](photos/README.md).
2. **Continuity-check the bare board** against the signal map, pin to pin, before
   it touches the Pi.
3. **Hand it over for assembly** with [the four requirements](#assembly).
4. **Inspect what comes back, before anything else.** Joints shiny and concave,
   wetting both pad and lead; no bridges, especially across the 0805 pads and
   between adjacent header pins; both boxed headers square to the board.
5. **Re-run continuity on the assembled board**, adding what the bare board could
   not show: Pi-side to driver-side reads ≈33 Ω, and each pull-down reads ≈10 kΩ
   to `GND` or open. Photograph again, assembled.
6. **Write `bringup.md` during first power-up, not afterwards.** Current draw,
   measured voltages, and every surprise.
7. **Commit the exact zip that was uploaded**, as `hardware/<board>/fab/revA.zip`.
   Regenerating Gerbers later from a modified project gives files that were never
   manufactured.

<a id="assembly"></a>

### Assembly order

> **Shortest parts first, tallest last. SMD before through-hole.**

```text
0805 pull-downs → axial series resistors → 2×5 boxed header → 2×20 boxed header
```

Once a tall boxed header is on, the board no longer lies flat and every low pad
still to be soldered becomes awkward to reach.

**Decide about the pull-downs before the first joint.** Leaving them for later is
electrically fine but physically much harder, and assembly happens elsewhere, so
"later" means a second trip to the workshop.

| Part | Joints | |
|---|---:|---|
| 2×20 header | 40 | required |
| 2×5 header | 10 | required |
| `R1`–`R6` series, through-hole | 12 | **required** — in the signal path |
| `R7`–`R12` pull-downs, 0805 | 12 | optional on Rev A |
| **Total** | **62–74** | 20–30 minutes for someone practised |

**The four requirements to hand over with the board.** None is general soldering
advice; all four are specific to this board.

1. **Shortest parts first, tallest last**, in the order above.
2. **Both boxed headers square to the board.** A leaning header will not accept
   the ribbon, or accepts it under permanent stress.
3. **Whether `R7`–`R12` are populated is decided before the first joint.**
4. **Nothing gets substituted.** 33 Ω and 10 kΩ are values in a checked netlist.

### Soldering a long header straight

1. Insert the header, flip the board over.
2. **Solder only two diagonally opposite pins** — pin 1 and pin 40.
3. **Flip back and check that it is square.** If it leans, reheat those two
   joints and push it straight.
4. **Only then** solder the remaining pins.

Step 3 is the one that matters: two pins can still be rescued, ten cannot.

0805 needs only an iron — no hot air. That is why the roadmap picks 0805 rather
than something smaller. A hot air station is not needed until Stage 3.

## 7 · Expect a revision

Every stage in [the roadmap](roadmap.md) budgets for at least one revision;
Stages 3 and 5 budget for two or three. A revision is never overwritten — Rev B
sits next to Rev A.
