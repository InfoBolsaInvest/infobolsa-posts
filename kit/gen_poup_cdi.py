#!/usr/bin/env python3
"""Tweet: poupança x CDB em novembro/2026 (R$ 100 mil)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-15-poupanca-cdi"; os.makedirs(OUT, exist_ok=True)
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#fff;font-family:'Inter',Helvetica,Arial,sans-serif;color:#0f1419;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:34px}
.hd img{width:116px;height:116px;border-radius:50%;object-fit:cover}
.nm{font-size:38px;font-weight:700;display:flex;align-items:center;gap:10px}.nm svg{width:36px;height:36px}
.ar{font-size:32px;color:#536471;margin-top:2px}
p{font-size:42px;line-height:1.36;letter-spacing:-.2px;margin-bottom:28px}
b{font-weight:700}
.bx{border:1px solid #cfd9de;border-radius:30px;padding:30px 34px;margin-top:8px}
.r{display:flex;align-items:center;gap:20px;margin:12px 0}
.r .lb{width:250px;font-size:27px;font-weight:700;line-height:1.15}
.r .lb small{display:block;font-size:20px;font-weight:500;color:#536471}
.r .bar{height:64px;border-radius:14px;display:flex;align-items:center;justify-content:flex-end;padding-right:18px;font-size:30px;font-weight:800;color:#fff}
"""
def bar(lbl, sub, v, mx, cor):
    w = int(460 * v / mx)
    return (f'<div class="r"><div class="lb">{lbl}<small>{sub}</small></div>'
            f'<div class="bar" style="width:{w}px;background:{cor}">R$ {v:.0f}</div></div>')
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">
<div class="hd"><img src="assets/foto.png"><div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>
<p>💸 <b>R$ 100 mil na poupança renderam R$ 620 em novembro.</b></p>
<p>O mesmo dinheiro num CDB a 100% do CDI, com a Selic em 13,75%, rendeu <b>R$ 970</b> antes do imposto.</p>
<p>Mesmo pagando IR, sobram de R$&nbsp;752 a R$&nbsp;825. São até <b>R$ 204 a mais por mês</b>, quase R$&nbsp;2.500 por ano.</p>
<div class="bx">{bar("Poupança", "sem IR", 620, 970, "#9AA5AE")}{bar("CDB 100% CDI", "IR de 22,50%", 752, 970, "#5FBF86")}{bar("CDB 100% CDI", "IR de 15%", 825, 970, "#00A650")}</div>
</div>{SCRIPT}</body></html>'''
open("pc.html", "w").write(html)
os.system(f"python3 render.py pc.html {OUT}/1.png >/dev/null"); os.remove("pc.html")
