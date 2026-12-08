#!/usr/bin/env python3
"""Quanto rendem R$ 100 mil em cada FII (cotação e último rendimento do Status Invest, 08/12/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

D = [("SNEL11", 6.83, 0.10), ("SNAG11", 9.44, 0.12), ("MXRF11", 8.70, 0.095), ("KNCR11", 102.18, 1.10),
     ("HSML11", 78.58, 0.75), ("XPML11", 88.79, 0.80), ("HGLG11", 140.50, 1.17)]
f = lambda v: f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
D.sort(key=lambda x: -x[2] / x[1])


def logo(t):
    p = f"assets/logos_b3/{t}.png"
    if os.path.exists(p):
        return f'<img src="{p}">'
    return f'<span class="ni">{t[:2]}</span>'


rows = "".join(f'<div class="fiirow"><div><b>{t}</b></div><div class="num">R$ {f(1e5/p*d)}</div><div class="num">R$ {f(1e5/p*d*12)}</div></div>'
               for t, p, d in D)
EXTRA = """
body{background:#fff!important}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:262px;font-weight:400;font-size:56px;line-height:1.2;letter-spacing:-.5px;color:#111}
.t b{font-weight:700}
.tb{position:absolute;left:70px;right:70px;top:470px}
.fiihd,.fiirow{display:grid;grid-template-columns:1fr 1.05fr 1.15fr;align-items:center;text-align:center}
.fiihd{font-size:21px;color:#333;padding-bottom:10px}
.fiirow{height:90px;font-size:43px;color:#222}
.fiihd>div,.fiirow>div{text-align:center!important;justify-self:center}
.fiirow+.fiirow{border-top:2.5px solid #111}
.fiirow b{font-size:46px;font-weight:700;color:#111;letter-spacing:.5px}
.fn{position:absolute;left:60px;right:60px;top:1185px;text-align:center;font-size:24px;line-height:1.55;color:#333}
.fn i{display:block;font-size:26px;margin-bottom:18px}
"""
h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
     f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{EXTRA}</style></head>'
        f'<body style="--fg:#111;--sub:#333;--foto:#162526">{h}'
        f'<div class="t">Veja quanto rende <b>100 MIL REAIS</b> investidos em cada&nbsp;FII&nbsp;👇</div>'
        f'<div class="tb"><div class="fiihd"><div>FUNDO IMOBILIÁRIO</div><div>RENDIMENTO NO MÊS</div><div>RENDIMENTO NO ANO</div></div>{rows}</div>'
        f'<div class="fn"><i>Valores com base no dia 08/12/26</i>Simulação com a cotação do dia e o último rendimento de cada fundo<br>'
        f'Não é uma recomendação de compra ou venda de ativos</div>{SCRIPT}</body></html>')
os.makedirs("../pronto/2026-12-rende100", exist_ok=True)
open("r100.html", "w").write(html)
os.system("python3 render.py r100.html ../pronto/2026-12-rende100/1.png >/dev/null")
os.remove("r100.html")
