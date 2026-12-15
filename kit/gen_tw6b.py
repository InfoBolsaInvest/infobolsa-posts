#!/usr/bin/env python3
"""6 posts estilo tweet real (texto curto + foto), 15/12/2026."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-15-twitter"; os.makedirs(OUT, exist_ok=True)
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#fff;font-family:'Inter',Helvetica,Arial,sans-serif;color:#0f1419;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:30px}
.hd img.av{width:116px;height:116px;border-radius:50%;object-fit:cover;background:#162526}
.nm{font-size:38px;font-weight:700;display:flex;align-items:center;gap:10px;letter-spacing:-.3px}
.nm svg{width:36px;height:36px}
.ar{font-size:32px;color:#536471;margin-top:2px}
p{font-size:43px;line-height:1.34;letter-spacing:-.2px;margin-bottom:28px}
b{font-weight:700}
.m{border-radius:30px;overflow:hidden;border:1px solid #cfd9de;display:flex;gap:4px;background:#cfd9de;margin-top:6px}
.m>div{flex:1;position:relative;background-size:cover;background-position:center}
.m .bd{position:absolute;left:20px;bottom:20px;width:92px;height:92px;border-radius:22px;box-shadow:0 4px 18px rgba(0,0,0,.35)}
.g{display:grid;grid-template-columns:1fr 1fr;gap:4px;border-radius:30px;overflow:hidden;border:1px solid #cfd9de;background:#cfd9de}
.g img{width:100%;height:100%;object-fit:cover;display:block}
"""
HD = (f'<div class="hd"><img class="av" src="assets/foto.png"><div><div class="nm">Douglas Medeiros {SELO}</div>'
      f'<div class="ar">@infobolsainvestimentos</div></div></div>')
def page(body):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body><div class="wrap">{HD}{body}</div>{SCRIPT}</body></html>')
F = lambda n: f"assets/fundos/{n}.jpg"
L = lambda t: f"assets/logos_b3/{t}.png"
def foto(img, logo=None, pos="center"):
    b = f'<img class="bd" src="{L(logo)}">' if logo else ""
    return f'<div style="background-image:url({img});background-position:{pos}">{b}</div>'
posts = {
"1-engie": page(
 '<p>A Engie fatura <b>R$ 26,7 mil por minuto.</b></p>'
 '<p>Isso dá 16 salários mínimos a cada 60 segundos. No ano, são <b>R$ 14 bilhões.</b></p>'
 '<p>Enquanto você lia isso, ela já faturou uns R$ 4 mil.</p>'
 f'<div class="m" style="height:470px;background:#00A7FF;border:0"><div style="background:url({L("EGIE3")}) center/contain no-repeat"></div></div>'),
"2-bb-bradesco": page(
 '<p>Mesmo trimestre. Dois bancões.</p>'
 '<p>Bradesco lucrou <b>R$ 7,1 bilhões.</b><br>Banco do Brasil lucrou <b>R$ 1,3 bilhão.</b></p>'
 '<p>O calote do agro derrubou o BB. 📉</p>'
 f'<div class="m" style="height:470px">{foto(F("foto-banco-do-brasil-1"), "BBAS3")}{foto(F("foto-bradesco-2"), "BBDC4")}</div>'),
"3-cortes": page(
 '<p>🚨 Governo quer tirar <b>R$ 2 bilhões do Pé-de-Meia Universitário</b> e <b>R$ 1 bilhão do Farmácia Popular</b> no Orçamento de 2027.</p>'
 '<p>O corte total proposto é de R$ 17,9 bilhões e abre espaço pra mais emendas parlamentares.</p>'
 f'<div class="m" style="height:470px">{foto("assets/lula.jpg", None, "50% 12%")}{foto(F("foto-planalto-1"))}</div>'),
"4-dividendos-mensais": page(
 '<p>Tem ação que paga dividendo <b>todo mês.</b> 💸</p>'
 '<p>Allos, Bradesco, Banestes e Itaú caem na conta mensalmente. Qual dessas você já tem?</p>'
 f'<div class="g" style="height:600px;width:600px;align-self:center">' + "".join(f'<img src="{L(t)}">' for t in ["ALOS3","BBDC3","BEES3","ITUB3"]) + '</div>'),
"5-petr-vale": page(
 '<p>Você só pode escolher uma pra deixar na carteira pelos próximos 10 anos.</p>'
 '<p><b>Petrobras</b> ou <b>Vale?</b> 👇</p>'
 f'<div class="m" style="height:520px">{foto(F("foto-petrobras-plataforma-1"), "PETR4")}{foto(F("foto-vale-mina-1"), "VALE3")}</div>'),
"6-salario-minimo": page(
 '<p><b>"Ganho um salário mínimo, não sobra nada pra investir."</b></p>'
 '<p>Com <b>R$ 120</b> você compra 1 ação de Petrobras, Ambev, Cemig, Itaú e Taesa. Começa a receber dividendo de 5 empresas gigantes.</p>'
 f'<div class="m" style="height:430px">{foto(F("foto-real-dinheiro-2"))}</div>'),
}
for k, h in posts.items():
    open("tw6.html", "w").write(h)
    os.system(f"python3 render.py tw6.html {OUT}/{k}.png >/dev/null")
os.remove("tw6.html")
