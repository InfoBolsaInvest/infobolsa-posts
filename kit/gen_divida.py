#!/usr/bin/env python3
"""Post único: dívida bruta do governo geral em % do PIB (BCB, série 13762), dez/2006 a out/2026."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

V = [float(x) for x in open("dados/divida_bcb13762.txt").read().split(",")]
N = len(V)  # índice 0 = dez/2006


def idx(ano, mes):
    return (ano - 2006) * 12 + mes - 12


X0, X1, Y0, Y1 = 150, 990, 700, 1200   # área do gráfico
YMIN, YMAX = 45, 92
px = lambda i: X0 + (X1 - X0) * i / (N - 1)
py = lambda v: Y1 - (Y1 - Y0) * (v - YMIN) / (YMAX - YMIN)

# linha colorida: verde quando a média de 3 meses cai, vermelho quando sobe
seg = ""
for i in range(1, N):
    a = sum(V[max(0, i - 3):i]) / len(V[max(0, i - 3):i])
    b = sum(V[max(0, i - 2):i + 1]) / len(V[max(0, i - 2):i + 1])
    cor = "#c0392b" if b >= a else "#0f9d58"
    seg += f'<line x1="{px(i-1):.1f}" y1="{py(V[i-1]):.1f}" x2="{px(i):.1f}" y2="{py(V[i]):.1f}" stroke="{cor}" stroke-width="7" stroke-linecap="round"/>'

grid = ""
for g in (50, 60, 70, 80, 90):
    grid += (f'<line x1="{X0}" x2="{X1}" y1="{py(g):.1f}" y2="{py(g):.1f}" stroke="#e3ece7" stroke-width="2"/>'
             f'<text x="{X0-18}" y="{py(g)+9:.1f}" text-anchor="end" class="ax">{g}%</text>')
anos = ""
for a in range(2008, 2027, 3):
    anos += f'<text x="{px(idx(a,1)):.1f}" y="{Y1+44}" text-anchor="middle" class="ax">{a}</text>'

# mandatos
FOTOS = {"Lula 2": "assets/lula.jpg", "Dilma": "assets/dilma.jpg", "Temer": "assets/temer.jpg", "Bolsonaro": "assets/jair.jpg", "Lula 3": "assets/lula.jpg"}
M = [("Lula 2", idx(2006, 12), idx(2010, 12)), ("Dilma", idx(2011, 1), idx(2016, 8)), ("Temer", idx(2016, 9), idx(2018, 12)),
     ("Bolsonaro", idx(2019, 1), idx(2022, 12)), ("Lula 3", idx(2023, 1), N - 1)]
mand = ""
fotos = []
for k, (n, a, b) in enumerate(M):
    if k:
        mand += f'<line x1="{px(a):.1f}" x2="{px(a):.1f}" y1="{Y0-60}" y2="{Y1}" stroke="#9aaba6" stroke-width="2" stroke-dasharray="8 8"/>'
    cx = (px(a)+px(b))/2
    mand += f'<text x="{cx:.1f}" y="{Y0-80}" text-anchor="middle" class="mn">{n}</text>'
    fotos.append((cx, n))

# marcações
def nota(i, txt, dx, dy, anchor="middle"):
    x, y = px(i), py(V[i])
    return (f''
            f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anchor}" class="nt">{txt}</text>')

im = V.index(max(V))
notas = (nota(idx(2009, 11), "Crise de 2008", 0, -32)
         + nota(idx(2015, 9), "Recessão de 2015", 24, 30, "start")
         + nota(im, "Pandemia: 87,66%", -24, 6, "end"))
ult = f'<circle cx="{px(N-1):.1f}" cy="{py(V[-1]):.1f}" r="11" fill="#c0392b"/>'

svg = (f'<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">'
       f'{grid}{anos}{mand}{seg}{notas}{ult}</svg>')

EXTRA = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:235px;font-weight:400;font-size:62px;line-height:1.1;letter-spacing:-1.5px;color:#162526}
.t b{font-weight:700}
.sb{position:absolute;left:84px;right:84px;top:385px;font-size:29px;color:#3f5552}
.ax{font-family:Poppins;font-size:24px;fill:#7b8f8a}
.mn{font-family:Poppins;font-size:26px;font-weight:700;fill:#162526}
.nt{font-family:Poppins;font-size:27px;font-weight:700;fill:#c0392b;paint-order:stroke;stroke:#fff;stroke-width:8px}
.vl{position:absolute;right:70px;background:#c0392b;color:#fff;font-weight:700;font-size:40px;border-radius:16px;padding:8px 18px}
.vl small{display:block;font-size:20px;font-weight:500;opacity:.9}
.ph{position:absolute;width:96px;height:96px;border-radius:50%;overflow:hidden;border:4px solid #fff;box-shadow:0 6px 16px rgba(22,37,38,.18);background:#162526;color:#FFB400;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center}
.ph img{width:100%;height:100%;object-fit:cover;object-position:center 15%}
.lg{position:absolute;left:84px;top:1270px;font-size:25px;color:#3f5552;display:flex;gap:34px}
.lg i{display:inline-block;width:34px;height:7px;border-radius:4px;vertical-align:middle;margin-right:10px}
"""
h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
     f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
vl_top = py(V[-1]) - 130
phs = ""
for cx, n in fotos:
    f = FOTOS[n]
    inner = f'<img src="{f}">' if os.path.exists(f) else "".join(w[0] for w in n.split()[:1])
    phs += f'<div class="ph" style="left:{cx-48:.0f}px;top:{Y0-205}px">{inner}</div>'

html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{EXTRA}</style></head>'
        f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}'
        f'<div class="t">Como a <b>dívida pública do Brasil</b> cresceu em 20 anos</div>'
        f'<div class="sb">Dívida bruta do governo, em % do PIB</div>'
        f'{svg}{phs}<div class="vl num" style="top:{vl_top:.0f}px">83,70%<small>out/2026</small></div>'
        f'<div class="lg"><span><i style="background:#c0392b"></i>Subindo</span><span><i style="background:#0f9d58"></i>Caindo</span></div>'
        f'{SCRIPT}</body></html>')
open("div.html", "w").write(html)
