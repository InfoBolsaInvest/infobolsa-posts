#!/usr/bin/env python3
"""Natal: fundo vermelho, bolas douradas penduradas (mesmo acabamento do Ano Novo)."""
import os, random, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from gen_festas2 import FF  # fontes
random.seed(11)
def bola(cx, cy, r, fio_top, cor, blur=0):
    g = {"ouro": ("#FFF3C4", "#E9B949", "#8E6411"), "verm": ("#FF8A94", "#D61F33", "#6E0A12"), "bran": ("#FFFFFF", "#E9E4DA", "#A99F8C")}[cor]
    gid = f"g{cx}{cy}"
    f = f' filter="url(#b{blur})"' if blur else ""
    return (f'<defs><radialGradient id="{gid}" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="{g[0]}"/><stop offset=".45" stop-color="{g[1]}"/><stop offset="1" stop-color="{g[2]}"/></radialGradient></defs>'
            f'<g{f}><line x1="{cx}" y1="{fio_top}" x2="{cx}" y2="{cy-r-18}" stroke="#E9B949" stroke-width="2.5" opacity=".8"/>'
            f'<rect x="{cx-r*0.22:.0f}" y="{cy-r-22:.0f}" width="{r*0.44:.0f}" height="{r*0.22+6:.0f}" rx="5" fill="url(#cap)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})"/>'
            f'<ellipse cx="{cx-r*0.35:.0f}" cy="{cy-r*0.4:.0f}" rx="{r*0.22:.0f}" ry="{r*0.13:.0f}" fill="#fff" opacity=".55" transform="rotate(-35 {cx-r*0.35:.0f} {cy-r*0.4:.0f})"/></g>')
def floco(cx, cy, R, op):
    s = ""
    for i in range(6):
        a = i*math.pi/3
        x2, y2 = cx+R*math.cos(a), cy+R*math.sin(a)
        s += f'<line x1="{cx}" y1="{cy}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#fff" stroke-width="2" opacity="{op}"/>'
        for t in (0.55,):
            bx, by = cx+R*t*math.cos(a), cy+R*t*math.sin(a)
            for d in (-0.6, 0.6):
                s += f'<line x1="{bx:.0f}" y1="{by:.0f}" x2="{bx+R*0.25*math.cos(a+d):.0f}" y2="{by+R*0.25*math.sin(a+d):.0f}" stroke="#fff" stroke-width="2" opacity="{op}"/>'
    return s
bokeh = "".join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1350):.0f}" r="{random.uniform(25,80):.0f}" fill="#FFD27A" opacity="{random.uniform(.06,.18):.2f}" filter="url(#b8)"/>' for _ in range(22))
spark = "".join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1350):.0f}" r="{random.uniform(1,3):.1f}" fill="#FFE7B0" opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(120))
flocos = floco(120, 560, 40, .35) + floco(960, 640, 30, .3) + floco(90, 1060, 26, .25) + floco(1000, 1180, 44, .3)
svg = f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><filter id="b8"><feGaussianBlur stdDeviation="8"/></filter><filter id="b4"><feGaussianBlur stdDeviation="4"/></filter>
<linearGradient id="cap" x1="0" x2="1"><stop offset="0" stop-color="#8E6411"/><stop offset=".5" stop-color="#FFE29A"/><stop offset="1" stop-color="#8E6411"/></linearGradient></defs>
{bokeh}{spark}{flocos}
{bola(150, 300, 95, 0, "ouro", 4)}{bola(330, 170, 60, 0, "bran")}{bola(760, 210, 70, 0, "ouro")}{bola(940, 380, 110, 0, "verm", 4)}
{bola(110, 1230, 120, 1090, "verm", 4)}{bola(1000, 1250, 90, 1110, "ouro", 4)}</svg>'''
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FF}
body{{background:radial-gradient(ellipse at 50% 45%,#B01423 0%,#850B17 45%,#45040B 100%)}}
.lg{{position:absolute;top:84px;left:50%;transform:translateX(-50%);height:80px}}
.gold{{background:linear-gradient(180deg,#FFF0C2 0%,#F2C14E 45%,#B8860B 100%);-webkit-background-clip:text;color:transparent}}
.f{{position:absolute;top:400px;left:0;right:0;text-align:center;font-family:GV;font-size:170px;line-height:1}}
.n{{position:absolute;top:500px;left:0;right:0;text-align:center;font-family:PF;font-weight:400;font-size:330px;line-height:1;letter-spacing:-2px}}
.d{{position:absolute;top:880px;left:0;right:0;text-align:center;font-family:PF;font-size:36px;letter-spacing:18px;color:#F2C14E}}
.d::before,.d::after{{content:"";display:inline-block;width:90px;height:2px;background:#F2C14E;vertical-align:middle;margin:0 24px 0 6px}}
.msg{{position:absolute;top:975px;left:0;right:0;text-align:center;font-size:31px;line-height:1.5;color:#FBE3E3}}
.msg b{{color:#FFD36B}}
.ar{{position:absolute;top:1100px;left:0;right:0;text-align:center;font-size:27px;color:#F2C14E;font-style:italic;letter-spacing:1px}}
</style></head><body>{svg}
<img class="lg" src="assets/logo_infobolsa.png">
<div class="f gold">feliz</div><div class="n gold">Natal</div><div class="d">25 DEZ</div>
<div class="msg">Que neste Natal a sua casa esteja cheia de <b>amor</b>,<br>a mesa farta e o coração em <b>paz.</b></div>
<div class="ar">@infobolsainvestimentos</div></body></html>'''
open("festa.html", "w").write(html)
os.system("python3 render.py festa.html ../pronto/2026-12-festas/natal.png >/dev/null"); os.remove("festa.html")
