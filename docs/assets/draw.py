"""Draws every illustration in this folder, once in English and once in Chinese.

Run from anywhere:  python docs/assets/draw.py
Needs only the Python standard library.
"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

INK, SOFT, LINE, PANEL = "#1F2A44", "#5B6780", "#C9D3E3", "#F6F9FE"
BLUE, GREEN, ORANGE, RED, STEEL = "#2F80ED", "#27AE60", "#F2994A", "#E5484D", "#AEB9CB"
FONT = "'Segoe UI',Roboto,'Helvetica Neue',Arial,'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif"


# ---------------------------------------------------------------- basic shapes

def text(x, y, s, size=18, color=INK, anchor="middle", bold=False):
    weight = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}>{s}</text>'


def label(x, y, title, note, anchor="middle", color=INK):
    return text(x, y, title, 19, color, anchor, True) + text(x, y + 23, note, 16, SOFT, anchor)


def rect(x, y, w, h, fill, r=6, stroke="none", sw=2, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circle(x, y, r, fill="none", stroke="none", sw=2, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, color=SOFT, sw=2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'


def path(d, color=INK, sw=3, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def tick(x, y, s=1.0, color=GREEN):
    return circle(x, y, 13 * s, color) + path(f"M{x-6*s} {y} l{4.5*s} {5*s} l{8*s} {-9*s}", "#fff", 3 * s)


def cross(x, y, s=1.0, color=RED):
    return circle(x, y, 13 * s, color) + path(f"M{x-5*s} {y-5*s} l{10*s} {10*s} M{x+5*s} {y-5*s} l{-10*s} {10*s}", "#fff", 3 * s)


def arrow(x1, y1, x2, y2, color, sw=6):
    a = math.atan2(y2 - y1, x2 - x1)
    h = sw * 2.4
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    px, py = h * 0.7 * math.sin(a), -h * 0.7 * math.cos(a)
    head = f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{color}"/>'
    return line(x1, y1, f"{bx:.1f}", f"{by:.1f}", color, sw) + head


def save(name, lang, w, h, title, body, panel=True):
    bg = rect(1, 1, w - 2, h - 2, PANEL, 18, LINE, 2) if panel else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
           f'font-family="{FONT}"><title>{title}</title>{bg}{body}</svg>\n')
    out = HERE / (f"{name}.{lang}.svg" if lang else f"{name}.svg")
    out.write_text(svg, encoding="utf-8", newline="\n")
    print("wrote", out.name)


def progress(lang, title, stops, here, say):
    """A road of milestones. Each stop is (line 1, line 2, "done" | "doing" | "todo")."""
    gap = 840 / (len(stops) - 1)
    b = rect(30, 98, 940, 44, "#46536E", 22) + line(56, 120, 944, 120, "#fff", 3, 'stroke-dasharray="16 14" opacity="0.55"')
    for i, (one, two, state) in enumerate(stops):
        x = round(80 + i * gap, 1)
        color = {"done": GREEN, "doing": ORANGE, "todo": LINE}[state]
        b += circle(x, 120, 31, PANEL) + circle(x, 120, 23, GREEN if state == "done" else "#fff", color, 7)
        if state == "done":
            b += path(f"M{x-10} 120 l7 8 l14 -16", "#fff", 5)
        elif state == "doing":
            b += "".join(circle(x + dx, 120, 3.5, ORANGE) for dx in (-10, 0, 10))
        ink = SOFT if state == "todo" else INK
        b += text(x, 178, one, 17, ink, bold=True) + text(x, 200, two, 17, ink, bold=True)
    x = round(80 + here * gap, 1)
    b += line(x, 82, x, 30, INK, 4) + path(f"M{x} 30 l34 11 l-34 11 z", ORANGE, 2, ORANGE)
    left = here > len(stops) / 2
    b += text(x - 16 if left else x + 46, 56, say, 20, INK, "end" if left else "start", True)
    save("progress", lang, 1000, 226, title, b)


def folder(name, color, inner):
    b = path("M30 52 q0 -14 14 -14 h52 l16 18 h84 q14 0 14 14 v84 q0 14 -14 14 h-152 q-14 0 -14 -14 z", color, 0, color)
    save(f"folder-{name}", "", 240, 190, name, b + rect(30, 70, 180, 98, "#fff", 14, color, 5) + inner, panel=False)




# ---------------------------------------------------------------- pictures

def box(x, y, w, h, title, lines, color):
    b = rect(x, y, w, h, "#fff", 14, color, 4) + text(x + w / 2, y + 36, title, 20, color, bold=True)
    return b + "".join(text(x + w / 2, y + 66 + 25 * i, s, 17) for i, s in enumerate(lines))


def spine(lang):
    t = {"en": dict(title="The Raspberry Pi is the brain, RoverSpine is the spine, the motors are the muscles",
                    a=("Brain", ["Raspberry Pi 5", "runs my Python code"]), b=("Spine", ["RoverSpine boards", "this repository"]),
                    c=("Muscles", ["motor driver", "and four motors"]), down="go, stop, turn", up="wheel speed, battery level",
                    r1="Reflex: if the brain freezes, the board itself stops the motors", r2="Solid lines: the first board, being designed now.  Dashed lines: planned for later boards."),
         "zh": dict(title="树莓派是大脑，RoverSpine 是脊髓，电机是肌肉",
                    a=("大脑", ["树莓派 5", "运行我写的 Python 程序"]), b=("脊髓", ["RoverSpine 电路板", "就是这个仓库"]),
                    c=("肌肉", ["电机驱动板", "和四个电机"]), down="前进、停止、转弯", up="轮速、电池电量",
                    r1="反射：大脑死机时，电路板自己让电机停下", r2="实线：正在设计的第一块板。虚线：以后的板子要做的事。")}[lang]
    dash = 'stroke-dasharray="10 9"'
    b = box(40, 90, 230, 130, *t["a"], BLUE) + box(385, 90, 230, 130, *t["b"], ORANGE) + box(730, 90, 230, 130, *t["c"], GREEN)
    for x in (280, 625):
        b += arrow(x, 125, x + 95, 125, INK, 5)
        b += line(x + 8, 188, x + 95, 188, SOFT, 4, dash) + path(f"M{x+16} 180 l-10 8 l10 8", SOFT, 4)
    b += text(500, 50, "→  " + t["down"], 19, INK, bold=True) + text(500, 72 - 0, "", 1)
    b += text(500, 252, "←  " + t["up"], 18, SOFT, bold=True)
    b += path("M845 224 v62 h-345 v-0", RED, 4, "none", dash) + path("M500 286 v-18", RED, 4, "none", dash) + path("M837 234 l8 -10 l8 10", RED, 4)
    b += text(500, 318, t["r1"], 19, RED, bold=True) + text(500, 352, t["r2"], 16, SOFT)
    save("spine", lang, 1000, 376, t["title"], b)


def adapter(lang):
    t = {"en": dict(title="Before: ten loose wires. After: one small board and two ribbon cables", now="Today", new="With the first board",
                    pi="Raspberry Pi", dr="Motor driver", bd="Board", n1="Ten separate wires, held only by friction.", n2="Shaking can pull one out, and one wrong hole", n3="(5 V instead of 3.3 V) destroys the driver.",
                    m1="Two ribbon cables and a small board.", m2="The plug to the driver fits only one way round,", m3="and the 3.3 V path is fixed in copper."),
         "zh": dict(title="之前：十根散线。之后：一块小板加两根排线", now="现在", new="换上第一块板之后",
                    pi="树莓派", dr="电机驱动板", bd="转接板", n1="十根单独的线，只靠摩擦力插着。", n2="车一振动就可能松脱；而且只要插错一个孔", n3="（5 V 当成 3.3 V），驱动板就会烧坏。",
                    m1="两根排线，加一块小板。", m2="通往驱动板的插头只能朝一个方向插入，", m3="3.3 V 的通路固定在铜箔里。")}[lang]
    b = line(500, 30, 500, 340, LINE, 3)
    b += cross(50, 44) + text(74, 51, t["now"], 22, INK, "start", True) + tick(550, 44) + text(574, 51, t["new"], 22, INK, "start", True)
    cols = [RED, ORANGE, "#F2C94C", GREEN, BLUE, "#9B51E0", "#8D6E63", INK, STEEL, "#EB5F9B"]
    for i, c in enumerate(cols):
        y1, y2, k = 92 + i * 13, 92 + ((i * 7) % 10) * 13, 30 + (i * 17) % 40
        b += path(f"M160 {y1} C {200+k} {y1-28+k}, {290-k} {y2+30-k}, 340 {y2}", c, 4)
    b += rect(40, 78, 120, 146, BLUE, 12) + text(100, 157, t["pi"], 18, "#fff", bold=True)
    b += rect(340, 78, 120, 146, GREEN, 12) + text(400, 157, t["dr"], 18, "#fff", bold=True)
    b += rect(660, 122, 75, 58, STEEL, 2) + rect(815, 130, 45, 42, STEEL, 2)
    b += "".join(line(660, y, 735, y, "#fff", 2) for y in range(130, 180, 8)) + "".join(line(815, y, 860, y, "#fff", 2) for y in range(138, 172, 8))
    b += line(660, 124, 735, 124, RED, 4) + line(815, 132, 860, 132, RED, 4)
    b += rect(540, 78, 120, 146, BLUE, 12) + text(600, 157, t["pi"], 18, "#fff", bold=True)
    b += rect(735, 104, 80, 94, ORANGE, 8) + text(775, 157, t["bd"], 17, "#fff", bold=True)
    b += rect(860, 78, 110, 146, GREEN, 12) + text(915, 157, t["dr"], 17, "#fff", bold=True)
    for i in (1, 2, 3):
        b += text(40, 236 + 27 * i, t[f"n{i}"], 17, INK, "start") + text(540, 236 + 27 * i, t[f"m{i}"], 17, INK, "start")
    save("adapter", lang, 1000, 350, t["title"], b)


def signal(lang):
    t = {"en": dict(title="The path of one signal through the board", a="Pi pin", b="Driver pin", s="Series resistor, 33 Ω", s2="softens the signal and protects both ends",
                    p="Pull-down resistor, 10 kΩ", p2="holds the line at “off” while nobody is driving it", g="Ground (0 V)", n="The board has six identical copies of this, one per motor signal."),
         "zh": dict(title="一路信号穿过电路板的路径", a="树莓派引脚", b="驱动板引脚", s="串联电阻，33 Ω", s2="让信号更平缓，保护两端的器件",
                    p="下拉电阻，10 kΩ", p2="没人发信号时，让这条线保持在“关”", g="地（0 V）", n="板上有六份相同的电路，每路电机信号一份。")}[lang]
    b = rect(40, 80, 150, 70, BLUE, 12) + text(115, 122, t["a"], 19, "#fff", bold=True) + rect(810, 80, 150, 70, GREEN, 12) + text(885, 122, t["b"], 19, "#fff", bold=True)
    b += line(190, 115, 320, 115, INK, 5) + line(440, 115, 800, 115, INK, 5) + rect(320, 97, 120, 36, "#fff", 4, ORANGE, 5) + path("M788 106 l12 9 l-12 9", INK, 5)
    b += text(380, 60, t["s"], 19, ORANGE, bold=True) + text(380, 84, t["s2"], 16, SOFT)
    b += circle(620, 115, 7, INK) + line(620, 115, 620, 160, INK, 5) + rect(602, 160, 36, 80, "#fff", 4, "#9B51E0", 5) + line(620, 240, 620, 268, INK, 5)
    b += line(590, 268, 650, 268, INK, 5) + line(602, 280, 638, 280, INK, 5) + line(613, 292, 627, 292, INK, 5) + text(664, 288, t["g"], 16, SOFT, "start")
    b += text(660, 194, t["p"], 19, "#9B51E0", "start", True) + text(660, 218, t["p2"], 16 if lang == "zh" else 15, SOFT, "start")
    b += text(40, 250, t["n"].split("，")[0] + "，" if lang == "zh" else "The board has six identical copies", 17, INK, "start", True)
    b += text(40, 276, t["n"].split("，")[1] if lang == "zh" else "of this, one per motor signal.", 17, INK, "start", True)
    save("signal", lang, 1000, 316, t["title"], b)


def roads(lang):
    s = {"en": [("Learn", "the basics"), ("Signal", "adapter"), ("Status", "lights"), ("Safety", "co-processor"), ("Power", "supply"), ("Motor", "driver"), ("All in", "one board")],
         "zh": [("学会", "基本功"), ("信号", "转接板"), ("状态", "指示板"), ("安全", "协处理器"), ("电源", "板"), ("电机", "驱动板"), ("合成", "一块主板")]}[lang]
    progress(lang, {"en": "The seven stages of RoverSpine", "zh": "RoverSpine 的七个阶段"}[lang], [(*a, b) for a, b in zip(s, ["doing"] * 2 + ["todo"] * 5)], 1,
             {"en": "Here now: stages 0 and 1, no board made yet", "zh": "现在在这里：第 0 和第 1 阶段，还没有做出实物板"}[lang])


def board_road(lang):
    """The steps of board 1. Same drawing as the main road, saved under its own name."""
    global save
    s = {"en": [("Circuit", "drawing"), ("Part", "outlines"), ("Copper", "layout"), ("Factory", "order"), ("Solder", "and test"), ("Drive", "with it")],
         "zh": [("画", "电路图"), ("选定", "元件封装"), ("画", "铜箔走线"), ("工厂", "打样"), ("焊接", "和测试"), ("装车", "行驶")]}[lang]
    keep = save
    save = lambda name, *a, **k: keep("board-1", *a, **k)
    progress(lang, {"en": "The steps of the first board", "zh": "第一块板的步骤"}[lang], [(*a, b) for a, b in zip(s, ["done", "done", "doing"] + ["todo"] * 3)], 2,
             {"en": "Here now: parts placed, copper lines next", "zh": "现在在这里：元件已摆好，接下来画铜线"}[lang])
    save = keep


def folders():
    folder("docs", BLUE, rect(62, 88, 52, 62, "#DCE9FD", 5) + rect(126, 88, 52, 62, "#DCE9FD", 5) + "".join(line(x, y, x + 32, y, BLUE, 4) for x in (72, 136) for y in (103, 118, 133)))
    folder("hardware", GREEN, rect(66, 86, 108, 66, "#D7F2E1", 6, GREEN, 4) + "".join(circle(x, y, 4, GREEN) for x in (80, 92) for y in (98, 112, 126, 140)) + path("M96 98 h26 l12 14 h22 M96 126 h34 l10 14 h16", GREEN, 4) + rect(150, 104, 12, 44, GREEN, 2))
    folder("firmware", ORANGE, rect(92, 94, 56, 50, ORANGE, 6) + "".join(line(x, y, x + 12, y, ORANGE, 5) for x in (76, 152) for y in (104, 119, 134)) + text(120, 125, "01", 20, "#fff", bold=True))


if __name__ == "__main__":
    for language in ("en", "zh"):
        spine(language)
        adapter(language)
        signal(language)
        roads(language)
        board_road(language)
    folders()
