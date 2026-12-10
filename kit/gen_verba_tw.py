#!/usr/bin/env python3
"""Post estilo Twitter: verba da Saude por voto no pacote fiscal (10/12/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-10-verba"; os.makedirs(OUT, exist_ok=True)
ic = lambda n: open(f"assets/{n}.svg").read()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#fff;font-family:'Inter',Helvetica,Arial,sans-serif;color:#0f1419;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.wrap.top{justify-content:flex-start;padding-top:70px}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:34px}
.hd img.av{width:116px;height:116px;border-radius:50%;object-fit:cover;background:#162526}
.nm{font-size:38px;font-weight:700;display:flex;align-items:center;gap:10px;letter-spacing:-.3px}
.nm svg{width:36px;height:36px}
.ar{font-size:32px;color:#536471;margin-top:2px}
p{font-size:41px;line-height:1.36;letter-spacing:-.2px;margin-bottom:30px}
p:last-child{margin-bottom:0}
b{font-weight:700}
.midia{margin-top:12px;height:560px;border-radius:30px;overflow:hidden;display:flex;border:1px solid #cfd9de}
.midia>div{flex:1}
.ml{background:#FFE600;display:flex;align-items:center;justify-content:center}
.ml img{width:78%}
.lu{background:url(assets/lula.jpg) 50% 12%/cover}
.card{margin-top:10px;background:#FFE600;border-radius:30px;padding:46px 46px 40px;color:#2D3277}
.card h2{font-size:92px;font-weight:900;letter-spacing:-2px;line-height:1}
.card h3{font-size:38px;font-weight:800;margin-top:6px;letter-spacing:-.5px}
.card .l{font-size:42px;font-weight:500;line-height:1.15;margin-top:28px;text-transform:uppercase}
.card .l b{font-weight:900}
.card .tx{font-size:27px;line-height:1.35;margin-top:24px;font-weight:500}
.ics{display:flex;margin-top:28px;border-top:2px solid rgba(45,50,119,.25);padding-top:24px}
.ics>div{flex:1;display:flex;gap:12px;align-items:center;font-size:23px;line-height:1.2;font-weight:500;padding:0 10px}
.ics>div+div{border-left:2px solid rgba(45,50,119,.25)}
.ics svg{width:54px;height:54px;flex:none;color:#2D3277}
.ics b{font-weight:800}
"""
HD = (f'<div class="hd"><img class="av" src="assets/foto.png"><div><div class="nm">Douglas Medeiros {SELO}</div>'
      f'<div class="ar">@infobolsainvestimentos</div></div></div>')
def page(body, top=False):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body><div class="wrap{" top" if top else ""}">{HD}{body}</div>{SCRIPT}</body></html>')
html = page(
 '<p>🚨 <b>URGENTE: R$ 10 milhões por deputado e R$ 30 milhões por senador para aprovar o pacote fiscal.</b></p>'
 '<p>Foi essa a oferta do governo Lula, segundo parlamentares ouvidos pela Folha. A verba sai do Ministério da Saúde para prefeituras indicadas por quem votar a favor.</p>'
 '<p>O governo diz que a informação "não procede".</p>'
 '<div class="midia" style="height:540px"><div class="lu" style="background-image:url(assets/lula3.jpg);background-position:50% 0%"></div></div>')
open("verba.html", "w").write(html)
os.system(f"python3 render.py verba.html {OUT}/twitter.png >/dev/null"); os.remove("verba.html")
