#!/usr/bin/env python3
"""Post único estilo tweet: os primeiros R$ 100 mil (dez/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

EXTRA = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.tx{position:absolute;left:84px;right:84px;top:250px;bottom:80px;display:flex;flex-direction:column;justify-content:center;gap:40px}
.tx p{margin:0;font-size:50px;line-height:1.3;color:#2b3d3c;letter-spacing:-.5px}
.tx p b{color:#162526;font-weight:700}
.tx p.g{font-size:56px;color:#162526}
mark{background:#FFB400;color:#162526;padding:0 10px;border-radius:8px;font-weight:700}
"""

h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
     f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
txt = ('<p class="g"><b>Os primeiros R$ 100 mil são os mais difíceis.</b> Depois deles, o jogo muda.</p>'
       '<p>Em fundos imobiliários que pagam perto de 0,90% ao mês, eles viram <mark>uns R$ 900 por mês</mark> caindo na sua conta. Isentos de IR.</p>'
       '<p>Você reinveste, e esse dinheiro começa a gerar mais dinheiro sozinho.</p>'
       '<p><b>Junte os primeiros R$ 100 mil.</b> Daí pra frente, fica cada vez mais fácil.</p>')
html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{EXTRA}</style></head>'
        f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}'
        f'<div class="tx">{txt}</div>{SCRIPT}</body></html>')
open("m100.html", "w").write(html)
