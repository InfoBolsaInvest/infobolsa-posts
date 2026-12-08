#!/usr/bin/env python3
"""Refaz 'Eu não tenho dinheiro para investir' com cotações de 08/12/2026 (12 FIIs abaixo de R$ 10)."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
from gen_ref_tw import pag

I = [("MXRF11", "8,70"), ("CPTS11", "6,82"), ("BTCI11", "7,84"), ("GARE11", "7,95"), ("KNSC11", "8,32"), ("VGIR11", "8,48"),
     ("CPSH11", "9,28"), ("GGRC11", "8,03"), ("BTHF11", "7,74"), ("ALZR11", "9,75"), ("MCRE11", "6,52"), ("RBVA11", "7,52")]
tot = sum(float(p.replace(",", ".")) for _, p in I)
tt = f"{tot:.2f}".replace(".", ",")
it = "".join(f"<div><b>{t}:</b> R$ {p}</div>" for t, p in I)
html = pag(f'<div class="t">"Eu não tenho dinheiro para<br>investir"</div>'
           f'<div class="l2" style="top:480px;row-gap:30px;font-size:46px">{it}</div>'
           f'<div class="tot" style="top:1090px">Total: <span class="num">R$ {tt}</span></div>'
           f'<div class="fn" style="top:1250px">Fonte: StatusInvest, cotações de 08/12/2026.<br>Este conteúdo não é uma recomendação de compra ou venda.</div>', 64)
open("sd.html", "w").write(html)
print(tt)
