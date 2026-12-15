#!/usr/bin/env python3
"""Natal e Ano Novo no estilo das referências do Douglas."""
import os, random, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT = "../pronto/2026-12-festas"; os.makedirs(OUT, exist_ok=True)
FF = """
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:PF;src:url(fonts_extra/playfair-display-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:GV;src:url(fonts_extra/great-vibes-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;font-family:'DM Sans','Inter',sans-serif}
"""
random.seed(3)
def star_pts(cx, cy, R, r, rot=0):
    p = []
    for i in range(10):
        a = -math.pi/2 + rot + i*math.pi/5
        rr = R if i % 2 == 0 else r
        p.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return " ".join(p)
def balloon_star(cx, cy, R, rot=0, blur=0):
    f = f' filter="url(#b{blur})"' if blur else ""
    return (f'<g{f}><polygon points="{star_pts(cx, cy, R, R*0.5, rot)}" fill="url(#sg)" stroke="#B8860B" stroke-width="{R*0.05:.1f}" stroke-linejoin="round"/>'
            f'<polygon points="{star_pts(cx-R*0.12, cy-R*0.15, R*0.55, R*0.27, rot)}" fill="#FFF6D6" opacity=".45"/></g>')

# ================= ANO NOVO =================
spark = ""
for _ in range(140):
    x, y = random.uniform(0, 1080), random.uniform(0, 1350)
    spark += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1, 3.5):.1f}" fill="#fff" opacity="{random.uniform(.3, .9):.2f}"/>'
bokeh = "".join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1350):.0f}" r="{random.uniform(30,90):.0f}" fill="#fff" opacity="{random.uniform(.15,.4):.2f}" filter="url(#b8)"/>' for _ in range(22))
fw = ""
for cx, cy, R in ((180, 860, 120), (930, 1010, 90), (860, 700, 70)):
    for i in range(36):
        a = 2*math.pi*i/36
        fw += f'<line x1="{cx+R*.2*math.cos(a):.0f}" y1="{cy+R*.2*math.sin(a):.0f}" x2="{cx+R*math.cos(a):.0f}" y2="{cy+R*math.sin(a):.0f}" stroke="#C9CED6" stroke-width="2" opacity=".55"/>'
svg_an = f'''<svg width="1080" height="1350" style="position:absolute;inset:0">
<defs><radialGradient id="sg" cx=".35" cy=".3"><stop offset="0" stop-color="#FFF3C4"/><stop offset=".45" stop-color="#F2C14E"/><stop offset="1" stop-color="#A9740F"/></radialGradient>
<filter id="b8"><feGaussianBlur stdDeviation="8"/></filter><filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b3"><feGaussianBlur stdDeviation="2.5"/></filter></defs>
{bokeh}{fw}{spark}
{balloon_star(150, 150, 150, 0.25, 6)}{balloon_star(930, 120, 110, -0.2)}{balloon_star(150, 1090, 120, 0.15, 3)}{balloon_star(1010, 1180, 150, -0.3, 6)}</svg>'''
novo = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FF}
body{{background:radial-gradient(ellipse at 50% 45%,#FFFFFF 0%,#F2F3F5 45%,#D9DCE1 100%)}}
.lg{{position:absolute;top:170px;left:50%;transform:translateX(-50%)}}
.lg img{{height:80px;display:block}}
.gold{{background:linear-gradient(180deg,#E9C46A 0%,#C9962B 45%,#8E6411 100%);-webkit-background-clip:text;color:transparent}}
.f{{position:absolute;top:330px;left:0;right:0;text-align:center;font-family:GV;font-size:150px;line-height:1;z-index:2}}
.a{{position:absolute;top:400px;left:0;right:0;text-align:center;font-family:PF;font-weight:400;font-size:330px;line-height:.9;letter-spacing:-4px}}
.n{{position:absolute;top:680px;left:0;right:0;text-align:center;font-family:PF;font-weight:400;font-size:330px;line-height:.9;letter-spacing:6px}}
.msg{{position:absolute;top:1010px;left:0;right:0;text-align:center;font-size:30px;line-height:1.5;color:#5b5b5b}}
.msg b{{color:#A9740F;font-weight:700}}
.ar{{position:absolute;top:1135px;left:0;right:0;text-align:center;font-size:27px;color:#A9740F;letter-spacing:1px;font-style:italic}}
</style></head><body>{svg_an}
<div class="lg"><img src="assets/logo_infobolsa_claro.png"></div>
<div class="f gold">feliz</div><div class="a gold">Ano</div><div class="n gold">Novo</div>
<div class="msg">Que 2027 venha completo de saúde, <b>metas cumpridas</b><br>e um patrimônio cada vez maior.</div>
<div class="ar">@infobolsainvestimentos</div></body></html>'''

# ================= NATAL =================
def tree():
    s = '<g>'
    cx = 820
    layers = [(210, 260, 160), (330, 380, 220), (470, 520, 290), (620, 690, 350), (780, 880, 400), (950, 1080, 440), (1120, 1300, 470)]
    for i, (ytop, ybot, w) in enumerate(layers):
        s += f'<path d="M{cx},{ytop-60} L{cx+w},{ybot} Q{cx},{ybot-40} {cx-w},{ybot} Z" fill="url(#tg)"/>'
        # pontas de galho
        for k in range(14):
            px = cx - w + 2*w*k/13
            s += f'<path d="M{px:.0f},{ybot-22} l14,30 l14,-30 Z" fill="#0F4D22" opacity=".9"/>'
    # guirlandas vermelhas
    for i, (y0, amp) in enumerate([(300, 120), (470, 190), (650, 260), (840, 330), (1040, 380), (1230, 420)]):
        x1, x2 = cx - amp - 40, cx + amp + 60
        s += f'<path d="M{x1},{y0-50} Q{cx},{y0+70} {x2},{y0-10}" fill="none" stroke="#C8102E" stroke-width="16" stroke-dasharray="3 5" stroke-linecap="round"/>'
        s += f'<path d="M{x1},{y0-50} Q{cx},{y0+70} {x2},{y0-10}" fill="none" stroke="#FF5A6E" stroke-width="5" opacity=".7"/>'
    # bolas
    for _ in range(26):
        lv = random.randint(1, 6)
        ytop, ybot, w = layers[lv]
        y = random.uniform(ytop+10, ybot-40)
        half = w*(y-(ytop-60))/(ybot-(ytop-60))*0.85
        x = cx + random.uniform(-half, half)
        col = random.choice(["#D7192F", "#D7192F", "#E8B33B", "#F4F4F4"])
        r = random.uniform(18, 30)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{col}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.35:.0f}" r="{r*.3:.0f}" fill="#fff" opacity=".55"/>'
    s += f'<polygon points="{star_pts(cx, 120, 80, 34)}" fill="url(#sg)" stroke="#9C6B0A" stroke-width="3"/>'
    return s + '</g>'
snow = "".join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1350):.0f}" r="{random.uniform(1,3):.1f}" fill="#fff" opacity="{random.uniform(.2,.7):.2f}"/>' for _ in range(90))
svg_na = f'''<svg width="1080" height="1350" style="position:absolute;inset:0;z-index:3">
<defs><radialGradient id="sg" cx=".35" cy=".3"><stop offset="0" stop-color="#FFF3C4"/><stop offset=".45" stop-color="#F2C14E"/><stop offset="1" stop-color="#A9740F"/></radialGradient>
<linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2E8B3E"/><stop offset=".6" stop-color="#16602A"/><stop offset="1" stop-color="#0A3A18"/></linearGradient></defs>{tree()}</svg>'''
natal = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FF}
body{{background:radial-gradient(ellipse at 30% 20%,#1E2C4F 0%,#121B33 50%,#0A1022 100%)}}
.snow{{position:absolute;inset:0}}
.lg{{position:absolute;top:90px;left:80px;height:78px}}
.card{{position:absolute;left:70px;top:320px;width:720px;height:940px;background:linear-gradient(160deg,#FFFFFF 0%,#F1F2F4 100%);border-radius:28px 160px 28px 28px;box-shadow:0 30px 60px rgba(0,0,0,.35);z-index:2}}
.fz{{position:absolute;left:70px;top:70px;font-family:PF;font-weight:400;font-size:64px;letter-spacing:34px;color:#B5121B}}
.na{{position:absolute;left:52px;top:150px;font-family:PF;font-weight:900;font-size:330px;line-height:.8;color:#B5121B;letter-spacing:-10px}}
.tal{{position:absolute;left:52px;top:420px;font-family:PF;font-weight:900;font-size:330px;line-height:.8;color:#B5121B;letter-spacing:-10px}}
.dt{{position:absolute;left:420px;top:300px;font-family:PF;font-size:46px;line-height:1.05;color:#B5121B;text-align:center}}
.dt::before{{content:"";display:block;width:90px;height:2px;background:#B5121B;margin:0 auto 10px}}
.msg{{position:absolute;left:70px;top:760px;width:440px;font-size:31px;line-height:1.3;color:#B5121B}}
.msg b{{font-weight:800}}
.ar{{position:absolute;bottom:34px;left:80px;font-size:24px;color:#C9CED6;letter-spacing:1px}}
</style></head><body><svg class="snow" width="1080" height="1350">{snow}</svg>
<img class="lg" src="assets/logo_infobolsa.png">
<div class="card"><div class="fz">FELIZ</div><div class="na">na</div><div class="tal">tal</div><div class="dt">25<br>DEZ</div>
<div class="msg">Que neste <b>Natal</b> você sinta o calor da família e a alegria de mais um ano de <b>conquistas.</b></div></div>
{svg_na}<div class="ar">@infobolsainvestimentos</div></body></html>'''
if __name__ == "__main__":
  for nome, h in (("natal", natal), ("ano-novo", novo)):
    open("festa.html", "w").write(h)
    os.system(f"python3 render.py festa.html {OUT}/{nome}.png >/dev/null")
  os.remove("festa.html")
