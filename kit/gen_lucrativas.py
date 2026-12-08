#!/usr/bin/env python3
"""As 5 empresas mais lucrativas do Brasil, lucro dos 12 meses até o 3T26 (Status Invest, 08/12/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import pasta, pagina
OUT="../pronto/2026-12-lucrativas"
os.makedirs(OUT, exist_ok=True)
def render(html,n):
    open("t.html","w").write(html); os.system(f"python3 render.py t.html {OUT}/{n}.png >/dev/null"); os.remove("t.html")
L=[("PETR4","Petrobras","140,4"),("ITUB4","Itaú","47,7"),("BBDC4","Bradesco","26,5"),("BPAC11","BTG Pactual","19,0"),("ABEV3","Ambev","15,7")]
css='''<style>.tit h1 span{color:inherit!important}.pd{position:absolute;left:0;right:0;top:70px;height:470px}
.pc{position:absolute;bottom:0;width:260px;border-radius:20px 20px 0 0;background:linear-gradient(180deg,#e2f0e8,#cfe6d8);border:1.5px solid var(--borda);border-bottom:0;text-align:center}
.pc img{width:104px;height:104px;border-radius:20px;position:absolute;left:78px;top:-56px;box-shadow:0 8px 20px rgba(22,37,38,.18)}
.pc .rk{position:absolute;top:62px;left:0;right:0;font-size:60px;font-weight:700;color:#0f7a43}
.pc .nm{position:absolute;left:0;right:0;font-size:27px;font-weight:600;color:var(--fg)}
.pc .vl{position:absolute;left:0;right:0;font-size:36px;font-weight:700;color:var(--fg)}
.pc.o1{background:linear-gradient(180deg,#FFB400,#ffd166);border-color:#e6a200}.pc.o1 .rk{color:#162526}
.rw{position:absolute;left:34px;right:34px;height:96px;border-radius:20px;background:#fff;border:1.5px solid var(--borda);display:flex;align-items:center;gap:20px;padding:0 24px}
.rw i{font-style:normal;font-size:38px;font-weight:700;color:#0f7a43;width:48px}.rw img{width:64px;height:64px;border-radius:14px}.rw span{flex:1;font-size:32px;font-weight:600}.rw b{font-size:36px;font-weight:700}</style>'''
def col(i,x,h,o=""):
    t,n,v=L[i]
    return f'<div class="pc {o}" style="left:{x}px;height:{h}px"><img src="assets/logos_b3/{t}.png"><div class="rk">{i+1}º</div><div class="nm" style="top:{h-150}px">{n}</div><div class="vl" style="top:{h-100}px">R$ {v} bi</div></div>'
pod=f'<div class="pd">{col(1,50,340)}{col(0,314,430,"o1")}{col(2,578,310)}</div>'
rows="".join(f'<div class="rw" style="top:{562+j*104}px"><i>{j+4}º</i><img src="assets/logos_b3/{L[j+3][0]}.png"><span>{L[j+3][1]}</span><b>R$ {L[j+3][2]} bi</b></div>' for j in range(2))
corpo=pasta(458,775,"Lucro líquido, últimos 12 meses",css+pod+rows,"verde")
render(pagina("verde","As 5 empresas <span>mais lucrativas</span> do Brasil","Quanto elas ganharam nos últimos 12 meses 👇",corpo,["Lucro líquido dos acionistas do 4T25 ao 3T26. Fonte: Status Invest, 08/12/2026.","Não é recomendação de compra ou venda."],tsize=66),1)

