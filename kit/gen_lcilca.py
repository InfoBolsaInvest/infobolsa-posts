#!/usr/bin/env python3
"""Carrossel 08/12/2026: IOF sobre novas aplicações em LCI e LCA (pacote fiscal de 07/12)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

BASE = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.cx{position:absolute;left:84px;right:84px;top:230px;bottom:90px;display:flex;flex-direction:column;justify-content:center}
.tag{font-size:24px;font-weight:700;letter-spacing:3px;color:#0f7a43;margin-bottom:16px}
.h{font-weight:700;font-size:62px;line-height:1.1;letter-spacing:-1px;color:#162526}
.h span{font-weight:400}
.p{font-size:38px;line-height:1.4;color:#2b3d3c;margin-top:26px}
.p b{color:#162526}
.bx{margin-top:36px;background:#162526;border-radius:30px;padding:32px 38px;color:#fff;font-size:34px;line-height:1.35}
.bx b{color:#FFB400}
.bx small{display:block;font-size:24px;color:#9fc9b0;margin-top:10px}
"""


def pag(corpo, extra=""):
    h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
         f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{BASE}{extra}</style></head>'
            f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}{corpo}{SCRIPT}</body></html>')


S = []

# 1. Capa com o Lula grande
CSS1 = """
.fx{position:absolute;left:60px;right:60px;top:210px;height:720px;border-radius:40px;overflow:hidden;background:#162526}
.fx img{width:100%;height:100%;object-fit:cover;object-position:center 18%}
.fx .bd{position:absolute;left:28px;top:28px;background:#FFB400;color:#162526;border-radius:16px;padding:12px 22px;font-size:28px;font-weight:700;letter-spacing:1px}
.cp{position:absolute;left:84px;right:84px;top:968px}
.cp h1{margin:0;font-size:76px;line-height:1.04;letter-spacing:-2.5px;color:#162526;font-weight:700}
.cp h1 span{font-weight:400}
.cp .s{margin-top:22px;font-size:33px;color:#3f5552;line-height:1.3}
"""
S.append(pag('<div class="fx"><img src="assets/lula.jpg"><div class="bd">PACOTE FISCAL</div></div>'
             '<div class="cp"><h1>LCI e LCA vão pagar imposto <span>nas novas aplicações</span></h1>'
             '<div class="s">O que muda no seu dinheiro 👉</div></div>', CSS1))

# 2. O que foi anunciado
CSS2 = """
.ls{margin-top:30px;display:flex;flex-wrap:wrap;gap:14px}
.ls div{background:#fff;border:2px solid #cdd9d3;border-radius:18px;padding:14px 24px;font-size:32px;font-weight:700;color:#162526}
.ls div.ok{background:#e3f3e9;border-color:#0f7a43;color:#0f7a43}
"""
S.append(pag('<div class="cx"><div class="tag">O QUE FOI ANUNCIADO</div>'
             '<div class="h">IOF em títulos que hoje <span>não pagam Imposto de Renda</span></div>'
             '<div class="p">Ontem (07/12), no pacote para arrumar as contas públicas, o governo disse que vai editar um <b>decreto</b> cobrando IOF desses investimentos:</div>'
             '<div class="ls"><div class="ok">LCI</div><div class="ok">LCA</div><div>CRI</div><div>CRA</div><div>Debêntures incentivadas</div></div>'
             '<div class="bx">A cobrança vai ser <b>equivalente a um IR de 5%</b> sobre o rendimento.<small>Dario Durigan, ministro da Fazenda</small></div></div>', CSS2))

# 3. Quem já tem
CSS3 = """
.dv{margin-top:40px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.dv>div{border-radius:30px;padding:32px 30px}
.dv .ic{font-size:56px;line-height:1}
.dv b{display:block;font-size:38px;margin:16px 0 10px;color:#162526;line-height:1.15}
.dv p{margin:0;font-size:29px;line-height:1.35;color:#2b3d3c}
"""
S.append(pag('<div class="cx"><div class="tag">QUEM JÁ TEM</div>'
             '<div class="h">Já investiu? <span>Para você, nada muda.</span></div>'
             '<div class="p">A cobrança vale só para o dinheiro que entrar <b>depois que o decreto valer</b>. O que já está aplicado fica de fora.</div>'
             '<div class="dv"><div style="background:#e3f3e9"><div class="ic">✅</div><b>Já aplicado</b><p>Continua sem imposto, como foi contratado.</p></div>'
             '<div style="background:#fff3d6"><div class="ic">⚠️</div><b>Nova aplicação</b><p>Feita depois do decreto, passa a pagar o IOF.</p></div></div>'
             '<div class="bx">"Não pega o estoque, pega só o fluxo."<small>Bruno Moretti, ministro do Planejamento</small></div></div>', CSS3))

# 4. Quanto tira
CSS4 = """
.vl{margin-top:34px;border-top:3px solid #cdd9d3}
.vl .r{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #cdd9d3;padding:24px 4px;font-size:34px;color:#3f5552}
.vl .r b{font-size:44px;color:#162526}
.vl .r.n b{color:#c0392b}
"""
S.append(pag('<div class="cx"><div class="tag">NA PRÁTICA</div>'
             '<div class="h">Quanto isso tira <span>do seu rendimento</span></div>'
             '<div class="p">Exemplo: <b>R$ 10.000,00</b> numa LCA que paga <b>92% do CDI</b>, por 1 ano.</div>'
             '<div class="vl"><div class="r"><span>Hoje, sem imposto</span><b class="num">R$ 1.255,80</b></div>'
             '<div class="r"><span>Com o novo IOF (5%)</span><b class="num">R$ 1.193,01</b></div>'
             '<div class="r n"><span>Diferença em 1 ano</span><b class="num">R$ 62,79</b></div></div>'
             '<div class="p" style="font-size:30px">Ou seja: de cada R$ 100,00 que a LCA render, uns <b>R$ 5,00</b> ficam com o governo.</div></div>', CSS4))

# 5. Ainda vale a pena
CSS5 = """
.cm{margin-top:36px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.cm>div{border-radius:30px;padding:30px;text-align:center}
.cm .k{font-size:26px;font-weight:700;letter-spacing:2px}
.cm .v{font-size:84px;font-weight:700;letter-spacing:-2px;line-height:1.1;margin:12px 0 4px}
.cm p{margin:0;font-size:27px;line-height:1.3}
"""
S.append(pag('<div class="cx"><div class="tag">AINDA VALE A PENA?</div>'
             '<div class="h">A LCA continua boa, <span>mas a vantagem diminui</span></div>'
             '<div class="p">Para empatar com uma LCA de 92% do CDI, um CDB (que paga IR de 15% depois de 2 anos) precisa render:</div>'
             '<div class="cm"><div style="background:#e3f3e9;color:#0f7a43"><div class="k">HOJE</div><div class="v num">108%</div><p style="color:#2b3d3c">do CDI</p></div>'
             '<div style="background:#162526;color:#FFB400"><div class="k">COM O IOF</div><div class="v num">103%</div><p style="color:#fff">do CDI</p></div></div>'
             '<div class="p" style="font-size:30px">Antes de aplicar, compare sempre a LCI ou LCA com um CDB do mesmo prazo.</div></div>', CSS5))

# 6. O que falta saber
CSS6 = """
.qs{margin-top:34px;display:flex;flex-direction:column;gap:16px}
.qs div{display:flex;gap:22px;align-items:center;background:#fff;border:1.5px solid #e3ece7;border-radius:22px;padding:24px 28px;font-size:33px;font-weight:600;color:#162526;box-shadow:0 8px 20px rgba(22,37,38,.05)}
.qs i{font-style:normal;flex:none;width:54px;height:54px;border-radius:50%;background:#FFB400;color:#162526;display:flex;align-items:center;justify-content:center;font-weight:700}
"""
S.append(pag('<div class="cx"><div class="tag">O QUE AINDA FALTA SABER</div>'
             '<div class="h">O decreto <span>ainda não saiu</span></div>'
             '<div class="qs"><div><i>?</i>A alíquota exata do IOF</div><div><i>?</i>A data em que a cobrança começa</div><div><i>?</i>A lista final de títulos</div></div>'
             '<div class="bx">Como é decreto, <b>não precisa passar pelo Congresso</b>. O governo espera arrecadar <b>R$ 4 bilhões</b> com isso em 2027.</div></div>', CSS6))

# 7. Fechamento
CSS7 = """
.bt{display:flex;gap:20px;margin-top:46px}
.bt div{flex:1;border-radius:26px;padding:28px;text-align:center;font-weight:700;font-size:32px}
"""
S.append(pag('<div class="cx"><div class="h" style="font-size:68px">Resumo: <span>quem já tem não paga, quem aplicar depois vai pagar.</span></div>'
             '<div class="p">Assim que o decreto sair, eu volto aqui com a alíquota e a data certinha.</div>'
             '<div class="bt"><div style="background:#162526;color:#FFB400">💾 Salva</div><div style="background:#0f7a43;color:#fff">📤 Manda pra alguém</div></div>'
             '<div class="p" style="margin-top:40px">E me segue para não perder 👉 <b>@infobolsainvestimentos</b></div></div>', CSS7))

for i, h in enumerate(S, 1):
    open(f"l{i}.html", "w").write(h)
