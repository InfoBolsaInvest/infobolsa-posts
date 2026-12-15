#!/usr/bin/env python3
"""Tweet: quanto as ações caíram desde 23/10/2026."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-15-quedas"; os.makedirs(OUT, exist_ok=True)
D = [("BBAS3","BBAS3",-39.28),("B3SA3","B3SA3",-37.38),("PETR4","PETR4",-33.69),("BBDC4","BBDC4",-33.33),
     ("MGLU3","MGLU3",-28.68),("ITUB4","ITUB4",-21.58),("ITSA4","ITSA4",-18.42),("AXIA3","AXIA3",-16.14),
     ("CPLE3","CPLE6",-14.24),("TAEE11","TAEE11",-12.10),("VALE3","VALE3",-10.31),("ABEV3","ABEV3",-7.07)]
br = lambda v: f"{v:.2f}".replace(".", ",")
cards = "".join(f'<div class="c"><img src="assets/logos_b3/{l}.png"><b>{t}</b><span>{br(v)}%</span></div>' for t, l, v in D)
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#fff;font-family:'Inter',Helvetica,Arial,sans-serif;color:#0f1419;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:30px}
.hd img{width:116px;height:116px;border-radius:50%;object-fit:cover}
.nm{font-size:38px;font-weight:700;display:flex;align-items:center;gap:10px}.nm svg{width:36px;height:36px}
.ar{font-size:32px;color:#536471;margin-top:2px}
p{font-size:40px;line-height:1.32;letter-spacing:-.2px;margin-bottom:20px}
b{font-weight:700}.red{color:#e0245e}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:8px}
.c{border:1px solid #cfd9de;border-radius:24px;padding:16px 8px 14px;text-align:center}
.c img{width:84px;height:84px;border-radius:22px;display:block;margin:0 auto 10px}
.c b{display:block;font-size:26px;font-weight:800}
.c span{display:block;font-size:34px;font-weight:800;color:#e0245e;margin-top:4px}
.fn{position:absolute;left:80px;right:80px;bottom:30px;font-size:20px;color:#8b98a5;text-align:center}
"""
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap">
<div class="hd"><img src="assets/foto.png"><div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>
<p>📉 Desde 23 de outubro, o Ibovespa caiu <b class="red">20,44%</b>.</p>
<p>Teve ação perdendo quase 40%. Oportunidade na mesa ou ainda tem mais pra cair? 👇</p>
<div class="g">{cards}</div>
</div><div class="fn">Variação do preço de fechamento de 23/10/2026 a 15/12/2026, sem proventos. Fonte: StatusInvest. Não é recomendação de compra ou venda.</div>{SCRIPT}</body></html>'''
open("q.html", "w").write(html)
os.system(f"python3 render.py q.html {OUT}/1.png >/dev/null"); os.remove("q.html")
