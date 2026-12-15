#!/usr/bin/env python3
"""Post estilo tweet (fundo escuro da marca): quanto investir em MXRF11 pra receber 1 salário mínimo por mês."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-15-mxrf-salario"; os.makedirs(OUT, exist_ok=True)
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;font-family:'Inter',Helvetica,Arial,sans-serif;color:#0f1419;-webkit-font-smoothing:antialiased}
body{background:#fff}
.wrap{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:40px}
.hd img{width:116px;height:116px;border-radius:50%;object-fit:cover}
.nm{font-size:38px;font-weight:700;display:flex;align-items:center;gap:10px}
.nm svg{width:36px;height:36px}
.ar{font-size:32px;color:#536471;margin-top:2px}
h1{font-size:58px;font-weight:400;line-height:1.22;letter-spacing:-.5px}
h1 b{font-weight:800}
.tk{display:flex;align-items:center;gap:30px;margin:40px 0 30px;background:#FFB400;border:0;border-radius:34px;padding:26px 34px}
.tk .ic{width:150px;height:150px;border-radius:30px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none}.tk .ic{overflow:hidden}.tk .ic img{width:100%;height:100%}
.tk div b{display:block;font-size:84px;font-weight:900;letter-spacing:-1px;line-height:1}
.tk div span{font-size:28px;color:#3d3420;font-weight:600}
.ln{display:flex;justify-content:space-between;align-items:baseline;font-size:40px;padding:15px 4px;border-bottom:1px solid #eff3f4}
.ln span{color:#536471}.ln b.g{color:#00a650}.ln b{font-weight:800}
.tot{display:flex;justify-content:space-between;align-items:center;margin-top:30px;background:#0f1419;color:#fff;border-radius:28px;padding:26px 34px}
.tot span{font-size:34px;font-weight:700}.tot b{font-size:60px;font-weight:900;letter-spacing:-1px}
.fn{position:absolute;left:80px;right:80px;bottom:44px;font-size:21px;line-height:1.45;color:#8b98a5;text-align:center}
"""
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">
<div class="hd"><img src="assets/foto.png"><div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>
<h1>Quanto investir pra receber <b>1 salário mínimo por mês</b> (R$&nbsp;1.621,00) só de dividendos?</h1>
<div class="tk"><div class="ic"><img src="assets/icones_fii/papel.svg"></div><div><b>MXRF11</b><span>Maxi Renda, FII de papel</span></div></div>
<div class="ln"><span>Cotação</span><b>R$ 8,44</b></div>
<div class="ln"><span>Último dividendo</span><b>R$ 0,095 por cota</b></div>
<div class="ln"><span>Retorno</span><b class="g">1,13% ao mês</b></div>
<div class="ln"><span>Cotas necessárias</span><b>17.064</b></div>
<div class="tot"><span>Investimento</span><b>R$ 144.020,16</b></div>
</div><div class="fn">Cotação do StatusInvest em 15/12/2026 e último dividendo pago (14/12/2026). Dividendos passados não garantem dividendos futuros. Não é uma recomendação de compra ou venda.</div>{SCRIPT}</body></html>'''
open("mx.html", "w").write(html)
os.system(f"python3 render.py mx.html {OUT}/1.png >/dev/null"); os.remove("mx.html")
