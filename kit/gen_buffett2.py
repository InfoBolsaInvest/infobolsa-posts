#!/usr/bin/env python3
"""Carrossel testamento Buffett, versão 2 (tema escuro InfoBolsa, ranking do menor ao maior)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SCRIPT
OUT = "../pronto/2026-12-16-buffett"; os.makedirs(OUT, exist_ok=True)
A = "assets/buffett/"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;font-family:'Inter',Helvetica,Arial,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
body{background:radial-gradient(ellipse at 85% 0%,#1E4A35 0%,#162526 50%,#0D1718 100%)}
.y{color:#FFB400}
.ar{position:absolute;bottom:40px;left:0;right:0;text-align:center;font-size:24px;color:#7F9693}
.tag{display:inline-block;background:#FFB400;color:#162526;font-weight:800;font-size:24px;letter-spacing:2px;border-radius:40px;padding:10px 24px;text-transform:uppercase}
.tt{position:absolute;left:80px;right:80px;top:110px}
.tt h2{font-size:58px;font-weight:800;line-height:1.12;letter-spacing:-.8px;margin-top:24px}
.rk{position:absolute;left:80px;right:80px;display:flex;flex-direction:column;gap:30px}
.r{display:flex;align-items:center;gap:32px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:32px;padding:36px 34px}
.r .av{width:180px;height:180px;border-radius:50%;background-size:cover;background-position:center;flex:none;border:4px solid #FFB400}
.r .tx{flex:1}
.r .tx b{display:block;font-size:38px;font-weight:800}
.r .tx span{display:block;font-size:28px;color:#B8C7C4;margin-top:6px;line-height:1.3}
.r .v{text-align:right;flex:none}
.r .v b{display:block;font-size:54px;font-weight:900;color:#FFB400;letter-spacing:-1px}
.r .v span{display:block;font-size:24px;color:#B8C7C4}
"""
def page(body, extra=""):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}{extra}</style></head>'
            f'<body>{body}<div class="ar">@infobolsainvestimentos</div>{SCRIPT}</body></html>')
def r(img, nome, desc, usd, brl, bg=None):
    st = f"background-image:url({A}{img})" if img else f"background:{bg};display:flex;align-items:center;justify-content:center;font-size:70px"
    inner = "" if img else "🏥"
    return (f'<div class="r"><div class="av" style="{st}">{inner}</div><div class="tx"><b>{nome}</b><span>{desc}</span></div>'
            f'<div class="v"><b>{usd}</b><span>{brl}</span></div></div>')

capa = page('''<div class="ph"></div>
<div class="cp"><span class="tag">Testamento revelado</span>
<h1>Quem ficou com a fortuna de <span class="y">Warren Buffett?</span></h1>
<p>Família, assistente, diretor e até os funcionários da sede entraram na lista. Mas quase tudo foi para outro lugar.</p>
<div class="sw">Arraste para o lado ➜</div></div>''',
'''.ph{position:absolute;right:0;top:0;width:1080px;height:760px;background:url(assets/buffett/retrato2.jpg) 50% 20%/cover}
.ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(22,37,38,0) 40%,#162526 98%)}
.cp{position:absolute;left:80px;right:80px;top:700px}
.cp h1{font-size:84px;font-weight:900;line-height:1.04;letter-spacing:-1.5px;margin-top:26px}
.cp p{font-size:33px;line-height:1.42;color:#C9D6D3;margin-top:24px}
.sw{margin-top:34px;font-size:26px;font-weight:700;color:#FFB400}''')

s2 = page('<div class="tt"><span class="tag">Quem trabalhava com ele</span><h2>Do menor para o maior valor 👇</h2></div><div class="rk" style="top:360px">'
 + r("sede.jpg", "Funcionários da sede", "Cerca de 24 pessoas, com pelo menos 6 meses de empresa", "US$ 100 mil", "≈ R$ 579 mil cada")
 + r("hamburg.jpg", "Marc Hamburg", "Diretor financeiro da Berkshire", "US$ 2 mi", "≈ R$ 11,6 milhões")
 + r("debbie.jpg", "Debbie Bosanek", "Assistente de Buffett por décadas", "US$ 3 mi", "≈ R$ 17,4 milhões")
 + '</div>')

s3 = page('<div class="tt"><span class="tag">A família</span><h2>Bastante dinheiro, mas longe de ser a maior parte</h2></div><div class="rk" style="top:400px">'
 + r(None, "Fundo de proteção", "Despesas médicas e emergências de 28 pessoas próximas", "US$ 20 mi", "≈ R$ 115,7 milhões", "#1F8A4C")
 + r("filhos.jpg", "Cada um dos 3 filhos", "Mais fazenda, barco e terrenos em Omaha", "US$ 20 mi", "≈ R$ 115,7 milhões")
 + r("esposa.jpg", "Astrid, a esposa", "Mais a casa onde ele morava desde 1958", "US$ 100 mi", "≈ R$ 578,7 milhões")
 + '</div>')

s4 = page('''<div class="tt"><span class="tag">O grande vencedor</span></div>
<div class="big"><small>Ações da Berkshire para a fundação da família</small><b>US$ 157 bi</b><span>≈ R$ 908 bilhões</span></div>
<p class="ex">Mais de <b class="y">99%</b> da fortuna vai para caridade. Os três filhos têm até o fim de 2034 para doar tudo.</p>
<div class="ph2"></div>''',
'''.big{position:absolute;left:80px;right:80px;top:200px}
.big small{display:block;font-size:32px;color:#C9D6D3}
.big b{display:block;font-size:170px;font-weight:900;letter-spacing:-5px;color:#FFB400;line-height:1.05;margin-top:10px}
.big span{display:block;font-size:40px;font-weight:700}
.ex{position:absolute;left:80px;right:80px;top:560px;font-size:38px;line-height:1.38}
.ph2{position:absolute;left:80px;right:80px;top:760px;height:480px;border-radius:30px;background:url(assets/buffett/retrato1.jpg) 50% 30%/cover;border:4px solid rgba(255,180,0,.6)}''')

s5 = page('''<div class="c"><span class="tag">O que fica de lição</span>
<h2>Seu patrimônio não precisa ser bilionário para ter um plano.</h2>
<p>Buffett deixou escrito quanto vai para cada pessoa, quem organiza a divisão e o prazo de cada doação.</p>
<p>Isso evita briga e decisão às pressas num momento difícil. <b class="y">Já conversou sobre isso com a sua família?</b></p></div>''',
'''body{background:#FFB400;color:#162526}
.c{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.c .tag{background:#162526;color:#FFB400;align-self:flex-start}
.c h2{font-size:70px;font-weight:900;line-height:1.08;letter-spacing:-1.2px;margin-top:30px}
.c p{font-size:36px;line-height:1.45;margin-top:30px;color:#2b3a39}
.c p .y{color:#162526;font-weight:800}
.ar{color:#5c4a12}''')

for i, h in enumerate([capa, s2, s3, s4, s5], 1):
    open("bf.html", "w").write(h)
    os.system(f"python3 render.py bf.html {OUT}/{i}.png >/dev/null")
os.remove("bf.html")
