#!/usr/bin/env python3
"""6 posts estilo Twitter (fundo branco), 15/12/2026."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from gen_inst import SELO, SCRIPT
OUT = "../pronto/2026-12-15-twitter"; os.makedirs(OUT, exist_ok=True)
DATA = "15/12/2026"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#fff;font-family:'Inter',Helvetica,Arial,sans-serif;color:#0f1419;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.hd{display:flex;align-items:center;gap:24px;margin-bottom:30px}
.hd img.av{width:116px;height:116px;border-radius:50%;object-fit:cover;background:#162526}
.nm{font-size:38px;font-weight:700;display:flex;align-items:center;gap:10px;letter-spacing:-.3px}
.nm svg{width:36px;height:36px}
.ar{font-size:32px;color:#536471;margin-top:2px}
p{font-size:41px;line-height:1.36;letter-spacing:-.2px;margin-bottom:26px}
b{font-weight:700}
.fn{position:absolute;left:80px;right:80px;bottom:44px;font-size:21px;line-height:1.45;color:#8b98a5;text-align:center}
.lg{border-radius:28px;overflow:hidden;display:block;object-fit:cover}
.grn{color:#00a650}.red{color:#e0245e}
/* engie */
.lst{display:flex;align-items:center;gap:30px;margin-bottom:26px}
.lst ul{list-style:none;flex:1}.lst li{font-size:41px;line-height:1.5}
.tile{border-radius:30px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.tile img{width:100%;height:100%;object-fit:cover}
/* tabela comparativa */
.cmp{border:1px solid #cfd9de;border-radius:30px;padding:28px 34px}
.cmp .top{display:grid;grid-template-columns:1fr 1.1fr 1fr;align-items:center;text-align:center;margin-bottom:12px}
.cmp .top img{width:150px;height:150px;border-radius:30px;justify-self:center}
.cmp .vs{font-size:54px;font-weight:900;font-style:italic}
.cmp .r{display:grid;grid-template-columns:1fr 1.1fr 1fr;align-items:center;text-align:center;height:84px;border-top:1px solid #eff3f4}
.cmp .r span{font-size:25px;color:#536471;font-weight:600;line-height:1.15}
.cmp .r b{font-size:40px}
/* grid de ações */
.g4{display:grid;gap:18px}
.card{border:1px solid #cfd9de;border-radius:28px;padding:24px 12px;text-align:center}
.card img{width:120px;height:120px;border-radius:26px;display:block;margin:0 auto 14px}
.card h4{font-size:34px;font-weight:800;margin-bottom:12px}
.card .k{font-size:20px;color:#536471;margin-top:12px}
.card .v{font-size:32px;font-weight:700;margin-top:2px}
/* salário */
.sm{display:flex;align-items:center;gap:20px}
.sm .col{display:flex;flex-direction:column;gap:16px}
.sm .it{display:flex;align-items:center;gap:20px}
.sm .it img{width:96px;height:96px;border-radius:22px;border:1px solid #e1e8ed}
.sm .it small{display:block;font-size:22px;color:#536471;font-weight:600}
.sm .it b{font-size:44px;font-weight:800;line-height:1;white-space:nowrap}
.sm .br{font-size:520px;font-weight:200;line-height:.8;color:#0f1419;margin:0 6px;transform:scaleX(.35)}
.sm .tot{flex:1;text-align:center}
.sm .tot>b{display:block;font-size:74px;font-weight:900;letter-spacing:-1px;white-space:nowrap}.sm .tot span b{font-weight:800;color:#0f1419}
.sm .tot span{font-size:29px;line-height:1.35;color:#333;display:block;margin-top:8px}
/* cortes */
.duo{display:flex;gap:18px;height:520px}
.duo .ph{flex:1;border-radius:28px;background:url(assets/lula.jpg) 50% 8%/cover}
.duo .pr{flex:1;display:flex;flex-direction:column;gap:18px}
.duo .pr div{flex:1;border-radius:28px;color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 30px}
.duo .pr small{font-size:30px;font-weight:700;line-height:1.1}
.duo .pr b{font-size:70px;font-weight:900;letter-spacing:-1px;margin-top:8px}
"""
HD = (f'<div class="hd"><img class="av" src="assets/foto.png"><div><div class="nm">Douglas Medeiros {SELO}</div>'
      f'<div class="ar">@infobolsainvestimentos</div></div></div>')
def page(body, fn=""):
    f = f'<div class="fn">{fn}</div>' if fn else ""
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body><div class="wrap">{HD}{body}</div>{f}{SCRIPT}</body></html>')
L = lambda t: f"assets/logos_b3/{t}.png"
NR = f"Não é uma recomendação de compra ou venda."
posts = {}

# 1 ENGIE
posts["1-engie"] = page(
 '<p style="margin-bottom:14px">🚨 <b>Quanto a Engie fatura por:</b> 👇💰</p>'
 '<div class="lst"><ul><li><b>Ano:</b> R$ 14 bilhões</li><li><b>Mês:</b> R$ 1,17 bilhão</li><li><b>Dia:</b> R$ 38,4 milhões</li>'
 '<li><b>Hora:</b> R$ 1,6 milhão</li><li><b>Minuto:</b> R$ 26,7 mil</li></ul>'
 f'<div class="tile" style="width:330px;height:330px;background:#00A7FF"><img src="{L("EGIE3")}"></div></div>'
 '<p>Sim, a Engie fatura <b>16 salários mínimos por minuto.</b> Enquanto você lia esse post, ela faturou uns <b>R$ 13 mil.</b> 🔥💰</p>',
 f"Receita líquida dos últimos 12 meses (4T25 a 3T26): R$ 14,01 bilhões. Salário mínimo de R$ 1.621. Fonte: StatusInvest. {NR}")

# 2 BB x BRADESCO
rows = [("Lucro 3T26", "R$ 1,27 bi", "red", "R$ 7,11 bi", "grn"),
        ("ROE", "2,8%", "red", "16,1%", "grn"),
        ("Inadimplência<br>+90 dias", "6,08%", "red", "4,60%", "grn"),
        ("Carteira de<br>crédito", "R$ 1,30 tri", "", "R$ 1,15 tri", ""),
        ("Valor de<br>mercado", "R$ 85,8 bi", "", "R$ 145,8 bi", ""),
        ("DY 12m", "3,82%", "red", "11,80%", "grn")]
tb = "".join(f'<div class="r"><b class="{c1}">{a}</b><span>{n}</span><b class="{c2}">{b}</b></div>' for n, a, c1, b, c2 in rows)
posts["2-bb-bradesco"] = page(
 '<p>🚨 <b>Banco do Brasil x Bradesco:</b> o 3º trimestre mostrou dois bancos indo em direções opostas 👇</p>'
 f'<div class="cmp"><div class="top"><img src="{L("BBAS3")}"><div class="vs">VS</div><img src="{L("BBDC4")}"></div>{tb}</div>',
 f"Lucro ajustado (BB) e recorrente (Bradesco) do 3T26, segundo as empresas. Valor de mercado e DY do StatusInvest em {DATA}. {NR}")

# 3 CORTES
posts["3-cortes"] = page(
 '<p>💰✂️ <b>URGENTE:</b> governo Lula propõe tirar <b>R$ 17,9 bilhões</b> do Orçamento de 2027.</p>'
 '<p>Na lista: <b>R$ 2 bilhões do Pé-de-Meia Universitário</b> e <b>R$ 1 bilhão do Farmácia Popular.</b> Os cortes abrem espaço para mais emendas parlamentares.</p>'
 '<div class="duo"><div class="ph"></div><div class="pr">'
 '<div style="background:#1351B4"><small>Pé-de-Meia<br>Universitário</small><b>−R$ 2 bi</b></div>'
 '<div style="background:#D7262F"><small>Farmácia<br>Popular</small><b>−R$ 1 bi</b></div></div></div>')

# 4 DIVIDENDOS MENSAIS
acs = [("ALOS3", "26,85", "13,05%", "3,51"), ("BBDC3", "12,42", "11,81%", "1,47"),
       ("BEES3", "9,07", "9,67%", "0,88"), ("ITUB3", "41,94", "2,07%", "0,87")]
cards = "".join(f'<div class="card"><img src="{L(t)}"><h4>{t}</h4><div class="k">Cotação</div><div class="v">R$ {p}</div>'
                f'<div class="k">DY 12m</div><div class="v grn">{d}</div><div class="k">Pagou 12m</div><div class="v">R$ {v}</div></div>' for t, p, d, v in acs)
posts["4-dividendos-mensais"] = page(
 '<p>🚨 <b>4 ações que pagam dividendos TODO MÊS</b> 💸</p><p>Quer ver dinheiro caindo na conta todo mês? Olha essas 👇</p>'
 f'<div class="g4" style="grid-template-columns:repeat(4,1fr)">{cards}</div>',
 f"Cotação, DY e proventos dos últimos 12 meses do StatusInvest em {DATA}. Dividendos passados não garantem dividendos futuros. {NR}")

# 5 PETR4 x VALE3
pv = [("PETR4", "Petrobras", "39,05", "12,41%", "4,88"), ("VALE3", "Vale", "55,64", "3,65%", "2,03")]
cards = "".join(f'<div class="card" style="padding:34px 20px"><img src="{L(t)}" style="width:180px;height:180px;border-radius:36px"><h4 style="font-size:44px;margin-bottom:0">{t}</h4>'
                f'<div class="k" style="font-size:24px;margin-top:2px">{n}</div><div class="v" style="font-size:52px;margin-top:20px">R$ {p}</div>'
                f'<div class="k">DY 12m</div><div class="v grn">{d}</div><div class="k">Pagou por ação em 12m</div><div class="v">R$ {v}</div></div>' for t, n, p, d, v in pv)
posts["5-petr-vale"] = page(
 '<p>🚨 <b>Petrobras ou Vale?</b> As duas gigantes da bolsa. Uma vive do <b>petróleo</b>, a outra do <b>minério de ferro.</b></p><p>Qual vai pra sua carteira? Comenta aqui 👇</p>'
 f'<div class="g4" style="grid-template-columns:1fr 1fr">{cards}</div>',
 f"Cotação, DY e proventos dos últimos 12 meses do StatusInvest em {DATA}. {NR}")

# 6 SALÁRIO MÍNIMO
sm = [("PETR4", "PETR4", "39,05"), ("ABEV3", "ABEV3", "15,50"), ("CMIG4", "CMIG4", "11,18"), ("ITUB3", "ITUB3", "41,94"), ("TAEE11", "TAEE4", "12,87")]
its = "".join(f'<div class="it"><img src="{L(l)}"><div><small>{t}</small><b>R$ {p}</b></div></div>' for l, t, p in sm)
posts["6-salario-minimo"] = page(
 '<p>🚨 <b>"Ganho um salário mínimo, não sobra nada pra investir"</b></p><p>Com pouco mais de R$ 120 você já compra 1 ação de cada uma dessas gigantes 👇</p>'
 f'<div class="sm"><div class="col">{its}</div><div class="br">}}</div><div class="tot"><b>R$ 120,54</b><span>e você vira <b>sócio de grandes empresas</b> e começa a receber <b>dividendos!</b></span></div></div>',
 f"Cotações do StatusInvest em {DATA}. {NR}")

for k, h in posts.items():
    open("tw6.html", "w").write(h)
    os.system(f"python3 render.py tw6.html {OUT}/{k}.png >/dev/null")
os.remove("tw6.html")
