#!/usr/bin/env python3
"""Carrossel 03/12/2026: Ibovespa em novembro, maiores altas e baixas."""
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
.t:after{content:'';display:block;width:110px;height:7px;border-radius:4px;background:#FFB400;margin-top:24px}
"""


def pag(corpo, ts=60, extra=""):
    h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
         f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{BASE}{extra}</style></head>'
            f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526;--ts:{ts}px"><div class="luz"></div>{curva("branco")}{h}{corpo}{SCRIPT}</body></html>')


pc = lambda v: ("+" if v > 0 else "−") + f"{abs(v):.2f}".replace(".", ",") + "%"
br = lambda v: f"{v:,.0f}".replace(",", ".")

# 1. Ibovespa no mês (gráfico de linha)
S = [("30/10", 167921.80), ("03/11", 165569.36), ("04/11", 167525.80), ("05/11", 166595.70), ("06/11", 168498.45), ("09/11", 171906.50),
     ("10/11", 171454.42), ("11/11", 172268.70), ("12/11", 171324.31), ("13/11", 172457.77), ("16/11", 169168.45), ("17/11", 169815.73),
     ("18/11", 167537.95), ("19/11", 166376.44), ("23/11", 164843.98), ("24/11", 164088.77), ("25/11", 166880.12), ("26/11", 176707.23),
     ("27/11", 176573.34), ("30/11", 178348.24)]
W, H, PX, PY = 912, 430, 10, 40
lo, hi = 162000, 180000
xs = [PX + i * (W - 2 * PX) / (len(S) - 1) for i in range(len(S))]
ys = [PY + (hi - v) / (hi - lo) * (H - 2 * PY) for _, v in S]
pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
area = f"M{xs[0]:.1f},{H} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys)) + f" L{xs[-1]:.1f},{H} Z"
grid = "".join(f'<line x1="0" x2="{W}" y1="{PY + (hi - g) / (hi - lo) * (H - 2 * PY):.1f}" y2="{PY + (hi - g) / (hi - lo) * (H - 2 * PY):.1f}" stroke="#dfe6e3" stroke-width="2" stroke-dasharray="6 8"/>'
               for g in (165000, 170000, 175000))
i24, i26 = 15, 17
svg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="overflow:visible">'
       f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f7a43" stop-opacity=".22"/><stop offset="1" stop-color="#0f7a43" stop-opacity="0"/></linearGradient></defs>'
       f'{grid}<path d="{area}" fill="url(#g)"/><polyline points="{pts}" fill="none" stroke="#0f7a43" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
       f'<circle cx="{xs[i24]:.1f}" cy="{ys[i24]:.1f}" r="11" fill="#c0392b" stroke="#fff" stroke-width="4"/>'
       f'<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="12" fill="#0f7a43" stroke="#fff" stroke-width="4"/>'
       f'<circle cx="{xs[i26]:.1f}" cy="{ys[i26]:.1f}" r="11" fill="#FFB400" stroke="#fff" stroke-width="4"/>'
       f'<text x="{xs[0]:.1f}" y="{H + 34}" font-size="22" fill="#7b8f8a">30/out</text>'
       f'<text x="{xs[-1]:.1f}" y="{H + 34}" font-size="22" fill="#7b8f8a" text-anchor="end">30/nov</text></svg>')
CSS1 = """
.hd{position:absolute;left:84px;right:84px;top:440px;display:flex;align-items:flex-end;justify-content:space-between}
.hd .v{font-weight:700;font-size:128px;letter-spacing:-4px;color:#0f7a43;line-height:.9}
.hd .p{text-align:right;font-size:28px;color:#3f5552;line-height:1.35}
.hd .p b{display:block;font-size:42px;color:#162526;font-weight:700}
.gr{position:absolute;left:84px;top:640px}
.an{position:absolute;font-size:23px;line-height:1.25;color:#162526;background:#fff;border:1.5px solid #e3ece7;border-radius:14px;padding:10px 14px;box-shadow:0 6px 16px rgba(22,37,38,.06)}
.an b{display:block;font-weight:700}
.ft2{position:absolute;left:84px;right:84px;bottom:70px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ft2 div{background:#162526;color:#fff;border-radius:22px;padding:20px 26px;font-size:24px;line-height:1.3}
.ft2 b{display:block;color:#FFB400;font-size:40px;font-weight:700}
"""
ax = lambda i: 84 + xs[i]
ay = lambda i: 640 + ys[i]
html = pag('<div class="t">Como a bolsa <b>fechou novembro</b> 📊</div>'
           '<div class="hd"><div class="v num">+6,21%</div><div class="p">Ibovespa no mês<b class="num">178.348 pts</b></div></div>'
           f'<div class="gr">{svg}</div>'
           f'<div class="an" style="left:{ax(i24) - 330:.0f}px;top:{ay(i24) + 22:.0f}px"><b>24/11: 164.089 pts</b>menor nível do mês</div>'
           f'<div class="an" style="left:{ax(i26) - 380:.0f}px;top:{ay(i26) - 92:.0f}px"><b>26/11: +6,07% num dia</b>com Trabuco na Fazenda</div>'
           '<div class="ft2"><div><b class="num">2º melhor</b>mês de 2026, atrás só de janeiro</div><div><b class="num">+10,69%</b>é o acumulado do Ibovespa no ano</div></div>',
           60, CSS1)
open("n1.html", "w").write(html)

# 2 e 3. Barras
CSS2 = """
.bs{position:absolute;left:84px;right:84px;top:450px;display:flex;flex-direction:column;gap:30px}
.bs .r{display:flex;align-items:center;gap:24px}
.bs .lq{flex:none;width:118px;height:118px;border-radius:24px;overflow:hidden;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px;color:#fff}
.bs .lq img{width:100%;height:100%;object-fit:cover}
.bs .in{flex:1}
.bs .tk{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:12px}
.bs .tk b{font-size:38px;color:#162526}
.bs .tk span{font-size:26px;color:#7b8f8a;margin-left:12px;font-weight:400}
.bs .tk em{font-style:normal;font-weight:700;font-size:44px}
.bs .tr{height:26px;background:#edf3ef;border-radius:13px;overflow:hidden}
.bs .br{height:100%;border-radius:13px}
.ob{position:absolute;left:84px;right:84px;bottom:76px;font-size:28px;line-height:1.4;color:#3f5552}
.ob b{color:#162526}
"""


def barras(itens, alta):
    mx = max(abs(v) for _, _, v, _ in itens)
    cor = "linear-gradient(90deg,#3fae72,#0f7a43)" if alta else "linear-gradient(90deg,#e07a6e,#c0392b)"
    tc = "#0f7a43" if alta else "#c0392b"
    out = ""
    for t, n, v, lg in itens:
        lq = f'<div class="lq"><img src="assets/logos_b3/{t}.png"></div>' if lg is True else f'<div class="lq" style="background:{lg}">{n}</div>'
        out += (f'<div class="r">{lq}<div class="in"><div class="tk"><b>{t}<span>{n}</span></b><em class="num" style="color:{tc}">{pc(v)}</em></div>'
                f'<div class="tr"><div class="br" style="width:{abs(v) / mx * 100:.1f}%;background:{cor}"></div></div></div></div>')
    return out


A = [("MGLU3", "Magalu", 127.29, True), ("HAPV3", "Hapvida", 74.29, True), ("CSAN3", "Cosan", 69.53, True),
     ("BEEF3", "Minerva", 58.04, True), ("ASAI3", "Assaí", 44.29, True)]
open("n2.html", "w").write(pag('<div class="t">As 5 ações que <b>mais subiram</b> em novembro 🚀</div>'
                               f'<div class="bs">{barras(A, True)}</div>'
                               '<div class="ob">Magalu <b>mais que dobrou</b> de preço no mês: saiu de R$ 5,35 para R$ 12,16.</div>', 60, CSS2))
B = [("BRAV3", "Brava", -28.88, "#0d3b4f"), ("PETR3", "Petrobras ON", -21.71, True), ("PETR4", "Petrobras PN", -20.64, True),
     ("PRIO3", "PRIO", -11.81, True), ("TEND3", "Tenda", -9.00, True)]
open("n3.html", "w").write(pag('<div class="t">As 5 ações que <b>mais caíram</b> em novembro 📉</div>'
                               f'<div class="bs">{barras(B, False)}</div>'
                               '<div class="ob">Petróleo foi o setor que <b>mais apanhou</b>: 4 das 5 maiores quedas.</div>', 60, CSS2))

# 4. Versão em imagem única
W2, H2 = 400, 150
ys2 = [8 + (hi - v) / (hi - lo) * (H2 - 16) for _, v in S]
xs2 = [i * W2 / (len(S) - 1) for i in range(len(S))]
pts2 = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs2, ys2))
ar2 = f"M0,{H2} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs2, ys2)) + f" L{W2},{H2} Z"
sp = (f'<svg width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}" style="overflow:visible">'
      f'<defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fae72" stop-opacity=".35"/><stop offset="1" stop-color="#3fae72" stop-opacity="0"/></linearGradient></defs>'
      f'<path d="{ar2}" fill="url(#g2)"/><polyline points="{pts2}" fill="none" stroke="#5fd08f" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
      f'<circle cx="{xs2[-1]:.1f}" cy="{ys2[-1]:.1f}" r="9" fill="#5fd08f" stroke="#162526" stroke-width="3"/></svg>')
CSS4 = """
.ib{position:absolute;left:84px;right:84px;top:420px;height:230px;background:#162526;border-radius:32px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;box-sizing:border-box}
.ib .l{color:#fff}
.ib .l small{display:block;font-size:24px;letter-spacing:3px;font-weight:700;color:#FFB400}
.ib .l .v{font-size:96px;font-weight:700;letter-spacing:-3px;color:#5fd08f;line-height:1;margin:6px 0}
.ib .l span{font-size:24px;color:#c9d8d1}
.cl2{position:absolute;left:84px;right:84px;top:690px;display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
.cl2 h3{margin:0 0 6px;font-size:32px;font-weight:700;padding-bottom:14px;border-bottom:4px solid}
.cl2 .r{display:flex;align-items:center;gap:16px;height:104px;border-bottom:3px solid #dfe6e3}
.cl2 .lq{flex:none;width:72px;height:72px;border-radius:16px;overflow:hidden;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:17px;color:#fff}
.cl2 .lq img{width:100%;height:100%;object-fit:cover}
.cl2 .tk{display:block!important;flex:1;font-weight:700;font-size:30px;color:#162526;line-height:1.1}
.cl2 .tk small{display:block!important;margin-top:2px;font-size:21px;font-weight:400;color:#7b8f8a}
.cl2 .p{font-weight:700;font-size:31px}
"""


def col(tit, itens, cor):
    out = f'<div><h3 style="color:{cor};border-color:{cor}">{tit}</h3>'
    for t, n, v, lg in itens:
        lq = f'<div class="lq"><img src="assets/logos_b3/{t}.png"></div>' if lg is True else f'<div class="lq" style="background:{lg}">{n}</div>'
        out += f'<div class="r">{lq}<div class="tk">{t}<small>{n}</small></div><div class="p num" style="color:{cor}">{pc(v)}</div></div>'
    return out + "</div>"


open("n4.html", "w").write(pag('<div class="t">Como a bolsa <b>fechou novembro</b> 📊</div>'
                               '<div class="ib"><div class="l"><small>IBOVESPA NO MÊS</small><div class="v num">+6,21%</div>'
                               '<span>178.348 pts · 2º melhor mês do ano</span></div>' + sp + '</div>'
                               '<div class="cl2">' + col("🚀 Mais subiram", A, "#0f7a43") + col("📉 Mais caíram", B, "#c0392b") + '</div>',
                               60, CSS4))

# 5. Variações da imagem única
def sparkl(cor, w=400, h=150, fill=True):
    y = [8 + (hi - v) / (hi - lo) * (h - 16) for _, v in S]
    x = [i * w / (len(S) - 1) for i in range(len(S))]
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in zip(x, y))
    ar = f"M0,{h} L" + " L".join(f"{a:.1f},{b:.1f}" for a, b in zip(x, y)) + f" L{w},{h} Z"
    gid = "s" + cor.strip("#")
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{cor}" stop-opacity=".3"/><stop offset="1" stop-color="{cor}" stop-opacity="0"/></linearGradient></defs>'
            + (f'<path d="{ar}" fill="url(#{gid})"/>' if fill else "") +
            f'<polyline points="{p}" fill="none" stroke="{cor}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<circle cx="{x[-1]:.1f}" cy="{y[-1]:.1f}" r="9" fill="{cor}" stroke="#fff" stroke-width="3"/></svg>')


def lq(t, n, lg, sz):
    return (f'<div class="lq" style="width:{sz}px;height:{sz}px"><img src="assets/logos_b3/{t}.png"></div>' if lg is True
            else f'<div class="lq" style="width:{sz}px;height:{sz}px;background:{lg}">{n}</div>')


BASEV = """
.lq{flex:none;border-radius:16px;overflow:hidden;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:17px;color:#fff}
.lq img{width:100%;height:100%;object-fit:cover}
.nmx{display:block!important;flex:1;font-weight:700;font-size:30px;color:#162526;line-height:1.1}
.nmx small{display:block!important;font-size:21px;font-weight:400;color:#7b8f8a;margin-top:2px}
"""

# Variação A: cartões coloridos claros com barra de tamanho
CA = BASEV + """
.t:after{display:none}
.ib{position:absolute;left:84px;right:84px;top:420px;height:220px;background:#fff;border:2px solid #d7e9de;border-radius:32px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;box-sizing:border-box;box-shadow:0 14px 34px rgba(22,37,38,.07)}
.ib small{display:block;font-size:24px;letter-spacing:3px;font-weight:700;color:#7b8f8a}
.ib .v{font-size:96px;font-weight:700;letter-spacing:-3px;color:#0f7a43;line-height:1;margin:6px 0}
.ib span{font-size:24px;color:#3f5552}
.cc{position:absolute;left:84px;right:84px;top:670px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.cc .bx{border-radius:28px;padding:22px 22px 10px}
.cc h3{margin:0 0 10px;font-size:30px;font-weight:700}
.cc .r{display:flex;align-items:center;gap:14px;padding:15px 0 13px}
.cc .p{font-weight:700;font-size:28px}
.cc .bar{height:8px;border-radius:4px;margin:-2px 0 4px 82px}
"""
def colA(tit, itens, cor, bg, bar):
    mx = max(abs(v) for _, _, v, _ in itens)
    o = f'<div class="bx" style="background:{bg}"><h3 style="color:{cor}">{tit}</h3>'
    for t, n, v, lg in itens:
        o += (f'<div class="r">{lq(t, n, lg, 68)}<div class="nmx">{t}<small>{n}</small></div><div class="p num" style="color:{cor}">{pc(v)}</div></div>'
              f'<div class="bar" style="width:{abs(v) / mx * 70:.0f}%;background:{bar}"></div>')
    return o + "</div>"
open("v1.html", "w").write(pag('<div class="t">Como a bolsa <b>fechou novembro</b> 📊</div>'
    '<div class="ib"><div><small>IBOVESPA NO MÊS</small><div class="v num">+6,21%</div><span>178.348 pts · 2º melhor mês do ano</span></div>' + sparkl("#0f7a43") + '</div>'
    '<div class="cc">' + colA("🚀 Mais subiram", A, "#0f7a43", "#e6f4ec", "#3fae72") + colA("📉 Mais caíram", B, "#c0392b", "#fbe9e6", "#e07a6e") + '</div>', 60, CA))

# Variação B: faixa verde forte no topo e linhas com pílula de %
CB = BASEV + """
.ib{position:absolute;left:0;right:0;top:420px;height:240px;background:linear-gradient(120deg,#0f7a43,#162526);display:flex;align-items:center;justify-content:space-between;padding:0 84px;box-sizing:border-box}
.ib small{display:block;font-size:24px;letter-spacing:3px;font-weight:700;color:#FFB400}
.ib .v{font-size:104px;font-weight:700;letter-spacing:-3px;color:#fff;line-height:1;margin:6px 0}
.ib span{font-size:24px;color:#d5e8dd}
.cc{position:absolute;left:84px;right:84px;top:705px;display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
.cc h3{margin:0 0 8px;font-size:30px;font-weight:700;color:#162526;text-transform:uppercase;letter-spacing:2px}
.cc .r{display:flex;align-items:center;gap:14px;height:106px}
.cc .p{font-weight:700;font-size:26px;color:#fff;border-radius:40px;padding:8px 14px}
"""
def colB(tit, itens, cor):
    o = f'<div><h3>{tit}</h3>'
    for t, n, v, lg in itens:
        o += f'<div class="r">{lq(t, n, lg, 72)}<div class="nmx">{t}<small>{n}</small></div><div class="p num" style="background:{cor}">{pc(v)}</div></div>'
    return o + "</div>"
open("v2.html", "w").write(pag('<div class="t">Como a bolsa <b>fechou novembro</b> 📊</div>'
    '<div class="ib"><div><small>IBOVESPA NO MÊS</small><div class="v num">+6,21%</div><span>178.348 pts · 2º melhor mês do ano</span></div>' + sparkl("#FFB400", fill=False) + '</div>'
    '<div class="cc">' + colB("Mais subiram ▲", A, "#0f7a43") + colB("Mais caíram ▼", B, "#c0392b") + '</div>', 60, CB))

# Variação C: placar centralizado, sem caixas, colunas com ranking numerado
CC = BASEV + """
.ib{position:absolute;left:84px;right:84px;top:410px;text-align:center}
.ib small{display:block;font-size:26px;letter-spacing:4px;font-weight:700;color:#7b8f8a}
.ib .v{font-size:150px;font-weight:700;letter-spacing:-5px;color:#0f7a43;line-height:1}
.ib span{font-size:28px;color:#3f5552}
.cc{position:absolute;left:84px;right:84px;top:720px;display:grid;grid-template-columns:1fr 1fr;column-gap:24px}
.cc .bx{background:#fff;border-radius:28px;padding:18px 22px;box-shadow:0 14px 34px rgba(22,37,38,.08);border-top:10px solid}
.cc h3{margin:6px 0 8px;font-size:28px;font-weight:700}
.cc .r{display:flex;align-items:center;gap:12px;height:100px;border-top:2px solid #edf2ef}
.cc .n{width:30px;font-weight:700;font-size:26px;color:#9aaba6}
.cc .p{font-weight:700;font-size:27px}
"""
def colC(tit, itens, cor):
    o = f'<div class="bx" style="border-top-color:{cor}"><h3 style="color:{cor}">{tit}</h3>'
    for i, (t, n, v, lg) in enumerate(itens, 1):
        o += f'<div class="r"><div class="n">{i}</div>{lq(t, n, lg, 62)}<div class="nmx" style="font-size:28px">{t}<small>{n}</small></div><div class="p num" style="color:{cor}">{pc(v)}</div></div>'
    return o + "</div>"
open("v3.html", "w").write(pag('<div class="t">Como a bolsa <b>fechou novembro</b> 📊</div>'
    '<div class="ib"><small>IBOVESPA EM NOVEMBRO</small><div class="v num">+6,21%</div><span>178.348 pontos · 2º melhor mês de 2026</span></div>'
    '<div class="cc">' + colC("🚀 Mais subiram", A, "#0f7a43") + colC("📉 Mais caíram", B, "#c0392b") + '</div>', 60, CC))
