#!/usr/bin/env python3
"""Carrossel de história (estilo do post do Marcos, 21/10/2026): André e as parcelas. CTA PLANILHA."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))

CSS = """
@font-face{font-family:"P";font-weight:400;src:url("fonts/sistema/Poppins-Regular.ttf")}
@font-face{font-family:"P";font-weight:700;src:url("fonts/sistema/Poppins-Bold.ttf")}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#f3f2ee}
body{font-family:"P",sans-serif;color:#1c2b29;position:relative}
.tx{position:absolute;left:100px;right:100px;top:0;bottom:110px;display:flex;flex-direction:column;justify-content:center;gap:52px}
.tx p{font-weight:700;font-size:62px;line-height:1.22;letter-spacing:-.5px}
.ar{position:absolute;left:0;right:0;bottom:56px;text-align:center;font-size:24px;color:#9aa5a2}
.cta .s{font-weight:400;font-size:44px;line-height:1.3}
.cta .big{font-weight:700;font-size:150px;line-height:1;letter-spacing:-3px}
.cta mark{background:#FFB400;color:#1c2b29;padding:0 18px}
"""

S = [
    ["André tem 29 anos e ganha R$ 6.500 por mês.", "Não compra nada caro.", "Mesmo assim, todo mês fecha no vermelho."],
    ["Num sábado, o cartão foi recusado no mercado.", "Uma compra de R$ 80.", "Ele tinha certeza de que ainda havia limite."],
    ["Naquela noite, abriu o app do cartão e foi olhando fatura por fatura.", "Contou as parcelas em aberto.", "Eram 14."],
    ["Um celular em 12 vezes.", "A geladeira em 10.", "O curso que ele largou no segundo mês.", "A viagem do ano passado, que ainda estava pagando."],
    ["Nenhuma parcela parecia pesada. A maior era de R$ 320.", "Somadas, davam R$ 2.150 por mês.", "Um terço do salário saía comprometido antes de ele gastar qualquer coisa."],
    ["André abriu uma planilha e criou duas regras:", "anotar toda compra parcelada, com a data da última parcela.", "E não abrir parcela nova enquanto outra não terminasse."],
    ["Em 4 meses, 6 parcelas acabaram.", "Sobraram R$ 900 por mês.", "No sexto mês, ele fez o primeiro investimento da vida."],
    ["O salário era o mesmo.", "A diferença é que agora ele sabia quanto do mês seguinte já estava gasto."],
    ["Parcela pequena não é gasto pequeno.", "É o salário do mês que vem chegando já comprometido."],
]

for i, ps in enumerate(S, 1):
    body = "".join(f"<p>{p.replace('R$ ', 'R$&nbsp;')}</p>" for p in ps)
    html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body><div class="tx">{body}</div><div class="ar">@infobolsainvestimentos</div></body></html>')
    open(f"h{i}.html", "w").write(html)

cta = ('<div class="tx cta" style="gap:34px"><div class="s">Você sabe quanto da sua renda já está parcelado?</div>'
       '<div class="big">Comente<br><mark>PLANILHA</mark></div>'
       '<div class="s">que eu te envio a planilha de controle financeiro da InfoBolsa.</div></div>')
open(f"h{len(S)+1}.html", "w").write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head>'
                                      f'<body>{cta}<div class="ar">@infobolsainvestimentos</div></body></html>')
