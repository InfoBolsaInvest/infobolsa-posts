#!/usr/bin/env python3
"""Post único: em que fase está a sua árvore de dividendos? (dez/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

EXTRA = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:250px;font-weight:400;font-size:64px;line-height:1.12;letter-spacing:-1.5px;color:#162526}
.t b{font-weight:700}
.sb{position:absolute;left:84px;right:84px;top:405px;font-size:32px;color:#3f5552}
.ls{position:absolute;left:84px;right:84px;top:480px;border-top:3px solid #cdd9d3}
.ls .r{display:flex;align-items:center;gap:30px;height:116px;border-bottom:3px solid #cdd9d3}
.ls .ic{flex:none;width:88px;height:88px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:50px}
.ls .n{flex:1;font-size:44px;font-weight:700;color:#162526}
.ls .v{font-size:38px;color:#3f5552;white-space:nowrap}
.ls .v b{color:#162526}
.ft2{position:absolute;left:84px;right:84px;top:1222px;font-size:40px;font-weight:700;color:#162526}
.ft2 span{font-weight:400;color:#3f5552}
"""

F = [("🌰", "Semente", "#f4ede4", "até <b>R$ 100</b>"),
     ("🌱", "Broto", "#e8f5ea", "<b>R$ 101</b> a <b>R$ 500</b>"),
     ("🪴", "Muda", "#e3f3e9", "<b>R$ 501</b> a <b>R$ 1.000</b>"),
     ("🌳", "Árvore", "#d7efdf", "<b>R$ 1.001</b> a <b>R$ 2.000</b>"),
     ("🍊", "Árvore com frutos", "#fff1d6", "<b>R$ 2.001</b> a <b>R$ 5.000</b>"),
     ("🌲", "Floresta", "#162526", "acima de <b>R$ 5.000</b>")]

rows = "".join(f'<div class="r"><div class="ic" style="background:{bg}">{e}</div><div class="n">{n}</div><div class="v num">{v}</div></div>'
               for e, n, bg, v in F)
h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
     f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{EXTRA}</style></head>'
        f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}'
        f'<div class="t">Em que fase está a sua <b>árvore de dividendos?</b></div>'
        f'<div class="sb">Quanto os seus investimentos pagam por mês 👇</div><div class="ls">{rows}</div>'
        f'<div class="ft2">Comenta aqui a sua fase 👇</div>{SCRIPT}</body></html>')
open("arv.html", "w").write(html)
