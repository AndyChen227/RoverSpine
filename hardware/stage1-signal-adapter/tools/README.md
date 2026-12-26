<p align="right"><a href="README.zh.md"><img src="../../../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](../../../README.md) › [🔧 Hardware](../../README.md) › [🔌 Board 1](../README.md)</sub>

# ✅ Wiring checker

> 💡 **In short:** `check_nets.py` compares every connection in the drawing with a written list of what should be connected (`revA_expected_nets.json`). It finds swapped wires that the design software cannot notice.

One script, the map it compares against, and the commands that produce their own
inputs.

## Why this exists

**ERC checks structure, not intent.** If `PWM1` and `PWM2` were placed on each
other's connector pins, each net still connects exactly two pins, nothing dangles
and nothing conflicts — **ERC reports no violation at all**, the board gets
fabricated, and the left and right motors' speed control is reversed.

The same applies to footprints, for a sharper reason. `R1`–`R12` all declare the
footprint filter `R_*`, and **both `R_0805_2012Metric` and
`R_Axial_DIN0207_...` match it.** ERC cannot tell a 0805 pull-down from a
through-hole series resistor, so swapping those two groups passes at a clean
30 / 0.

The fix for both is to compare against a written-down map as a **string
comparison**. Reading the schematic is how the error gets in; comparing strings
is how it gets caught.

## Usage

```bash
cd hardware/stage1-signal-adapter
KICAD_CLI="$LOCALAPPDATA/Programs/KiCad/10.0/bin/kicad-cli.exe"

"$KICAD_CLI" sch export netlist \
    -o kicad/RoverSpine_Signal_Adapter_RevA.net \
       kicad/RoverSpine_Signal_Adapter_RevA.kicad_sch

python tools/check_nets.py \
    kicad/RoverSpine_Signal_Adapter_RevA.net \
    tools/revA_expected_nets.json
```

Exit status is 0 on `ALL PASS` and 1 otherwise. The script is standard library
only — no KiCad installation and no packages needed, so it also runs on a machine
that has never had KiCad on it.

**The netlist is not committed** (`*.net` is gitignored). It is a generated
artifact, reproducible from the schematic at any time. What is committed is the
schematic it comes from, the expected map, and the script.

## ERC and DRC run from here too

**Never read these numbers off a GUI panel.** KiCad's ERC panel does not re-run
when a rule severity changes; it keeps showing the previous result, which is
correct behaviour and, on screen, indistinguishable from a fresh run.

`kicad-cli` ships with KiCad. On this machine (10.0.6) it is at
`%LOCALAPPDATA%\Programs\KiCad\10.0\bin\kicad-cli.exe` — **not** in
`Program Files`, and not on `PATH`.

```bash
cd hardware/stage1-signal-adapter/kicad

# ERC — exits non-zero if there are violations
"$KICAD_CLI" sch erc --severity-error --exit-code-violations \
    -o erc.rpt RoverSpine_Signal_Adapter_RevA.kicad_sch

# DRC — once the layout exists
"$KICAD_CLI" pcb drc --severity-error --exit-code-violations \
    -o drc.rpt RoverSpine_Signal_Adapter_RevA.kicad_pcb
```

Both reports are generated artifacts and are gitignored.

**Group by the offending value, not by the rule name.** Counting by rule gives
`14 [footprint_filter]`, which hides the only distinction that matters — how many
symbols have *no* footprint versus how many have the *wrong* one:

```bash
grep -o "^\[[a-z_]*\]" erc.rpt | sort | uniq -c          # how many of each rule
grep "footprint_filter" erc.rpt \
  | sed 's/.*已分配封装 //;s/ 与封装筛选规则.*//' | sort | uniq -c   # WHICH footprints
```

### Expected counts

| When | ERC | Made of |
|---|---|---|
| Schematic complete, **footprints not assigned** | **44 / 0** | 30 `pin_not_connected` + 14 `footprint_filter` |
| After all fourteen footprints are assigned and match | **30 / 0** | 30 `pin_not_connected` |

The 30 are the unused pins on the 2×20 Pi header — by design, and deliberately
not hidden behind no-connect flags. The 14 are the symbols without a footprint:
an **empty** footprint field is compared like any other value and matches no
filter, so the count is a to-do list that empties itself.

**Completion is both tests:** ERC at exactly `30 / 0`, **and** `check_nets.py` at
`ALL PASS` with the footprint block included.

## Two conventions worth knowing

**Resistors are compared by reference, not by pad number.** A resistor is
symmetric, so which of its pads is pin 1 depends on how the symbol happens to be
rotated on the sheet. Requiring `R1-1` on the Pi side would check the drawing's
orientation rather than the circuit, and would fail a schematic that is
electrically correct. Wiring a resistor between the wrong two nets is still
caught — it goes missing from one net and turns up in another. Connector pins
*are* compared as `REF-PIN`, because which physical pin a signal lands on is the
entire point of this board.

**A leading `/` is stripped from net names.** Local labels carry the sheet path
(`/PWM1`); power symbols are global and carry none (`GND`). Irrelevant on a
single-sheet design, and normalised away here — but it will matter as soon as
there are hierarchical sheets.

## What else the script reports

| Line | What it means |
|---|---|
| `single-pin unconnected nets` | Unused connector pins. On J1 that is expected — 30 of them, deliberately not hidden with no-connect flags. The **count** is checked, so an unexplained change shows up |
| `unexpected extra nets` | A multi-pin net not in the expected map at all. Something was connected that the design does not call for |
| `auto-named (unlabelled) nets` | A net with more than one pin that KiCad had to invent a name for (`Net-(R1-Pad1)`). It means **a missing label**, which on this board must never happen: the label's name is what becomes the silkscreen |
