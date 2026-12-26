<p align="right"><a href="README.md"><img src="../../../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 RoverSpine](../../../README.zh.md) › [🔧 硬件](../../README.zh.md) › [🔌 第一块板](../README.zh.md)</sub>

# ✅ 接线核对脚本

> 💡 **一句话**：`check_nets.py` 把图纸里的每个连接，和一份写好的“应该怎么接”清单（`revA_expected_nets.json`）逐条比较，能找出设计软件发现不了的接反、接错。

一个脚本、一张它用来比对的表，以及几条自己生成输入的命令。

## 为什么有这个东西

**ERC 检查的是结构，不是意图**。 假设 `PWM1` 和 `PWM2` 贴到了对方的连接器引脚上：两条网络各自仍然连着 2 个引脚，没有悬空、没有冲突，**ERC 一声不响**，板子照样打样出来，然后左右电机的调速是反的。

封装也一样，而且理由更尖锐。`R1`–`R12` 声明的筛选规则都是 `R_*`，而 **`R_0805_2012Metric` 和 `R_Axial_DIN0207_...` 都匹配它**。ERC 分不出 0805 下拉和通孔串阻，所以把这两组对调能拿到干干净净的 30 / 0。

两者的解法都是把它与一张写下来的表做**字符串比对**。**用眼睛读原理图正是错误进来的途径，做成字符串比对才是抓住它的途径**。

## 用法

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

`ALL PASS` 时返回 0，否则返回 1。脚本只用标准库，不需要装 KiCad 也不需要装任何包。

**网表本身不提交**（`*.net` 已在 gitignore 里）：它是生成物，随时能从原理图重新导出。提交的是它的来源（原理图）、期望表和脚本。

## ERC 和 DRC 也从这里跑

**永远不要从 GUI 面板上读这些数字**。 KiCad 的 ERC 面板不会因为规则严重性变了就自己重跑，它继续显示上一次的结果——这是正确行为，而且在屏幕上和一次新的运行长得一模一样。

`kicad-cli` 随 KiCad 一起安装。这台机器上（10.0.6）它在 `%LOCALAPPDATA%\Programs\KiCad\10.0\bin\kicad-cli.exe`——**不在** `Program Files`，也不在 `PATH` 上。

```bash
cd hardware/stage1-signal-adapter/kicad

# ERC——有违规时返回非零
"$KICAD_CLI" sch erc --severity-error --exit-code-violations \
    -o erc.rpt RoverSpine_Signal_Adapter_RevA.kicad_sch

# DRC——等布局存在之后
"$KICAD_CLI" pcb drc --severity-error --exit-code-violations \
    -o drc.rpt RoverSpine_Signal_Adapter_RevA.kicad_pcb
```

两份报告都是生成物，不提交。

**按出问题的值分组，不要按规则名分组**。 按规则统计只会得到 `14 [footprint_filter]`，它把唯一要紧的区分藏了起来：**多少个是"没有封装"，多少个是"封装错了"**。

```bash
grep -o "^\[[a-z_]*\]" erc.rpt | sort | uniq -c          # 每条规则各多少条
grep "footprint_filter" erc.rpt \
  | sed 's/.*已分配封装 //;s/ 与封装筛选规则.*//' | sort | uniq -c   # 到底是哪些封装
```

### 期望数字

| 什么时候 | ERC | 组成 |
|---|---|---|
| 原理图完工，**封装未分配** | **44 / 0** | 30 `pin_not_connected` + 14 `footprint_filter` |
| 十四个封装全部分配且匹配之后 | **30 / 0** | 30 `pin_not_connected` |

那 30 条是 2×20 排针上没用到的引脚——设计如此，而且有意不用 no-connect 标记藏起来。那 14 条是还没有封装的符号：**空的封装字段和任何别的值一样参与比对，而空不匹配任何规则**，所以这个计数是一张会自己清空的待办表。

**完成判据是两项**： ERC 正好 `30 / 0`，**并且** `check_nets.py` 连封装那一段一起 `ALL PASS`。

## 两个值得知道的约定

**电阻按编号比，不按引脚号比**。 电阻是对称的，哪一脚是 1 号取决于符号在图上转了多少度。要求"`R1` 的 1 脚在 Pi 侧"是在检查画图的朝向而不是电路，会把一个电气上完全正确的原理图判成失败。而"电阻接错了两个网络"仍然抓得到——它会从一个网络里消失、在另一个网络里冒出来。连接器引脚**是**按 `REF-PIN` 比的，因为信号落在哪个物理针上正是这块板的全部意义。

**网络名前导的 `/` 会被去掉**。 局部标签带图页路径（`/PWM1`），电源符号是全局网络、不带（`GND`）。单页设计里无所谓，这里统一掉——但一旦有多页图就会遇上。

## 脚本还会报什么

| 行 | 含义 |
|---|---|
| `single-pin unconnected nets` | 没用到的连接器引脚。J1 上这是预期行为，30 个，有意不用 no-connect 藏起来。**计数**会被检查，所以无法解释的变化会显形 |
| `unexpected extra nets` | 一条多引脚网络，完全不在期望表里。说明接了设计上没有要求的东西 |
| `auto-named (unlabelled) nets` | 一条引脚数大于 1、KiCad 不得不替它编名字的网络（`Net-(R1-Pad1)`）。它意味着**少了一个标签**，而这在这块板上绝不能发生：标签的名字就是丝印的名字 |
