#!/usr/bin/env python3
"""Carrossel 02/12/2026: a vida de Warren Buffett (1930-2026). Foto de capa opcional em assets/buffett.jpg."""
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
.tag{position:absolute;left:84px;top:245px;font-size:24px;font-weight:700;letter-spacing:3px;color:#0f7a43}
.pg{position:absolute;right:84px;bottom:56px;font-size:24px;color:#9aaba6}
/* linha do tempo */
.lt{position:absolute;left:84px;right:84px;top:var(--top,450px);border-top:3px solid #cdd9d3}
.lt .r{display:grid;grid-template-columns:190px 1fr;align-items:center;column-gap:28px;min-height:var(--rh,150px);border-bottom:3px solid #cdd9d3;padding:14px 0;box-sizing:border-box}
.lt .a{font-weight:700;font-size:50px;color:#0f7a43;letter-spacing:-1px;line-height:1}
.lt .a small{display:block;font-size:22px;color:#7b8f8a;letter-spacing:0;font-weight:500;margin-top:6px}
.lt .x{font-size:31px;line-height:1.32;color:#3f5552}
.lt .x b{color:#162526}
"""


def pag(corpo, ts=60, extra="", n=None):
    h = (f'<div class="cab"><div class="ft"><img src="assets/foto.png" alt=""></div>'
         f'<div><div class="nm">Douglas Medeiros {SELO}</div><div class="ar">@infobolsainvestimentos</div></div></div>')
    pg = ""
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("FS/", FS)}{BASE}{extra}</style></head>'
            f'<body style="--fg:#162526;--sub:#3f5552;--foto:#162526;--ts:{ts}px"><div class="luz"></div>{curva("branco")}{h}{corpo}{pg}{SCRIPT}</body></html>')


def linha(itens, top=450, rh=150):
    rs = "".join(f'<div class="r"><div class="a num">{a}</div><div class="x">{x}</div></div>' for a, x in itens)
    return f'<div class="lt" style="--top:{top}px;--rh:{rh}px">{rs}</div>'


slides = []

# 1. Capa
FOTO = os.path.exists("assets/buffett.jpg")
CSS1 = """
.cp{position:absolute;left:84px;right:84px;top:240px}
.cp .k{font-size:26px;font-weight:700;letter-spacing:4px;color:#0f7a43}
.cp h1{margin:14px 0 0;font-size:80px;line-height:1.02;letter-spacing:-3px;color:#162526;font-weight:700}
.cp h1 span{font-weight:400}
.cp .s{margin-top:26px;font-size:34px;color:#3f5552;line-height:1.3}
.fx{position:absolute;left:84px;right:84px;bottom:70px;height:600px;border-radius:36px;overflow:hidden;background:#162526}
.fx img{width:100%;height:100%;object-fit:cover;object-position:center 22%}
.fx .an{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;color:#fff}
.fx .an .y{font-size:150px;font-weight:700;letter-spacing:-4px;line-height:1}
.fx .an .y i{font-style:normal;color:#FFB400;margin:0 22px;font-weight:400}
.fx .an .o{font-size:32px;letter-spacing:6px;color:#9fc9b0;margin-top:20px}
.fx .bd{position:absolute;left:30px;bottom:30px;background:rgba(22,37,38,.85);color:#fff;border-radius:18px;padding:14px 24px;font-size:30px;font-weight:700}
.fx .bd span{color:#FFB400}
"""
if FOTO:
    fx = '<div class="fx"><img src="assets/buffett.jpg"><div class="bd">1930 <span>·</span> 2026</div></div>'
else:
    fx = '<div class="fx"><div class="an"><div class="y num">1930<i>·</i>2026</div><div class="o">O ORÁCULO DE OMAHA</div></div></div>'
slides.append(pag('<div class="cp"><div class="k">MORRE AOS 96 ANOS</div>'
                  '<h1>Warren Buffett<br><span>o maior investidor da história</span></h1>'
                  '<div class="s">A vida dele, do começo ao fim 👉</div></div>' + fx, 60, CSS1))

# 2. Infância
slides.append(pag('<div class="tag">O COMEÇO</div><div class="t" style="top:290px">Um menino que <b>já pensava em dinheiro</b></div>'
                  + linha([("1930", "Nasce em <b>30 de agosto</b>, em Omaha, nos Estados Unidos. O pai era corretor de ações."),
                           ("6 anos", "Compra Coca-Cola em caixa e <b>revende de porta em porta</b>, com chiclete e revista."),
                           ("11 anos", "Compra suas <b>primeiras ações</b>: 3 papéis da Cities Service a US$ 38 cada."),
                           ("13 anos", "Faz a <b>primeira declaração de imposto de renda</b>, com o que ganhava entregando jornal."),
                           ("1949", "Lê <b>O Investidor Inteligente</b>, de Benjamin Graham. O livro muda a vida dele.")], 530, 148), 60, n=2))

# 3. Formação
slides.append(pag('<div class="tag">APRENDENDO COM O MESTRE</div><div class="t" style="top:290px">Rejeitado por Harvard, <b>aluno de Graham</b></div>'
                  + linha([("1950", "É <b>recusado por Harvard</b> e vai para Columbia, onde Graham dava aula."),
                           ("1951", "Termina o <b>mestrado em economia</b> em Columbia."),
                           ("1954", "Vai <b>trabalhar com Graham</b>, na Graham-Newman."),
                           ("1956", "Volta para Omaha e cria a <b>Buffett Partnership</b>, cuidando do dinheiro de amigos e família."),
                           ("1958", "Compra a casa onde morou até o fim da vida, por <b>US$ 31.500</b>.")], 530, 148), 60, n=3))

# 4. Berkshire
slides.append(pag('<div class="tag">O IMPÉRIO</div><div class="t" style="top:290px">De uma tecelagem falida <b>a US$ 1 trilhão</b></div>'
                  + linha([("1965", "Assume a <b>Berkshire Hathaway</b>, uma fábrica de tecidos em crise. Ele mesmo dizia que foi um erro."),
                           ("1972", "Compra a <b>See's Candies</b> e aprende a pagar mais caro por empresa boa."),
                           ("1988", "Começa a comprar <b>Coca-Cola</b>. Nunca mais vendeu."),
                           ("1996", "Fica com <b>100% da GEICO</b>, seguradora que vira o motor da Berkshire."),
                           ("2008", "Na crise, enquanto todos vendiam, <b>coloca dinheiro no Goldman Sachs</b>.")], 530, 148), 60, n=4))

# 5. Números
CSS5 = """
.nu{position:absolute;left:84px;right:84px;top:450px;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.nu .c{background:#fff;border:1.5px solid #e3ece7;border-radius:28px;padding:44px 34px;box-shadow:0 10px 26px rgba(22,37,38,.05)}
.nu .c.d{background:#162526;border:none}
.nu .v{font-weight:700;font-size:70px;letter-spacing:-2px;color:#0f7a43;line-height:1}
.nu .c.d .v{color:#FFB400}
.nu .l{font-size:29px;line-height:1.3;color:#3f5552;margin-top:12px}
.nu .c.d .l{color:#dbe6e1}
.nu .w{grid-column:1/3}
"""
C = [("w d", "5,4 milhões %", "foi quanto subiu a ação da Berkshire de 1965 a 2025. O índice S&amp;P 500 subiu 37 mil % no mesmo período."),
     ("", "US$ 1,1 tri", "é o valor da Berkshire hoje"),
     ("", "US$ 158 bi", "era a fortuna dele, segundo a Forbes"),
     ("", "99%", "da fortuna prometida para doação"),
     ("", "96 anos", "e morando na mesma casa desde 1958")]
cards = "".join(f'<div class="c {k}{" w" if "w" in k else ""}"><div class="v num">{v}</div><div class="l">{l}</div></div>' for k, v, l in C)
slides.append(pag('<div class="t">A vida dele <b>em números</b></div>' f'<div class="nu">{cards}</div>', 64, CSS5, n=5))

# 6. Fim
slides.append(pag('<div class="tag">A SAÍDA DE CENA</div><div class="t" style="top:290px">Doou quase tudo e <b>passou o bastão</b></div>'
                  + linha([("2010", "Cria o <b>Giving Pledge</b> com Bill e Melinda Gates e promete doar mais de 99% da fortuna."),
                           ("2016", "Começa a comprar <b>Apple</b>, que vira a maior posição da Berkshire."),
                           ("2023", "Morre <b>Charlie Munger</b>, o sócio de toda a vida, aos 99 anos."),
                           ("2026", "<b>Greg Abel</b> assume como CEO. Em setembro, Buffett deixa a presidência do conselho."),
                           ("1º/12", "Morre aos <b>96 anos</b>. A notícia é confirmada pela Berkshire.")], 530, 148), 60, n=6))

# 7. Lições
CSS7 = """
.li{position:absolute;left:84px;right:84px;top:450px;display:flex;flex-direction:column;gap:22px}
.li .q{background:#fff;border:1.5px solid #e3ece7;border-left:10px solid #FFB400;border-radius:24px;padding:28px 34px;box-shadow:0 10px 26px rgba(22,37,38,.05)}
.li .q p{margin:0;font-size:36px;font-weight:700;color:#162526;line-height:1.25}
.li .q span{display:block;margin-top:10px;font-size:27px;color:#3f5552;line-height:1.3}
"""
Q = [("“Regra nº 1: nunca perca dinheiro. Regra nº 2: nunca esqueça a regra nº 1.”", "Antes de pensar no ganho, pense no risco."),
     ("“Seja ganancioso quando os outros têm medo.”", "As melhores compras dele foram feitas nas crises."),
     ("“Nosso prazo favorito é para sempre.”", "Comprar empresas boas e deixar o tempo trabalhar."),
     ("“Preço é o que você paga. Valor é o que você leva.”", "Ação barata nem sempre é boa compra.")]
qs = "".join(f'<div class="q"><p>{a}</p><span>{b}</span></div>' for a, b in Q)
slides.append(pag('<div class="t">O que <b>ele deixou</b> para nós</div>' f'<div class="li">{qs}</div>', 64, CSS7, n=7))

for i, h in enumerate(slides, 1):
    open(f"b{i}.html", "w").write(h)
