<p align="right"><a href="LICENSE.zh.md"><img src="docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 RoverSpine](README.md)</sub>

# ⚖️ Licensing

This repository contains two different kinds of work, and they are licensed
differently because one licence does not fit both.

| What | Licence | Full text |
| --- | --- | --- |
| Hardware designs: schematics, PCB layouts, KiCad projects, Gerbers, board BOMs | **CERN-OHL-S-2.0** | [`docs/licenses/CERN-OHL-S-v2.txt`](docs/licenses/CERN-OHL-S-v2.txt) |
| Firmware, scripts, and tooling | **MIT** | [`docs/licenses/MIT.txt`](docs/licenses/MIT.txt) |
| Documentation, devlogs, and photographs | **MIT** | [`docs/licenses/MIT.txt`](docs/licenses/MIT.txt) |

Copyright (c) 2026 Andy Chen.

## Why two licences

MIT was written for software. It never defines what "source" means for a
circuit board — is it the schematic, the layout, the Gerbers? — and it says
nothing about the patent questions that hardware raises. CERN-OHL-S was written
by CERN specifically for open hardware, and it answers both.

**CERN-OHL-S is the strongly reciprocal variant:** anyone who makes or
distributes a product based on these designs, or a modified version of them,
has to release their design source under the same terms. That is a deliberate
choice. These boards exist to be learned from.

## Safety disclaimer

> [!CAUTION]
> Neither licence provides any warranty, and neither provides any warranty of
> **physical safety** in particular.
>
> This project designs circuits that carry lithium-polymer battery current and,
> in later stages, switching power supplies and motor H-bridges. A design
> published here may be untested, may be a revision that was later found to be
> wrong, or may be correct only for the specific rover it was built for.
>
> Anyone reproducing this work is responsible for their own wiring, battery
> handling, fusing, thermal design, and test procedure.
