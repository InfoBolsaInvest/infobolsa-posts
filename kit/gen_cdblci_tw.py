#!/usr/bin/env python3
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from decimal import Decimal as D, ROUND_HALF_UP
from gen_inst import CSS, FS, SELO, SCRIPT
from base import brl
cdi=D('0.1365'); base=D(10000); q=lambda x:x.quantize(D('0.01'),rounding=ROUND_HALF_UP)
L=[("Poupança","isenta",D('616.78'))]
L+=[(f"CDB {p}%","",q(base*cdi*D(p)/100*D('0.825'))) for p in (100,105,110)]
L+=[(f"LCI/LCA {p}%","isenta",q(base*cdi*D(p)/100)) for p in (85,90,95)]
rows=""
for n,t,v in L:
    m=((1+v/base)**(D(1)/D(12))-1)*100
    tag=f'<small>{t}</small>' if t else ''
    rows+=f'<div class="fiirow"><div><b>{n}</b>{tag}</div><div class="num">{brl(q(m))}%</div><div class="num">R$ {brl(v)}</div></div>'
EXTRA="""
body{background:#fff!important}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:262px;font-weight:400;font-size:54px;line-height:1.2;letter-spacing:-.5px;color:#111}
.t b{font-weight:700}
.tb{position:absolute;left:60px;right:60px;top:455px}
.fiihd,.fiirow{display:grid;grid-template-columns:1.35fr .8fr 1.05fr;align-items:center;text-align:center}
.fiihd{font-size:21px;color:#333;padding-bottom:10px}
.fiirow{height:88px;font-size:40px;color:#222}
.fiihd>div,.fiirow>div{text-align:center!important;justify-self:center}
.fiirow+.fiirow{border-top:2.5px solid #111}
.fiirow b{display:block;line-height:1;font-size:38px;font-weight:700;color:#111}
.fiirow small{display:block;font-size:19px;font-weight:600;color:#1a7a43;margin-top:6px;letter-spacing:.5px;text-transform:uppercase}
.fn{position:absolute;left:60px;right:60px;top:1155px;text-align:center;font-size:23px;line-height:1.55;color:#333}
.fn i{display:block;font-size:26px;margin-bottom:14px}
"""
h=(f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
   f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
html=(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{EXTRA}</style></head>'
 f'<body style="--fg:#111;--sub:#333;--foto:#162526">{h}'
 f'<div class="t">Selic em 13,75%: veja quanto rendem <b>10 MIL REAIS</b> em 1&nbsp;ano&nbsp;👇</div>'
 f'<div class="tb"><div class="fiihd"><div>INVESTIMENTO (% DO CDI)</div><div>POR MÊS</div><div>EM 12 MESES</div></div>{rows}</div>'
 f'<div class="fn"><i>Valores líquidos, já descontado o imposto de renda</i>CDB com IR de 17,50% (prazo acima de 360 dias). LCI, LCA e poupança são isentas de IR.<br>'
 f'Simulação com CDI de 13,65% ao ano. Não é recomendação de compra ou venda.</div>{SCRIPT}</body></html>')
os.makedirs("../pronto/2026-12-10-cdblci",exist_ok=True)
open("tw.html","w").write(html)
os.system("python3 render.py tw.html ../pronto/2026-12-10-cdblci/twitter.png >/dev/null"); os.remove("tw.html")
