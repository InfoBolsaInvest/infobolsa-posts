#!/usr/bin/env python3
"""FIIs por menos de R$ 10 (Status Invest, 08/12/2026)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_inst import pagina

OUT = "../pronto/2026-12-menos10"
os.makedirs(OUT, exist_ok=True)


def logo(t, w, r):
    if os.path.exists(f"assets/logos_b3/{t}.png"):
        return f'<img src="assets/logos_b3/{t}.png" style="width:{w}px;height:{w}px;border-radius:{r}px;object-fit:cover;flex:none">'
    return (f'<span style="width:{w}px;height:{w}px;border-radius:{r}px;background:#162526;color:#fff;font-weight:800;font-size:{int(w*.4)}px;'
            f'display:flex;align-items:center;justify-content:center;flex:none">{t[:2]}</span>')


F = [("CPTS11", "6,83", "15,67", "401.045", "Papel"), ("GARE11", "7,95", "12,47", "572.392", "Logística"), ("SNEL11", "6,85", "17,34", "163.299", "Energia limpa"),
     ("BTCI11", "7,84", "14,46", "216.506", "Papel"), ("KNSC11", "8,32", "13,31", "270.234", "Papel"), ("BTHF11", "7,76", "15,29", "309.327", "Híbrido"),
     ("VGIR11", "8,49", "17,55", "297.984", "Papel"), ("RBVA11", "7,52", "14,25", "97.146", "Varejo"), ("MXRF11", "8,70", "13,54", "1.617.116", "Papel"),
     ("GGRC11", "8,02", "14,81", "440.043", "Logística"), ("CPSH11", "9,28", "14,47", "40.377", "Shopping"), ("ALZR11", "9,76", "10,29", "217.309", "Híbrido")]


def cot(s):
    n = int(s.replace(".", ""))
    return f"{n/1_000_000:.2f} mi".replace(".", ",") if n >= 1_000_000 else f"{n//1000} mil"


css = '''<style>.tit h1 span{color:inherit!important;font-weight:700}
.g3{position:absolute;left:96px;right:96px;top:430px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.fc{background:#fff;border:1.5px solid #d6e5dc;border-radius:22px;padding:14px 14px 12px;height:236px;box-shadow:0 1px 6px rgba(22,37,38,.06)}
.fc .h{display:flex;align-items:center;gap:9px}.fc .h b{font-size:27px;font-weight:800;letter-spacing:.2px;color:#162526}
.fc .p{margin:10px 0 8px;height:54px;border-radius:14px;background:#e6f3ec;color:#0f7a43;font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center}
.fc .l{font-size:18px;color:#3f5552;line-height:1.45;white-space:nowrap}.fc .l span{color:#7b8f8a}</style>'''
cards = "".join(f'<div class="fc"><div class="h">{logo(t, 40, 10)}<b>{t}</b></div><div class="p">R$ {p}</div>'
                f'<div class="l"><span>Setor:</span> {s}</div><div class="l"><span>DY 12M:</span> {d}%</div><div class="l"><span>Cotistas:</span> {cot(c)}</div></div>'
                for t, p, d, c, s in F)
open("m10.html", "w").write(pagina("verde", "Alguns fundos imobiliários por <span>menos de R$ 10</span>", "Cotações de 08/12/2026 👇",
                                   css + f'<div class="g3">{cards}</div>',
                                   ["Dividend yield dos últimos 12 meses e número de cotistas. Fonte: Status Invest, 08/12/2026.",
                                    "Rendimentos passados não garantem rendimentos futuros. Não é recomendação de compra ou venda."], tsize=56))
