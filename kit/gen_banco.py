#!/usr/bin/env python3
"""Carrossel: 5 coisas que o seu banco não faz questão de te contar."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

BASE = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.cx{position:absolute;left:84px;right:84px;top:230px;bottom:90px;display:flex;flex-direction:column;justify-content:center}
.nb{align-self:flex-start;flex:none;display:inline-flex;align-items:center;justify-content:center;width:84px;height:84px;border-radius:50%;background:#162526;color:#FFB400;font-weight:700;font-size:44px;margin-bottom:26px}
.h{font-weight:700;font-size:64px;line-height:1.12;letter-spacing:-1px;color:#162526}
.p{font-size:40px;line-height:1.42;color:#2b3d3c;margin-top:28px}
.p b{color:#162526}
.bx{margin-top:40px;background:#162526;border-radius:30px;padding:34px 40px;color:#fff;font-size:36px;line-height:1.35}
.bx b{color:#FFB400}
.bx.v{background:#e3f3e9;color:#162526}
.bx.v b{color:#0f7a43}
.lei{display:none}
"""


def pag(corpo, extra=""):
    h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
         f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{BASE}{extra}</style></head>'
            f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526"><div class="luz"></div>{curva("branco")}{h}{corpo}{SCRIPT}</body></html>')


S = []

# 1. Capa com logos
L = [("assets/logo_nu_pad.svg", "#820ad1", 0), ("assets/logos_b3/ITUB4.png", "#ec7000", 0), ("assets/logos_b3/BBAS3.png", "#fcfc30", 0),
     ("assets/logos_b3/BBDC4.png", "#cc092f", 0), ("assets/logos_b3/SANB11.png", "#ec0000", 0), ("assets/logo_inter_txt.svg", "#ff7a00", 0),
     ("assets/logo_si_picpay.svg", "#11c76f", 44), ("assets/logo_si_mercadopago.svg", "#00b1ea", 34)]
CSS1 = """
.cp{position:absolute;left:84px;right:84px;top:290px}
.cp .h{font-size:84px;line-height:1.05;letter-spacing:-2px;font-weight:400}
.cp .h b{font-weight:700}
.cp .s{margin-top:22px;font-size:34px;color:#3f5552}
.gd{position:absolute;left:84px;right:84px;bottom:130px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.gd div{aspect-ratio:1;border-radius:36px;overflow:hidden;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 30px rgba(22,37,38,.12)}
.gd img{width:100%;height:100%;object-fit:contain;box-sizing:border-box}
"""
logos = "".join(f'<div style="background:{c}"><img src="{s}" style="padding:{p}px"></div>' for s, c, p in L)
S.append(pag('<div class="cp"><div class="h"><b>5 coisas</b> que o seu banco não faz questão de te contar</div>'
             '<div class="s">🤫 Vale para qualquer banco. Arrasta para o lado 👉</div></div>'
             f'<div class="gd">{logos}</div>', CSS1))

# 2. Tarifa
S.append(pag('<div class="cx"><div class="nb">1</div><div class="h">Conta sem tarifa existe, e é lei.</div>'
             '<div class="p">Todo banco tem que oferecer de graça um pacote com os <b>serviços essenciais</b>: cartão de débito, 4 saques e 2 transferências por mês, extratos e consultas pelo app. E o Pix é gratuito para pessoa física.</div>'
             '<div class="bx">Uma tarifa de R$ 35 por mês custa <b>R$ 420 por ano</b>. Se você não usa o pacote, peça para trocar.</div>'
             '<div class="lei">Resolução CMN nº 3.919/2010 e Resolução BCB nº 19/2020.</div></div>'))

# 3. Dinheiro parado
S.append(pag('<div class="cx"><div class="nb">2</div><div class="h">Seu saldo parado está trabalhando. Para o banco.</div>'
             '<div class="p">O dinheiro esquecido na conta corrente <b>não rende nada</b> para você. Enquanto isso, o banco usa esse saldo para emprestar a outras pessoas, cobrando juros.</div>'
             '<div class="bx v">R$ 5 mil num CDB de liquidez diária que paga 100% do CDI rendem cerca de <b>R$ 580 líquidos em um ano</b>. Na conta corrente, rendem zero.</div>'
             '<div class="lei">Cálculo com CDI de 13,65% ao ano e IR de 15%.</div></div>'))

# 4. Cheque especial
S.append(pag('<div class="cx"><div class="nb">3</div><div class="h">Cheque especial não é extensão do seu salário.</div>'
             '<div class="p">Ele aparece no app como se fosse saldo, mas é <b>empréstimo</b>. E dos mais caros: o banco pode cobrar até 8% ao mês. O rotativo do cartão vai pelo mesmo caminho.</div>'
             '<div class="bx">8% ao mês viram <b>mais de 150% ao ano</b>. Se entrou nele, troque por um empréstimo pessoal mais barato e saia o quanto antes.</div>'
             '<div class="lei">Resolução CMN nº 4.765/2019.</div></div>'))

# 5. Produto do gerente
CSS5 = """
.qs{margin-top:30px;display:flex;flex-direction:column;gap:16px}
.qs div{display:flex;gap:20px;align-items:center;background:#fff;border:1.5px solid #e3ece7;border-radius:22px;padding:24px 28px;font-size:35px;font-weight:600;color:#162526;box-shadow:0 8px 20px rgba(22,37,38,.05)}
.qs i{font-style:normal;flex:none;width:52px;height:52px;border-radius:50%;background:#FFB400;color:#162526;display:flex;align-items:center;justify-content:center;font-weight:700}
"""
S.append(pag('<div class="cx"><div class="nb">4</div><div class="h">Nem todo "investimento" do gerente é investimento.</div>'
             '<div class="p">Título de capitalização funciona como um sorteio, e previdência com taxa alta come o seu rendimento. Antes de assinar, pergunte:</div>'
             '<div class="qs"><div><i>?</i>Quanto rende, em % do CDI?</div><div><i>?</i>Quais taxas eu pago?</div><div><i>?</i>Posso resgatar quando eu quiser?</div></div>'
             '<div class="p" style="margin-top:22px">Não soube responder? <b>Não assina.</b></div></div>', CSS5))

# 6. Portabilidade
S.append(pag('<div class="cx"><div class="nb">5</div><div class="h">Você pode levar salário e dívidas para outro banco.</div>'
             '<div class="p">Mesmo que a empresa pague seu salário num banco que você não escolheu, dá para pedir a <b>portabilidade</b> e receber direto em outro, sem custo.</div>'
             '<div class="p">Com dívida é igual: se outro banco oferece juros menores no seu empréstimo, você pode <b>transferir a dívida</b> para ele.</div>'
             '<div class="lei">Resoluções CMN nº 3.402/2006 e nº 4.292/2013.</div></div>'))

# 7. Fechamento
CSS7 = """
.fc{position:absolute;left:84px;right:84px;top:230px;bottom:90px;display:flex;flex-direction:column;justify-content:center}
.fc .h{font-size:70px}
.fc .p{font-size:38px}
.bt{display:flex;gap:20px;margin-top:50px}
.bt div{flex:1;border-radius:26px;padding:28px;text-align:center;font-weight:700;font-size:32px}
"""
S.append(pag('<div class="fc"><div class="h">Seu dinheiro tem que trabalhar para você, não para o banco.</div>'
             '<div class="p">Comece pela mais fácil: abra o app agora e veja quanto está parado na conta corrente.</div>'
             '<div class="bt"><div style="background:#162526;color:#FFB400">💾 Salva</div><div style="background:#0f7a43;color:#fff">📤 Manda pra alguém</div></div>'
             '<div class="p" style="margin-top:40px">E me segue para mais dicas como essas 👉 <b>@infobolsainvestimentos</b></div></div>', CSS7))

for i, h in enumerate(S, 1):
    open(f"k{i}.html", "w").write(h)
