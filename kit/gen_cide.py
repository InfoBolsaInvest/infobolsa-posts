#!/usr/bin/env python3
"""Carrossel estilo Twitter: CIDE-Digital e Mercado Livre (10/12/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-10-cide"; os.makedirs(OUT, exist_ok=True)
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
S = []
S.append(page(
 '<p>🚨 <b>URGENTE:</b> Mercado Livre diz que a nova taxa sobre big techs vai custar <b>R$ 1,5 bilhão</b> a mais em impostos em 2027.</p>'
 '<p>Segundo a empresa, a conta deve chegar no vendedor e no preço que você paga.</p>'
 '<div class="midia"><div class="ml"><img src="assets/logo_mercadolivre.svg"></div><div class="lu"></div></div>'))
S.append(page(
 '<p>A Câmara aprovou ontem a <b>CIDE-Digital</b>, dentro do pacote fiscal do governo.</p>'
 '<p>São 5% sobre a receita das grandes plataformas digitais. Sobre a receita, não sobre o lucro.</p>'
 '<div class="card"><h2>CIDE-DIGITAL</h2><h3>O QUE MUDA NO E-COMMERCE</h3>'
 '<div class="l">Quem vende, <b>paga mais comissão.</b><br>Quem compra, <b>paga mais caro.</b></div>'
 '<div class="tx">O PL 6.155/2026 cria uma cobrança de 5% sobre a receita de plataformas como marketplaces. Segundo o Mercado Livre, o efeito pode aparecer em:</div>'
 f'<div class="ics"><div>{ic("store-01")}<span><b>Tarifas maiores</b> para vendedores</span></div>'
 f'<div>{ic("shopping-cart-01")}<span><b>Preços mais altos</b> para quem compra</span></div>'
 f'<div>{ic("briefcase-01")}<span><b>Menos</b> investimentos e vagas</span></div></div></div>'))
S.append(page(
 '<p>Fernando Yunes, vice-presidente do Mercado Livre na América Latina, disse que a empresa será <b>"forçada a reavaliar"</b> os investimentos e as contratações no Brasil para 2027.</p>'
 '<p>Só em 2026, o Mercado Livre contratou 37 mil pessoas no país. Hoje são quase 100 mil funcionários diretos.</p>'))
S.append(page(
 '<p>Quando o governo escolhe arrecadar mais em vez de gastar menos, o custo não some.</p>'
 '<p>Ele passa pela empresa, chega no vendedor e termina no preço do produto que você compra.</p>'
 '<p>E preço subindo tem outro nome: <b>INFLAÇÃO.</b></p>'))
S.append(page(
 '<p>Se o custo de vida sobe, o seu dinheiro precisa render acima da inflação. Senão você perde duas vezes.</p>'
 '<p>Na InfoBolsa, a gente analisa a sua carteira, mostra onde o seu dinheiro está perdendo poder de compra e monta uma estratégia pra proteger o seu patrimônio.</p>'
 '<p>Me manda <b>CONSULTORIA</b> no direct pra falar com a gente.</p>'))
for i, h in enumerate(S, 1):
    open("cide.html", "w").write(h)
    os.system(f"python3 render.py cide.html {OUT}/{i}.png >/dev/null")
os.remove("cide.html")
