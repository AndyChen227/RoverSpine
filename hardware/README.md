<p align="right"><a href="README.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../README.md)</sub>

# 🔧 Hardware

> 💡 **In short:** one folder per circuit board. There is one so far, and it is still a drawing.

<img src="../docs/assets/board-1.en.svg" alt="Steps of the first board: circuit drawing and part outlines done, copper layout in progress" width="100%">

One directory per board. A board revision is never overwritten — revision B goes
next to revision A.

## Boards

| Board | Stage | State | Description |
|---|:---:|:---:|---|
| [`stage1-signal-adapter`](stage1-signal-adapter/README.md) | 1 | `[ ]` Rev A — parts placed, copper not drawn. A [simpler version](stage1-signal-adapter/kicad/README.md) is fully drawn | Passive adapter, 10 connections / 14 nets, Pi ↔ D50A |

Nothing has been fabricated yet. Stage 0 deliberately produces no board.

## No board here is a HAT

The Raspberry Pi 5 carries an active cooler, so **nothing can stack on its 40-pin
header.** Every board in this directory is a separate board in its own small
enclosure, connected by ribbon cable. This is a physical fact about the vehicle —
see [the mechanical constraint](../docs/roadmap.md#mechanical).

## Directory convention

```text
hardware/
└── <stage>-<board-name>/
    ├── README.md              # What this board does, its revisions, its status
    ├── kicad/                 # The KiCad project
    ├── bom.md                 # Bill of materials
    ├── tools/                 # Checkers run after every change
    ├── fab/
    │   ├── revA.zip           # The exact Gerbers sent to the fab
    │   └── revB.zip
    └── bringup.md             # First-power results and measurements
```

## Rules

1. **Commit the exact Gerber zip that was uploaded to the fab**, per revision.
   Regenerating Gerbers later from a modified project gives files that were never
   manufactured, which makes debugging a physical board impossible. The ordering
   process and pre-upload checklist are in
   [`../docs/fabrication.md`](../docs/fabrication.md).
2. **`bringup.md` is written during first power-up, not afterwards.** Record the
   current draw, the measured voltages, and every surprise.
3. **A board's `README.md` states its status in the three-state notation:**
   `[x]` met its exit criteria on the rover · `[~]` exists and powers up ·
   `[ ]` pending. **Never `[x]` because the schematic looks right.**
4. **Photograph every board bare and assembled** before it goes on the rover.
   Photos go in [`../docs/photos/`](../docs/photos/README.md).
5. **The KiCad project lives under the board's own directory**, not at the
   repository root. `*.kicad_prl` and editor local-history folders are
   gitignored; the schematic, layout and project files are committed.
6. **Empty board area is not a reason to add a circuit.** Each board's README
   lists what it deliberately does *not* do, so an absence is a recorded decision
   rather than an oversight.
