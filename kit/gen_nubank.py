#!/usr/bin/env python3
"""Qual cartão do Nubank vale mais a pena (condições de dez/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import pasta, pagina

OUT = "../pronto/2026-12-nubank"
os.makedirs(OUT, exist_ok=True)

css = '''<style>.tit h1 span{color:inherit!important}
.tb{position:absolute;left:34px;right:34px;top:76px;display:grid;grid-template-columns:190px 1fr 1fr 1fr;font-size:26px}
.tb>div{border-bottom:3px solid #cdd9d3;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:98px;padding:6px 4px}
.tb .lb{align-items:flex-start;font-size:29px;font-weight:600;color:#162526}
.tb .hd{min-height:56px;font-size:21px;letter-spacing:3px;color:#7b8f8a;font-weight:600}
.tb b{font-size:28px;color:#162526;white-space:nowrap}
.tb small{font-size:18px;color:#7b8f8a;line-height:1.25;margin-top:2px}
.tb .no{color:#7b8f8a}
.cd{width:168px;height:104px;border-radius:12px;position:relative;box-shadow:0 8px 18px rgba(22,37,38,.18);text-align:left}
.cd i{position:absolute;left:14px;top:10px;font-style:normal;font-weight:800;font-size:30px;letter-spacing:-1px}
.cd s{position:absolute;left:16px;top:50px;width:24px;height:18px;border-radius:4px;background:#e8c46a;text-decoration:none}
.cd em{position:absolute;left:14px;bottom:8px;font-style:normal;font-size:12px;letter-spacing:1px;font-weight:600}
.cd u{position:absolute;right:12px;bottom:8px;width:30px;height:18px;text-decoration:none;background:radial-gradient(circle at 9px 9px,#eb001b 9px,transparent 9.5px),radial-gradient(circle at 21px 9px,#f79e1b 9px,transparent 9.5px)}
</style>'''


def card(bg, cor, nome):
    return f'<div class="cd" style="background:{bg}"><i style="color:{cor}">nu</i><s></s><em style="color:{cor}">{nome}</em><u></u></div>'


C = [card("linear-gradient(135deg,#9b3be8,#6a0dbd)", "#fff", "GOLD"),
     card("linear-gradient(135deg,#ece9e3,#bdb7ad)", "#3a3630", "CROMA"),
     card("linear-gradient(135deg,#3b1650,#160a20)", "#fff", "ULTRAVIOLETA")]
R = [("Cartão", C),
     ("Mensalidade", ["<b>Grátis</b>", "<b>R$ 39</b><small>R$ 468 por ano</small>", "<b>R$ 89</b><small>R$ 1.068 por ano</small>"]),
     ("Cashback", ['<span class="no">Não tem</span>', "<b>0,80%</b><small>ou 1,4 ponto por US$</small>", "<b>1,25%</b><small>ou 2,2 pontos por US$</small>"]),
     ("Salas VIP", ['<span class="no">Não tem</span>', '<span class="no">Não tem</span>', "<b>4 por ano</b><small>Priority Pass<br>+ sala em Guarulhos</small>"]),
     ("Destaque", ['<span class="no">Sem custo</span>', "<b>5% de volta</b><small>em +25 assinaturas</small>", "<b>IOF zero</b><small>em compras no exterior</small>"]),
     ("Isenção", ['<span class="no">Já é grátis</span>', "<b>R$ 4 mil/mês</b><small>na fatura ou R$ 30 mil<br>guardados</small>", "<b>R$ 8 mil/mês</b><small>na fatura ou R$ 50 mil<br>guardados</small>"])]
cells = '<div class="hd"></div><div class="hd">ROXINHO</div><div class="hd">CROMA</div><div class="hd">ULTRAVIOLETA</div>'
for lb, vs in R:
    cells += f'<div class="lb">{lb}</div>' + "".join(f"<div>{v}</div>" for v in vs)
corpo = pasta(458, 765, "Cartões Nubank", css + f'<div class="tb">{cells}</div>', "verde")
html = pagina("verde", "Qual cartão do Nubank vale mais a pena?", "Os 3 cartões lado a lado. Salva pra comparar depois 👇", corpo,
              ["Condições de dez/2026 divulgadas pelo Nubank. Podem mudar: confira no app.",
               "Não é recomendação de compra ou venda."], tsize=66)
open("t.html", "w").write(html)
os.system(f"python3 render.py t.html {OUT}/1.png >/dev/null")
os.remove("t.html")
