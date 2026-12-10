import os
from decimal import Decimal as D, ROUND_HALF_UP
from gen_inst import pasta, pagina
from base import brl
cdi=D('0.1365'); ir=D('0.825'); base=D(10000)
q=lambda x:x.quantize(D('0.01'),rounding=ROUND_HALF_UP)
def cdb(p): return q(base*cdi*(p/D(100))*ir)
def lci(p): return q(base*cdi*(p/D(100)))
chip='<i class="ise">sem IR</i>'
linhas=[("POUPANÇA",D('616.78'),chip,0)]
linhas+=[(f"CDB <b>{p}%</b> CDI",cdb(D(p)),"",0) for p in (100,105,110)]
linhas+=[(f"LCI/LCA <b>{p}%</b> CDI",lci(D(p)),chip,1) for p in (85,90,95)]
rows=''
for n,v,c,h in linhas:
    m=((1+v/base)**(D(1)/D(12))-1)*100
    rows+=f'<div class="cr{" h" if h else ""}"><span>{n}{c}</span><em>{brl(q(m))}% ao mês</em><b>R$ {brl(v)}</b></div>'
css='''<style>.cr{display:flex;align-items:center;justify-content:space-between;height:80px;border-bottom:1px solid var(--linha);padding:0 8px}
.cr:last-child{border-bottom:0}.cr span{font-size:30px;color:var(--sub);display:flex;align-items:center;white-space:nowrap}.cr span b{font-weight:700;color:var(--fg);margin:0 8px}
.ise{font-style:normal;font-size:19px;font-weight:700;color:#fff;background:var(--acc);border-radius:20px;padding:4px 12px;margin-left:12px}
.cr em{font-style:normal;font-size:25px;font-weight:500;color:var(--acc);margin-left:auto;margin-right:28px;text-align:right;white-space:nowrap}.cr>b{font-size:40px;font-weight:700;color:var(--fg);white-space:nowrap}
.cr.h>b{color:var(--acc)}.tit h1{font-weight:400!important;font-size:54px!important;line-height:1.2!important;letter-spacing:-.5px;color:#111!important}.tit h1 b{font-weight:700}.tit p{display:none}</style>'''
miolo=css+f'<div style="position:absolute;left:34px;right:34px;top:74px">{rows}</div>'
corpo=pasta(470,690,"Valores líquidos, já descontado o IR",miolo,"verde")
html=pagina("verde",'Selic em 13,75%: veja quanto rendem <b>10 MIL REAIS</b> em 1&nbsp;ano&nbsp;👇','',corpo,["Rendimento mensal médio já descontado o IR. CDB paga IR de 17,50% (prazo acima de 360 dias); LCI, LCA e poupança são isentas de IR para pessoa física. Simulação com CDI constante de 13,65% ao ano. O rendimento real pode variar.","Não é uma recomendação de compra ou venda."],tsize=54)
open('tcm.html','w').write(html)
os.makedirs('../pronto/2026-12-10-cdblci',exist_ok=True)
os.system('python3 render.py tcm.html ../pronto/2026-12-10-cdblci/mix.png')
print(linhas)
