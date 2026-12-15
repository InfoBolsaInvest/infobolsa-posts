#!/usr/bin/env python3
"""Artes de Natal e Ano Novo 2026/2027."""
import os, random, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT = "../pronto/2026-12-festas"; os.makedirs(OUT, exist_ok=True)
FF = """
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-400-italic.woff2);font-weight:400;font-style:italic}
@font-face{font-family:GV;src:url(fonts_extra/great-vibes-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;font-family:'DM Sans','Inter',sans-serif}
"""
random.seed(7)
def dots(n, color, rmin, rmax, op=(0.25, 0.9), area=(0, 1080, 0, 1350)):
    s = ""
    for _ in range(n):
        x, y = random.uniform(*area[:2]), random.uniform(*area[2:])
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(rmin, rmax):.1f}" fill="{color}" opacity="{random.uniform(*op):.2f}"/>'
    return s
def star(cx, cy, R, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5
        rr = R if i % 2 == 0 else r
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'

# ---------- NATAL: árvore feita de candles ----------
tree = ""
cx, top, rows = 540, 300, 11
for i in range(rows):
    w = 70 + i*52
    y = top + i*46
    h = 30
    up = i % 2 == 0
    col = "url(#gold)" if up else "#1f8a4c"
    # pavio
    tree += f'<rect x="{cx-2}" y="{y-8}" width="4" height="{h+16}" fill="{col}" opacity=".9"/>'
    tree += f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}"/>'
    # bolinhas
    for k in range(2):
        bx = cx + random.choice([-1, 1])*random.uniform(20, w/2-10)
        tree += f'<circle cx="{bx:.0f}" cy="{y+h/2:.0f}" r="7" fill="#fff" opacity=".85"/>'
tree += f'<rect x="{cx-26}" y="{top+rows*46}" width="52" height="40" rx="6" fill="#5a1a10"/>'
glow = f'<circle cx="{cx}" cy="{top-48}" r="90" fill="url(#glow)"/>'
natal_svg = f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE29A"/><stop offset=".5" stop-color="#FFB400"/><stop offset="1" stop-color="#C98500"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#FFE7A3" stop-opacity=".9"/><stop offset="1" stop-color="#FFB400" stop-opacity="0"/></radialGradient></defs>
{dots(160, "#fff", 1.2, 4, (0.15, 0.7))}{glow}{tree}{star(cx, top-48, 52, 21, "url(#gold)")}</svg>'''
natal = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FF}
body{{background:radial-gradient(ellipse at 50% 30%,#B3121F 0%,#7E0A14 45%,#3F040A 100%)}}
.t{{position:absolute;left:0;right:0;top:850px;text-align:center;color:#fff}}
.t .s{{font-family:GV;font-size:120px;color:#FFD36B;line-height:.8}}
.t h1{{font-family:PF;font-weight:900;font-size:190px;letter-spacing:14px;line-height:.95;margin-top:-6px}}
.t p{{font-size:33px;line-height:1.45;color:#FBE3E3;max-width:800px;margin:22px auto 0}}
.lg{{position:absolute;top:70px;left:50%;transform:translateX(-50%);height:84px}}
.ar{{position:absolute;bottom:38px;left:0;right:0;text-align:center;color:#FFD36B;font-size:26px;letter-spacing:2px}}
</style></head><body>{natal_svg}
<img class="lg" src="assets/logo_infobolsa.png">
<div class="t"><div class="s">Feliz</div><h1>NATAL</h1>
<p>Que o seu Natal seja de casa cheia, mesa farta e muita gratidão pelas conquistas desse ano.</p></div>
<div class="ar">@infobolsainvestimentos</div></body></html>'''

# ---------- ANO NOVO: 2027 com gráfico subindo e fogos ----------
def fogos(cx, cy, R, n, col):
    s = ""
    for i in range(n):
        a = 2*math.pi*i/n
        x1, y1 = cx + R*0.25*math.cos(a), cy + R*0.25*math.sin(a)
        x2, y2 = cx + R*math.cos(a), cy + R*math.sin(a)
        s += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".85"/>'
        s += f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="5" fill="{col}"/>'
    return s
pts = [(60, 1230), (180, 1195), (270, 1215), (380, 1140), (470, 1160), (590, 1070), (680, 1090), (800, 990), (900, 950), (1010, 880)]
path = "M" + " L".join(f"{x},{y}" for x, y in pts)
area = path + " L1010,1350 L60,1350 Z"
novo_svg = f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE29A"/><stop offset=".5" stop-color="#FFB400"/><stop offset="1" stop-color="#C98500"/></linearGradient>
<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2ECC71" stop-opacity=".35"/><stop offset="1" stop-color="#2ECC71" stop-opacity="0"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#FFE7A3" stop-opacity="1"/><stop offset="1" stop-color="#FFB400" stop-opacity="0"/></radialGradient></defs>
{dots(120, "#FFD36B", 1, 3.2, (0.2, 0.8))}
{fogos(190, 230, 110, 18, "#FFB400")}{fogos(900, 180, 80, 14, "#2ECC71")}{fogos(110, 520, 50, 12, "#FFE29A")}
<path d="{area}" fill="url(#ar)"/><path d="{path}" fill="none" stroke="#2ECC71" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="1010" cy="880" r="70" fill="url(#glow)"/><circle cx="1010" cy="880" r="14" fill="#fff"/></svg>'''
novo = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FF}
body{{background:radial-gradient(ellipse at 50% 35%,#1E3B35 0%,#162526 45%,#0A1213 100%)}}
.t{{position:absolute;left:0;right:0;top:330px;text-align:center;color:#fff}}
.t .s{{font-family:GV;font-size:110px;color:#fff;line-height:.8}}
.t h1{{font-family:PF;font-weight:900;font-size:330px;line-height:.9;letter-spacing:-6px;background:linear-gradient(135deg,#FFE29A,#FFB400 50%,#C98500);-webkit-background-clip:text;color:transparent;margin-top:6px}}
.t p{{font-size:33px;line-height:1.45;color:#D9E6E3;max-width:780px;margin:18px auto 0}}
.lg{{position:absolute;top:70px;left:50%;transform:translateX(-50%);height:84px}}
.ar{{position:absolute;bottom:38px;left:0;right:0;text-align:center;color:#FFD36B;font-size:26px;letter-spacing:2px}}
</style></head><body>{novo_svg}
<img class="lg" src="assets/logo_infobolsa.png">
<div class="t"><div class="s">Feliz Ano Novo</div><h1>2027</h1>
<p>Que o novo ano venha com saúde, metas cumpridas e um patrimônio cada vez maior.</p></div>
<div class="ar">@infobolsainvestimentos</div></body></html>'''
for nome, h in (("natal", natal), ("ano-novo", novo)):
    open("festa.html", "w").write(h)
    os.system(f"python3 render.py festa.html {OUT}/{nome}.png >/dev/null")
os.remove("festa.html")
