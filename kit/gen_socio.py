#!/usr/bin/env python3
"""Post único: quem compra ITUB4 vira sócio de... (dados do 3T26)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

BASE = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:245px;font-weight:400;font-size:56px;line-height:1.15;letter-spacing:-1px;color:#162526}
.t b{font-weight:700}
.ls{position:absolute;left:84px;right:84px;top:420px;border-top:3px solid #cdd9d3}
.ls .r{display:flex;align-items:center;gap:26px;height:112px;border-bottom:3px solid #cdd9d3}
.ls .ic{flex:none;width:62px;height:62px;border-radius:18px;background:#fff1e4;display:flex;align-items:center;justify-content:center;font-size:32px}
.ls .x{font-size:34px;color:#3f5552;line-height:1.2}
.ls .x b{color:#162526;font-weight:700}
.lg{position:absolute;left:84px;right:84px;bottom:70px;height:220px;border-radius:34px;background:#ec7000;display:flex;align-items:center;justify-content:center;gap:40px;box-shadow:0 16px 36px rgba(236,112,0,.25)}
.lg img{width:170px;height:170px;border-radius:30px}
.lg div{color:#fff;font-weight:700;font-size:64px;letter-spacing:-1px;line-height:1}
.lg div small{display:block;font-size:28px;font-weight:500;letter-spacing:0;margin-top:10px;opacity:.95}
"""
I = [("🏦", "<b>R$ 3,35 trilhões</b> em ativos"),
     ("💳", "<b>R$ 1,54 trilhão</b> emprestado a pessoas e empresas"),
     ("💰", "<b>R$ 37,3 bilhões</b> de lucro só de janeiro a setembro"),
     ("📈", "<b>12 trimestres seguidos</b> de lucro crescendo"),
     ("🎯", "Retorno de <b>23,6% ao ano</b> sobre o patrimônio")]
rows = "".join(f'<div class="r"><div class="ic">{a}</div><div class="x">{b}</div></div>' for a, b in I)
h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
     f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{BASE}</style></head>'
        f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}'
        '<div class="t">Tem ação do Itaú? <b>Então você é sócio de um banco com:</b></div>'
        f'<div class="ls">{rows}</div>'
        '<div class="lg"><img src="assets/logos_b3/ITUB4.png"><div class="num">ITUB4<small>o maior banco privado do Brasil</small></div></div>'
        f'{SCRIPT}</body></html>')
open("s1.html", "w").write(html)
