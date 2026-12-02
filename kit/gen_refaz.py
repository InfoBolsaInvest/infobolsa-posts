#!/usr/bin/env python3
"""Refaz 2 posts (dez/2026): carteira que paga todo mês (4 partes) e qual a sua preferida do momento."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import CSS, FS, SELO, SCRIPT, curva

BASE = """
body{background:linear-gradient(172deg,#ffffff 0%,#ffffff 58%,#eef6f1 100%)!important}
.luz{position:absolute;inset:0;background:radial-gradient(ellipse 760px 620px at 100% 100%,rgba(15,122,67,.07),transparent 70%)}
.cab{top:70px}
.t{position:absolute;left:84px;right:84px;top:245px;font-weight:400;font-size:var(--ts,60px);line-height:1.15;letter-spacing:-1px;color:#162526}
.t b{font-weight:700}
.sb{position:absolute;left:84px;right:84px;font-size:31px;color:#3f5552}
"""


def pag(corpo, ts=60, extra=""):
    h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
         f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{BASE}{extra}</style></head>'
            f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526;--ts:{ts}px"><div class="luz"></div>{curva("branco")}{h}{corpo}{SCRIPT}</body></html>')


# 1. Carteira que paga todo mês
G = [("FIIs de tijolo", "Aluguel todo mês", "Imóveis alugados para empresas", "#e3f3e9", "#0f7a43",
      [("🏢", "KNRI11", "Lajes e galpões"), ("🏬", "HGRU11", "Lojas e varejo"), ("📦", "ALZR11", "Galpões sob medida")]),
     ("FIIs de papel", "Juros na veia", "Recebem juros de CRIs", "#e3eef3", "#1d5f7a",
      [("📄", "VGIR11", "CRIs atrelados ao CDI"), ("📄", "HGCR11", "CRIs diversificados"), ("📄", "MCCI11", "CRIs high grade")]),
     ("Ações", "Lucro dividido", "Empresas maduras que pagam bem", "#fff3d6", "#b87900",
      [("ITSA4", "ITSA4", "Itaúsa"), ("BBSE3", "BBSE3", "BB Seguridade"), ("TAEE11", "TAEE11", "Taesa")]),
     ("Lá fora", "Proteção", "Dólar e outros mercados", "#eceff1", "#162526",
      [("🌎", "WRLD11", "Ações do mundo todo"), ("🇺🇸", "SPXI11", "S&amp;P 500"), ("GOLD11", "GOLD11", "Ouro")])]
CSS1 = """
.g4{position:absolute;left:70px;right:70px;top:450px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.cd{border-radius:30px;padding:26px 24px 20px;position:relative}
.cd .k{font-size:20px;letter-spacing:2px;text-transform:uppercase;font-weight:700;opacity:.75}
.cd .n{position:absolute;right:22px;top:22px;width:48px;height:48px;border-radius:50%;color:#fff;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center}
.cd h3{margin:6px 0 2px;font-size:40px;font-weight:700;line-height:1.1;color:#162526}
.cd p{margin:0 0 12px;font-size:22px;color:#3f5552}
.cd .r{display:flex;align-items:center;gap:14px;background:#fff;border-radius:18px;height:74px;padding:0 14px;margin-top:9px;box-shadow:0 2px 6px rgba(22,37,38,.06)}
.cd .r .ic{flex:none;width:48px;height:48px;border-radius:12px;overflow:hidden;display:flex;align-items:center;justify-content:center;font-size:30px;background:#f1f5f3}
.cd .r .ic img{width:100%;height:100%;object-fit:cover}
.cd .r .tx{display:block!important;line-height:1.1}
.cd .r b{display:block;font-size:29px;font-weight:700;color:#162526}
.cd .r small{display:block;font-size:19px;color:#7b8f8a;margin-top:2px}
"""
cards = ""
for i, (k, h3, p, bg, cor, its) in enumerate(G, 1):
    rs = ""
    for ic, t, d in its:
        ico = f'<img src="assets/logos_b3/{ic}.png">' if os.path.exists(f"assets/logos_b3/{ic}.png") else ic
        rs += f'<div class="r"><div class="ic">{ico}</div><div class="tx"><b>{t}</b><small>{d}</small></div></div>'
    cards += (f'<div class="cd" style="background:{bg}"><div class="k" style="color:{cor}">{k}</div><div class="n" style="background:{cor}">{i}</div>'
              f'<h3>{h3}</h3><p>{p}</p>{rs}</div>')
open("r1.html", "w").write(pag('<div class="t">Carteira que paga todo mês: <b>as 4 partes que não podem faltar</b></div>'
                               f'<div class="g4">{cards}</div>', 56, CSS1))

# 2. Qual a sua preferida
A = [("MGLU3", "Magazine Luiza", "11,82", "+33,41%", "0,69%"), ("PETR4", "Petrobras", "42,18", "+44,25%", "8,69%"),
     ("ITUB4", "Itaú", "42,22", "+9,63%", "7,38%")]
CSS2 = """
.pf{position:absolute;left:70px;right:70px;top:480px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.pf .c{background:#fff;border:1.5px solid #e3ece7;border-radius:32px;padding:30px 18px 24px;text-align:center;box-shadow:0 14px 34px rgba(22,37,38,.07)}
.pf .tk{display:block!important;font-weight:700;font-size:42px;color:#162526}
.pf .nm2{display:block!important;font-size:22px;color:#7b8f8a;margin-top:2px}
.pf .lg{width:180px;height:180px;border-radius:40px;overflow:hidden;margin:28px auto}
.pf .lg img{width:100%;height:100%;object-fit:cover}
.pf .pr{display:inline-block;background:#162526;color:#fff;font-weight:700;font-size:36px;border-radius:18px;padding:12px 22px}
.pf .mt{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:24px}
.pf .mt div{background:#f3f8f5;border-radius:16px;padding:12px 4px;font-weight:700;font-size:27px;color:#162526}
.pf .mt small{display:block;font-size:18px;font-weight:500;color:#7b8f8a;margin-top:2px}
.pf .mt .up{color:#0f7a43}
.q{position:absolute;left:84px;right:84px;top:1140px;text-align:center;font-size:36px;color:#3f5552}
.q b{color:#162526}
"""
cs = "".join(f'<div class="c"><div class="tk">{t}</div><div class="nm2">{n}</div><div class="lg"><img src="assets/logos_b3/{t}.png"></div>'
             f'<div class="pr num">R$ {p}</div><div class="mt"><div class="num up">{a}<small>No ano</small></div><div class="num">{d}<small>Div. yield</small></div></div></div>'
             for t, n, p, a, d in A)
open("r2.html", "w").write(pag('<div class="t">Qual é a sua <b>ação preferida</b> do momento?</div>'
                               '<div class="sb" style="top:400px">As mais comentadas dos últimos dias 👇</div>'
                               f'<div class="pf">{cs}</div><div class="q">Qual dessas você levaria <b>para a carteira</b>? 👇</div>', 62, CSS2))
