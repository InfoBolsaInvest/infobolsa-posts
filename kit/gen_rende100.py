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


rows = "".join(f'<div class="r"><div class="tk">{logo(t)}<b>{t}</b></div><div class="num">R$ {f(1e5/p*d)}</div><div class="num">R$ {f(1e5/p*d*12)}</div></div>'
               for t, p, d in D)
EXTRA = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:250px;font-weight:400;font-size:56px;line-height:1.15;letter-spacing:-1.5px;color:#162526}
.t b{font-weight:700}
.tb{position:absolute;left:84px;right:84px;top:460px}
.hh,.r{display:grid;grid-template-columns:1.15fr 1fr 1.1fr;align-items:center}
.hh{font-size:21px;letter-spacing:1.5px;color:#7b8f8a;font-weight:600;padding-bottom:14px;border-bottom:3px solid #cdd9d3}
.hh div:not(:first-child),.r div:not(:first-child){text-align:right}
.r{height:95px;border-bottom:3px solid #cdd9d3;font-size:38px;color:#162526}
.r .tk{display:flex;align-items:center;gap:16px}
.r .tk img,.r .tk .ni{width:54px;height:54px;border-radius:12px;object-fit:cover;flex:none}
.r .tk .ni{background:#162526;color:#fff;font-weight:700;font-size:22px;display:flex;align-items:center;justify-content:center}
.r b{font-size:40px;font-weight:700}
.r div:last-child{font-weight:700}
.fn{position:absolute;left:84px;right:84px;top:1215px;font-size:21px;line-height:1.5;color:#7b8f8a}
"""
h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
     f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{EXTRA}</style></head>'
        f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}'
        f'<div class="t">Veja quanto rendem <b>R$&nbsp;100&nbsp;mil</b> investidos em cada FII 👇</div>'
        f'<div class="tb"><div class="hh"><div>FUNDO</div><div>POR MÊS</div><div>EM 12 MESES</div></div>{rows}</div>'
        f'<div class="fn">Simulação com a cotação e o último rendimento de cada fundo. Fonte: Status Invest, 08/12/2026.<br>'
        f'Não é recomendação de compra ou venda.</div>{SCRIPT}</body></html>')
os.makedirs("../pronto/2026-12-rende100", exist_ok=True)
open("r100.html", "w").write(html)
os.system("python3 render.py r100.html ../pronto/2026-12-rende100/1.png >/dev/null")
os.remove("r100.html")
