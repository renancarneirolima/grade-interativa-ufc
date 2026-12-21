"""Motivos — lote D: humanidades e letras."""
import math
from kit import f

M = {}
def motif(name, title, frame="circle"):
    def deco(fn):
        M[name] = (fn, title, frame)
        return fn
    return deco

SERIF = "Georgia, 'Times New Roman', serif"

# Cores das bandeiras para as linhas-guia, clareadas para aparecer no fundo escuro.
LINE = {"verde": "#4cc27e", "amarelo": "#f5d34a", "azul": "#7a9cf0", "branco": "#f4efe6", "vermelho": "#e65a52", "preto": "#0f0f0f"}
PAUTAS = {
    "brasil": ("verde", "amarelo", "azul", "branco"),
    "espanha": ("vermelho", "amarelo", "vermelho"),
    "reino-unido": ("vermelho", "branco", "azul"),
    "alemanha": ("preto", "vermelho", "amarelo"),
    "franca": ("azul", "branco", "vermelho"),
    "italia": ("verde", "branco", "vermelho"),
}

def flag_fill(p, kind):
    """Gradiente com as faixas da bandeira para preencher letras e formas.

    França e Itália em faixas verticais; Alemanha, Espanha e Reino Unido em horizontais;
    Brasil em círculos concêntricos (azul no centro, amarelo, verde por fora)."""
    gid = p.id("bandeira")
    cores = [LINE[c] for c in PAUTAS[kind]]
    if kind == "brasil":
        stops = (f'<stop offset=".3" stop-color="{LINE["azul"]}"/><stop offset=".34" stop-color="{LINE["amarelo"]}"/>'
                 f'<stop offset=".6" stop-color="{LINE["amarelo"]}"/><stop offset=".66" stop-color="{LINE["verde"]}"/>')
        p.defs.append(f'<radialGradient id="{gid}" r=".62">{stops}</radialGradient>')
        return gid
    n = len(cores)
    stops = "".join(f'<stop offset="{i / n:.3f}" stop-color="{c}"/><stop offset="{(i + 1) / n:.3f}" stop-color="{c}"/>' for i, c in enumerate(cores))
    vertical = kind in ("franca", "italia")
    p.defs.append(f'<linearGradient id="{gid}" x2="{1 if vertical else 0}" y2="{0 if vertical else 1}">{stops}</linearGradient>')
    return gid

def glyph(p, x, y, text, size, o=1, w=2.2, anchor="middle", fo=.12, family=SERIF, weight=400, italic=False, kind=None):
    style = ' font-style="italic"' if italic else ""
    fill = f'url(#{flag_fill(p, kind)})' if kind else p.a
    fo = .42 if kind else fo
    p.raw(f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-size="{size}" font-weight="{weight}"{style} text-anchor="{anchor}" '
          f'fill="{fill}" fill-opacity="{fo}" stroke="{p.a}" stroke-width="{f(w * 1.8)}" stroke-opacity="{o}" stroke-linejoin="round">{text}</text>')

def pauta_line(p, d, cor, w=1.1, o=.7, dash=None):
    """Linha na cor da bandeira com uma faixa translúcida por baixo, como marca-texto."""
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    p.raw(f'<path d="{d}" stroke="{LINE[cor]}" stroke-width="{f(w * 1.8 * 4.2)}" stroke-opacity=".16" stroke-linecap="round"/>')
    p.raw(f'<path d="{d}" stroke="{LINE[cor]}" stroke-width="{f(w * 1.8 * 1.5)}" stroke-opacity="{min(1, o + .2):.2f}" stroke-linecap="round"{extra}/>')

def type_guides(p, x1, x2, base, xh, cap, o=.5):
    """Linhas-guia tipográficas: topo das maiúsculas, altura-x, linha de base e descendentes."""
    for y, dash in ((base - cap, "4 4"), (base - xh, "4 4"), (base, None), (base + cap * .26, "2 5")):
        p.line(f"M{x1} {y}H{x2}", 1, o, dash=dash)

def bubble(p, x, y, w, h, tail=1, fo=.1):
    t = f"l{18 * tail} 26l6-26" if tail else ""
    d = f"M{x + 14} {y}h{w - 28}a14 14 0 0 1 14 14v{h - 28}a14 14 0 0 1-14 14H{x + 40 if tail > 0 else x + w - 40}{t}H{x + 14}a14 14 0 0 1-14-14V{y + 14}a14 14 0 0 1 14-14Z"
    p.shape(d, 2.2, fo)

def book(p, x, y, w, h, fo=.12):
    p.shape(f"M{x} {y}h{w}v{h}h-{w}Z", 1.8, fo)
    p.line(f"M{x + 4} {y + 10}h{w - 8}M{x + 4} {y + h - 10}h{w - 8}", 1, .7)


@motif("biblioteconomia", "Estante, livro aberto e gaveta de fichas", "rect")
def biblio(p):
    # estante
    p.shape("M-220 -160h200v300h-200Z", 2, .05)
    for y in (-60, 40):
        p.line(f"M-220 {y}h200", 2)
    widths = [18, 14, 22, 16, 20, 12, 24, 18, 14]
    for shelf, base in enumerate((-60, 40, 140)):
        x = -212
        for i, wd in enumerate(widths):
            h = 70 + ((i * 7 + shelf * 5) % 4) * 6
            if x + wd > -26: break
            if (i + shelf) % 5 == 4:
                p.shape(f"M{x} {base}l{wd} -4l-14 -{h - 6}l-{wd} 4Z", 1.4, .2)
                x += wd + 8
                continue
            book(p, x, base - h, wd, h, .14 + .06 * ((i + shelf) % 3))
            x += wd + 2
    # livro aberto
    p.shape("M10 40C50 24 100 26 120 40C140 26 190 24 230 40V150C190 136 140 138 120 150C100 138 50 136 10 150Z", 2.2, .14)
    p.line("M120 40V150", 1.8)
    p.text_lines(28, 62, [70, 60, 74, 50, 66], 15, 1.6, .55)
    p.text_lines(136, 62, [70, 54, 72, 64, 40], 15, 1.6, .55)
    p.shape("M196 26v40l-8-8-8 8v-40Z", 1.4, .5)
    # gaveta de fichas
    p.shape("M20 -150h190v120h-190Z", 2, .1)
    for i in range(2):
        for j in range(2):
            x, y = 34 + i * 90, -138 + j * 54
            p.shape(f"M{x} {y}h76v42h-76Z", 1.6, .12)
            p.shape(f"M{x + 26} {y + 18}h24v8h-24Z", 1.2, .5)
    p.raw('<g transform="translate(150 -40) rotate(-8)">')
    p.shape("M-40 -32h84v56h-84Z", 1.8, .2)
    p.text_lines(-32, -18, [60, 44, 52, 30], 11, 1.4, .6)
    p.raw('</g>')
    p.node(-120, -60, 3)


@motif("sociais-bacharelado", "Rede de pessoas e conexões")
def sociais_b(p):
    people = [(-150, -90, 1), (-40, -140, .8), (80, -110, 1.1), (190, -50, .8), (-180, 40, .9), (-60, 20, 1.3), (70, 40, 1), (160, 110, .8), (-110, 130, .8), (10, 140, .7)]
    edges = [(0, 1), (1, 2), (2, 3), (0, 5), (1, 5), (2, 6), (3, 6), (4, 5), (5, 6), (6, 7), (4, 8), (5, 8), (5, 9), (6, 9), (0, 4), (2, 5)]
    p.line("".join(f"M{people[a][0]} {people[a][1]}L{people[b][0]} {people[b][1]}" for a, b in edges), 1.3, .55)
    for i, (x, y, s) in enumerate(people):
        p.circle(x, y - 12 * s, 11 * s, 2, fo=.25)
        p.shape(f"M{f(x - 20 * s)} {f(y + 18 * s)}c0-14 9-22 {f(20 * s)} -22s{f(20 * s)} 8 {f(20 * s)} 22Z", 2, .2)
        p.circle(x, y, 34 * s, 1, .3, dash="2 4")
    p.circle(-60, 20, 64, 1.4, .5, dash="6 5")
    p.label(120, -170, 2, 70)
    p.node(-60, 20, 3)


@motif("sociais-licenciatura", "Quadro com diagrama e carteiras", "rect")
def sociais_l(p):
    p.shape("M-210 -150h400v220h-400Z", 2.4, .1)
    p.shape("M-222 -162h424v244h-424Z", 1.4, .04, .7)
    p.line("M-180 82h40M150 70v-8", 2)
    # diagrama no quadro
    pts = {"a": (-130, -90), "b": (-40, -40), "c": (-130, 10), "d": (50, -100), "e": (120, -20), "f": (40, 30)}
    p.line("M-130 -90L-40 -40L-130 10M-40 -40L50 -100L120 -20L40 30L-40 -40M50 -100L40 30", 1.6, .8, dash="6 5")
    for x, y in pts.values():
        p.circle(x, y, 10, 2, fo=.3)
    p.text_lines(-180, -128, [90, 60], 10, 2, .6)
    p.text_lines(80, 40, [70, 50], 10, 2, .6)
    # carteiras em perspectiva
    for i in range(3):
        x = -170 + i * 130
        p.shape(f"M{x} 112h90l-10 16h-90Z", 1.8, .2)
        p.line(f"M{x - 6} 128v32M{x + 74} 128v32", 1.8)
        p.raw(f'<g transform="translate({x + 34} 92)">')
        p.circle(0, -10, 9, 1.8, fo=.25)
        p.line("M-14 14c0-10 6-14 14-14s14 4 14 14", 1.8)
        p.raw('</g>')
    p.node(-40, -40, 3)


@motif("historia", "Pergaminho, ampulheta e capitel", "rect")
def historia(p):
    # pergaminho
    p.shape("M-200 -110h220v200h-220Z", 2.2, .12)
    p.shape("M-214 -126c0-12 14-12 14 0v20h-14ZM20 74v20c0 12 14 12 14 0v-20Z", 1.8, .3)
    p.line("M-214 -126h234M20 94h-220", 2)
    p.text_lines(-180, -80, [170, 150, 176, 120, 160, 140, 100, 150, 120], 16, 1.6, .5)
    p.hatch("M-200 -110h220v200h-220Z", 100, 12, .6, .12)
    # selo
    p.circle(-20, 60, 18, 2, fo=.3)
    p.line("M-30 76l-8 26 12-6 6 10 6-26M-10 76l8 26", 1.6)
    # ampulheta
    p.shape("M80 -160h90v12h-90ZM80 40h90v12h-90Z", 1.8, .3)
    p.shape("M90 -148h70c0 40-26 56-26 74s26 34 26 74h-70c0-40 26-56 26-74s-26-34-26-74Z", 2.2, .12)
    p.fill("M100 -128h50c-4 24-16 34-25 46-9-12-21-22-25-46Z", .35)
    p.fill("M96 40h58c-4-24-14-34-29-40-15 6-25 16-29 40Z", .45)
    p.line("M125 -82V20", 1.2, .8, dash="2 4")
    # capitel jônico
    p.raw('<g transform="translate(125 110)">')
    p.shape("M-60 0h120v14h-120Z", 1.8, .2)
    p.line("M-60 6c-16 0-20 20-6 22s10-12 2-10M60 6c16 0 20 20 6 22s-10-12-2-10", 1.8)
    p.shape("M-44 14h88l-6 12h-76Z", 1.6, .2)
    p.line("".join(f"M{x} 26v30" for x in range(-34, 40, 12)), 1.2, .7)
    p.raw('</g>')
    p.node(125, -74, 3)


@motif("letras-portugues", "Especimes tipográficos com linhas de construção", "rect")
def letras_pt(p):
    type_guides(p, -230, 230, 90, 92, 150)
    glyph(p, -100, 90, "Aá", 200, 1, 1.6, kind="brasil")
    glyph(p, 140, 90, "ç", 200, 1, 1.6, italic=True, kind="brasil")
    p.circle(-150, -10, 40, 1, .5, dash="3 4")
    p.line("M-206 90L-150 -60L-96 90", 1, .4, dash="4 4")
    p.dim_v(214, -60, 90)
    p.line("M30 150h60", 1.4, .6)
    p.label(-228, 130, 2, 70)
    p.node(-150, -60, 3)
    p.sparkle(-200, -120, 8)


@motif("letras-espanhol", "Til, interrogação invertida e balão de fala")
def letras_es(p):
    bubble(p, -230, -120, 360, 216, 1, .08)
    type_guides(p, -204, 120, 50, 66, 114, .35)
    glyph(p, -150, 50, "¡", 160, 1, 1.6, kind="espanha")
    glyph(p, -40, 50, "ñ", 180, 1, 1.6, kind="espanha")
    glyph(p, 74, 50, "?", 142, 1, 1.6, kind="espanha")
    p.line("M-70 -94c20-14 40 14 60 0", 1, .5, dash="3 4")
    p.dim_h(-90, 10, 130, tick=4)
    p.node(-40, -64, 3)


@motif("letras-ingles", "Aspas, e comercial e onda sonora")
def letras_en(p):
    bubble(p, -210, -140, 300, 200, 1, .08)
    glyph(p, -150, 10, "“", 220, 1, 1.4, kind="reino-unido")
    glyph(p, -10, 30, "&amp;", 170, 1, 1.6, italic=True, kind="reino-unido")
    type_guides(p, -200, 80, 30, 66, 116, .3)
    # onda sonora
    pts = []
    for i in range(80):
        x = 110 + i * 1.5
        env = math.sin(math.pi * i / 79)
        pts.append((x, -10 + 50 * env * math.sin(i * .9)))
    p.line("M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts), 1.8)
    p.line("M100 -10H230", 1, .4, dash="3 4")
    p.text_lines(-180, 110, [180, 140, 160], 14, 1.6, .45)
    p.node(110, -10, 3)


@motif("letras-portugues-alemao", "Livro aberto, Eszett e marcador")
def letras_de(p):
    p.shape("M-210 130L-200 -60C-140 -84-60 -76 0 -44C60 -76 140 -84 200 -60L210 130C140 108 60 114 0 140C-60 114-140 108-210 130Z", 2.4, .12)
    p.line("M0 -44V140", 2)
    p.line("M-216 142C-140 120-60 126 0 152C60 126 140 120 216 142", 1.4, .6)
    glyph(p, -100, 70, "ß", 150, 1, 1.5, kind="alemanha")
    p.text_lines(30, -30, [140, 120, 150, 100, 140, 120, 90, 130], 18, 1.6, .5)
    p.shape("M150 -70v80l-12-10-12 10v-80Z", 1.6, .35)
    type_guides(p, -180, -20, 70, 50, 100, .3)
    p.node(0, -44, 3)
    p.sparkle(-160, -110, 8)


@motif("letras-portugues-espanhol", "Dois balões de fala com ç e ñ")
def letras_pt_es(p):
    bubble(p, -220, -150, 230, 170, 1, .1)
    bubble(p, -20, -40, 240, 170, -1, .14)
    glyph(p, -105, -6, "ç", 130, 1, 1.5, kind="espanha")
    glyph(p, 100, 104, "ñ", 130, 1, 1.5, kind="espanha")
    p.line("M-40 -40C10 -90 80 -90 120 -60M124 -70l-4 10 10 2", 1.6, .7, dash="5 4")
    p.line("M-80 90C-60 140 0 150 -10 120", 1.2, .5, dash="3 4")
    p.text_lines(-196, 60, [90, 70], 12, 1.6, .45)
    p.node(-40, -40, 3)


@motif("letras-portugues-frances", "Pena tinteiro com acento agudo")
def letras_fr(p):
    p.raw('<g transform="translate(20 -10) rotate(38)">')
    nib = "M-34 -150h68v70l-10 90-24 54-24-54-10-90Z"
    p.shape(nib, 2.6, .14)
    p.line("M0 -40V64", 1.8)
    p.circle(0, -40, 9, 2, fo=.35)
    p.shape("M-40 -190h80v40h-80Z", 2, .2)
    p.hatch("M-40 -190h80v40h-80Z", 0, 6, .8, .5)
    p.line("M-24 -80c8 30 8 60 0 90M24 -80c-8 30-8 60 0 90", 1, .5)
    p.raw('</g>')
    # traço de tinta
    p.line("M-230 140C-180 60-120 160-60 110S20 40 60 110 140 150 180 100", 3, .9)
    p.line("M-230 148C-180 68-120 168-60 118", 1, .4)
    glyph(p, -130, 40, "é", 150, 1, 1.5, italic=True, kind="franca")
    type_guides(p, -200, -40, 40, 60, 104, .3)
    p.node(-60, 110, 3)


@motif("letras-portugues-ingles", "Páginas sobrepostas com marcas de revisão")
def letras_pt_en(p):
    p.raw('<g transform="rotate(-8 -60 0)">')
    p.shape("M-200 -140h170v240h-170Z", 2.2, .12)
    p.text_lines(-180, -110, [120, 130, 100, 126, 90, 130, 110, 80, 120, 100, 126], 18, 1.6, .5)
    p.raw('</g>')
    p.raw('<g transform="rotate(7 80 0)">')
    p.shape("M-10 -130h190v250h-190Z", 2.2, .16)
    p.text_lines(10, -100, [140, 120, 150, 100, 140, 70, 130, 150, 110, 90, 140, 120], 18, 1.6, .55)
    p.line("M40 -76c20-8 40 8 60 0M120 14l14 14 26-30", 2, .9)
    uk = flag_fill(p, "reino-unido")
    p.raw(f'<circle cx="70" cy="64" r="18" fill="url(#{uk})" fill-opacity=".5" stroke="{p.a}" stroke-width="2.9" stroke-opacity=".8"/>')
    p.raw('</g>')
    p.line("M-30 -20C0 -60 30 -60 50 -30M42 -38l8 8 4-12", 1.6, .8, dash="4 4")
    p.node(-30, -20, 3)
    p.sparkle(200, -150, 8)


@motif("letras-portugues-italiano", "Arco romano com letra capital", "rect")
def letras_it(p):
    # arco
    p.shape("M-180 150V-20A110 110 0 0 1 40 -20V150H0V-20A70 70 0 0 0 -140 -20V150Z", 2.4, .14)
    p.hatch("M-180 150V-20A110 110 0 0 1 40 -20V150H0V-20A70 70 0 0 0 -140 -20V150Z", 45, 8, .7, .25)
    for k in range(9):
        a = math.radians(180 + k * 22.5)
        p.line(f"M{f(-70 + 70 * math.cos(a))} {f(-20 + 70 * math.sin(a))}L{f(-70 + 110 * math.cos(a))} {f(-20 + 110 * math.sin(a))}", 1.4, .8)
    p.shape("M-82 -142h24l-4 30h-16Z", 1.8, .3)
    p.shape("M-196 150h252v12h-252Z", 1.8, .25)
    # capital romana com construção
    glyph(p, 150, 70, "R", 190, 1, 1.5, kind="italia")
    p.circle(150, -10, 48, 1, .45, dash="3 4")
    p.line("M150 -100V100", 1, .4, dash="4 4")
    p.line("M90 70H214M90 -66H214", 1, .4, dash="4 4")
    p.dim_v(226, -66, 70)
    p.node(-70, -130, 3)


@motif("letras-libras-licenciatura", "Mãos em sinal com trajetórias de movimento")
def libras(p):
    def hand(x, y, rot, s, spread=1.0):
        p.raw(f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">')
        palm = "M-34 0c0-24 8-40 34-40s34 16 34 40c0 30-10 56-34 56S-34 30-34 0Z"
        p.fill(palm, .32, color=LINE["verde"])
        p.line(palm, 2.2)
        for i, (dx, l) in enumerate(((-24, 56), (-8, 70), (8, 72), (24, 60))):
            ang = (i - 1.5) * 7 * spread
            p.raw(f'<g transform="rotate({f(ang)} {dx} -36)">')
            p.fill(f"M{dx - 7} -34v-{l - 8}a7 7 0 0 1 14 0v{l - 8}Z", .3, color=LINE["amarelo"])
            p.line(f"M{dx - 7} -34v-{l - 8}a7 7 0 0 1 14 0v{l - 8}Z", 2)
            p.line(f"M{dx - 5} {-34 - l * .45}h10", 1, .5)
            p.raw('</g>')
        p.shape("M-32 10c-18-6-36-22-44-40-4-8 4-14 10-10l30 24Z", 2, .16)
        p.line("M-20 30c12 8 28 8 40 0", 1, .5)
        p.raw('</g>')
    hand(-80, 40, -18, 1.25, 1.2)
    hand(90, 10, 22, 1.1, .6)
    # trajetórias
    pauta_line(p, "M-150 -120A150 150 0 0 1 20 -150", "verde", 1.6, .7, "6 6")
    pauta_line(p, "M14 -158l8 8-12 4", "verde", 1.6, .7)
    pauta_line(p, "M150 -90c40 30 50 60 30 100", "amarelo", 1.4, .6, "4 5")
    for (x, y) in ((-150, -120), (180, 10)):
        p.circle(x, y, 6, 1.6, fo=.4)
    p.circle(0, 0, 200, 1, .3, dash="2 6")
    p.node(20, -150, 3)
    p.sparkle(-200, 100, 7)
