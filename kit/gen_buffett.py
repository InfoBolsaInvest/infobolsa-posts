#!/usr/bin/env python3
"""Carrossel: testamento do Warren Buffett (fotos enviadas pelo Douglas)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SCRIPT
OUT = "../pronto/2026-12-16-buffett"; os.makedirs(OUT, exist_ok=True)
A = "assets/buffett/"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;font-family:'Inter',Helvetica,Arial,sans-serif;color:#162526;-webkit-font-smoothing:antialiased}
body{background:#F4F2ED}
.lg{position:absolute;top:56px;left:70px;height:58px}
.hl{color:#D97706}
.ar{position:absolute;bottom:40px;left:0;right:0;text-align:center;font-size:24px;color:#8a8f8c;letter-spacing:.5px}
h2{position:absolute;left:70px;right:70px;top:150px;font-size:54px;font-weight:800;line-height:1.18;letter-spacing:-.8px}
.list{position:absolute;left:70px;right:70px;display:flex;flex-direction:column;gap:20px}
.it{display:flex;align-items:center;gap:36px;background:#fff;border-radius:30px;padding:18px;box-shadow:0 6px 24px rgba(22,37,38,.07)}
.it .ph{width:290px;height:196px;border-radius:20px;background-size:cover;background-position:center;flex:none}
.it p{font-size:34px;line-height:1.28}
.it p b{font-weight:800}
.it small{display:block;font-size:24px;color:#6b7472;margin-top:6px}
"""
def page(body, cls=""):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{cls}"><img class="lg" src="assets/logo_infobolsa_claro.png">{body}'
            f'<div class="ar">@infobolsainvestimentos</div>{SCRIPT}</body></html>')
def it(img, txt, sub="", bg=""):
    s = f'<small>{sub}</small>' if sub else ""
    st = f"background-image:url({A}{img})" if img else f"background:{bg}"
    inner = '<span style="font-size:96px">🏥</span>' if not img else ""
    return f'<div class="it"><div class="ph" style="{st};display:flex;align-items:center;justify-content:center">{inner}</div><p>{txt}{s}</p></div>'

capa = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}
body{{background:#162526}}
.bg{{position:absolute;inset:0 0 380px 0;background:url({A}retrato2.jpg) 50% 20%/cover}}
.bg::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(22,37,38,0) 45%,#162526 100%)}}
.tx{{position:absolute;left:70px;right:70px;bottom:120px;color:#fff}}
.tx h1{{font-size:82px;font-weight:900;line-height:1.05;letter-spacing:-1.5px}}
.tx h1 span{{color:#FFB400}}
.tx p{{font-size:33px;line-height:1.4;color:#D5DEDC;margin-top:26px}}
.ar{{color:#9FB3B0}}
</style></head><body><div class="bg"></div>
<div class="tx"><h1>Buffett deixou <span>R$ 579 mil</span> para cada funcionário da sede</h1>
<p>Cada filho recebe US$ 20 milhões. As ações da Berkshire, cerca de US$ 157 bilhões, vão para a fundação da família.</p></div>
<div class="ar">@infobolsainvestimentos</div>{SCRIPT}</body></html>'''

s2 = page('<h2>O testamento foi atualizado em julho de 2024 e veio a público depois da morte de Buffett, em 1º de dezembro, aos 96 anos.</h2>'
 '<div class="list" style="top:450px">'
 + it("esposa.jpg", 'A esposa, Astrid, recebe <b class="hl">US$ 100 milhões</b> e a casa da família.', "Cerca de R$ 578,7 milhões")
 + it("filhos.jpg", 'Cada um dos três filhos recebe <b class="hl">US$ 20 milhões.</b>', "Cerca de R$ 115,7 milhões cada")
 + it("acena.jpg", 'Os filhos também ficam com a <b>fazenda</b> em Nebraska, um <b>barco</b> e terrenos em Omaha.')
 + '</div>')
s3 = page('<div class="list" style="top:150px">'
 + it("debbie.jpg", 'A assistente <b>Debbie Bosanek</b> recebe <b class="hl">US$ 3 milhões.</b>', "Cerca de R$ 17,4 milhões")
 + it("hamburg.jpg", '<b>Marc Hamburg</b>, diretor financeiro da Berkshire, recebe <b class="hl">US$ 2 milhões.</b>', "Cerca de R$ 11,6 milhões")
 + it("sede.jpg", 'Cada um dos cerca de 24 funcionários da sede com 6 meses de casa recebe <b class="hl">ao menos US$ 100 mil.</b>', "Cerca de R$ 579 mil")
 + it("", 'Um fundo de <b class="hl">US$ 20 milhões</b> vai cobrir despesas médicas e emergências de 28 pessoas próximas.', "", "#FFB400")
 + '</div>')
s4 = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}
h2{{top:150px}}
.sub{{position:absolute;left:70px;right:70px;top:300px;font-size:34px;line-height:1.42;color:#3d4a49}}
.ph{{position:absolute;left:70px;right:70px;top:520px;height:720px;border-radius:30px;background:url({A}retrato1.jpg) 50% 25%/cover}}
</style></head><body><img class="lg" src="assets/logo_infobolsa_claro.png">
<h2>Mais de 99% da fortuna vai para a <span class="hl">caridade.</span></h2>
<div class="sub">As ações da Berkshire, cerca de <b>US$ 157 bilhões</b> (uns R$ 908 bilhões), vão para a fundação da família. Os três filhos têm até o fim de 2034 para doar tudo.</div>
<div class="ph"></div><div class="ar">@infobolsainvestimentos</div>{SCRIPT}</body></html>'''
s5 = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}
body{{background:#162526;color:#fff}}
.c{{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}}
.c h2{{position:static;font-size:66px;line-height:1.12}}
.c h2 span{{color:#FFB400}}
.c p{{font-size:36px;line-height:1.45;color:#D5DEDC;margin-top:34px}}
.c p b{{color:#fff}}
.ar{{color:#9FB3B0}}
</style></head><body><img class="lg" src="assets/logo_infobolsa.png">
<div class="c"><h2>A lição vale para qualquer patrimônio: <span>sucessão se planeja antes.</span></h2>
<p>Buffett deixou tudo definido: quanto vai para cada um, quem cuida da divisão e até o prazo das doações.</p>
<p>Com isso, a família não precisa decidir nada no meio do luto. <b>Se esse assunto ainda não está resolvido na sua casa, coloque na agenda de 2027.</b></p></div>
<div class="ar">@infobolsainvestimentos</div>{SCRIPT}</body></html>'''
for i, h in enumerate([capa, s2, s3, s4, s5], 1):
    open("bf.html", "w").write(h)
    os.system(f"python3 render.py bf.html {OUT}/{i}.png >/dev/null")
os.remove("bf.html")
