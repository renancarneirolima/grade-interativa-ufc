"""Motivos — lote A (teste de estilo)."""
import math
from kit import f

M = {}
def motif(name, title, frame="circle"):
    def deco(fn):
        M[name] = (fn, title, frame)
        return fn
    return deco


@motif("civil", "Ponte estaiada em prancha técnica", "rect")
def civil(p):
    # água
    for i, y in enumerate((112, 126, 140, 154)):
        p.wave(-235, 235, y, 2.5, 46, i, 1.2, .45 - i * .07)
    # tabuleiro com treliça
    p.shape("M-235 52H235V64H-235Z", 2, .18)
    d = "".join(f"M{x} 64l11 14l11 -14" for x in range(-235, 235, 22))
    p.line(d + "M-235 78H235", 1.1, .55)
    # pilares
    for x in (-95, 105):
        p.shape(f"M{x-14} 78h28v62h-28Z", 1.8, .1)
        p.hatch(f"M{x-14} 78h28v62h-28Z", 45, 6, .8, .4)
        p.shape(f"M{x-22} 140h44v10h-44Z", 1.6, .15)
        # torre em H
        p.shape(f"M{x-9} -150h6v202h-6ZM{x+3} -150h6v202h-6Z", 1.8, .2)
        p.line(f"M{x-6} -112h12M{x-6} -40h12M{x-6} 20h12", 2, .9)
        p.dot(x, -154, 3.4)
        # estais em leque
        cables = ""
        for k in range(1, 8):
            ty = -146 + k * 9
            cables += f"M{x} {ty}L{x - 16 - k * 17} 52M{x} {ty}L{x + 16 + k * 17} 52"
        p.line(cables, 1.05, .85)
    # cotas
    p.dim_h(-95, 105, -168)
    p.dim_v(205, -150, 52)
    p.center_mark(-95, -112, 8)
    p.center_mark(105, -112, 8)
    p.label(-228, -150, 3, 54)
    p.node(-95, -154, 3)
    p.node(105, -154, 3)


@motif("direito-diurno", "Balança da justiça entre colunas")
def direito(p):
    # colunas ao fundo
    for x in (-150, 150):
        p.shape(f"M{x-18} -96h36v196h-36Z", 1.6, .06, .55)
        p.line("".join(f"M{x+dx} -90v184" for dx in (-10, -3, 4, 11)), .9, .35)
        p.line(f"M{x-26} -104h52M{x-22} -96h44M{x-26} 108h52M{x-22} 100h44", 1.6, .55)
    p.line("M-182 -128L0 -176L182 -128Z", 1.4, .4)
    p.line("M-176 -116H176", 1.4, .4)
    # haste e base
    p.shape("M-6 -120h12v196h-12Z", 1.8, .2)
    p.shape("M-50 104c4-16 20-26 50-26s46 10 50 26Z", 2, .18)
    p.shape("M-64 104h128v12h-128Z", 1.8, .2)
    p.hatch("M-64 104h128v12h-128Z", 60, 5, .8, .45)
    p.circle(0, -128, 12, 2, fo=.18)
    p.dot(0, -128, 4)
    p.line("M0 -148v-8M-6 -152h12", 2)
    # travessão
    p.shape("M-118 -110c40-12 196-12 236 0l-2 6c-40-10-192-10-232 0Z", 1.8, .22)
    for s in (-1, 1):
        x = s * 112
        p.circle(x, -106, 4, 1.6)
        # correntes
        p.line(f"M{x} -102L{x-36} 4M{x} -102L{x+36} 4M{x} -102V4", 1.1, .8, dash="5 3")
        # prato
        p.shape(f"M{x-46} 4h92c-6 22-24 34-46 34s-40-12-46-34Z", 2, .16)
        p.line(f"M{x-34} 14c20 6 48 6 68 0", 1, .5)
    p.dim_h(-112, 112, -146)
    p.node(0, -128, 3)
    p.sparkle(150, -150, 8)


@motif("ciencia-computacao", "Notebook de desenvolvedor com editor de código aberto")
def cc(p):
    MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace"
    # tampa e tela
    p.shape("M-176 -168h312a10 10 0 0 1 10 10v198h-332v-198a10 10 0 0 1 10-10Z", 2.6, .1)
    p.shape("M-160 -152h280v180h-280Z", 1.4, .16)
    p.dot(-20, -160, 2.2, .8)
    # barra da janela e abas
    p.line("M-160 -138h280", 1, .6)
    for i in range(3):
        p.circle(-150 + i * 9, -145, 2.6, 1, .8)
    p.shape("M-100 -138h52v-12h-52Z", 1, .35)
    p.line("M-92 -144h30M-40 -144h30", 1.6, .6)
    # árvore de arquivos
    p.line("M-104 -138V28", 1, .5)
    tree = [(0, 30, 1), (1, 26, .6), (1, 34, .9), (2, 24, .55), (2, 30, .55), (1, 22, .6), (0, 28, 1), (1, 32, .6), (1, 26, .6), (0, 24, .9), (0, 30, .6)]
    for k, (lvl, w, o) in enumerate(tree):
        y = -126 + k * 11
        x = -152 + lvl * 8
        p.shape(f"M{x} {y - 3}h5v5h-5Z", .8, .5, o)
        p.line(f"M{x + 9} {y}h{w}", 2.2, o * .7)
    p.shape("M-158 -98h52v10h-52Z", .6, .12, .4)
    # código: números de linha e linhas com recuo
    code = [(0, [(18, 1), (40, .6), (14, 1)]), (1, [(22, .6), (30, .9)]), (1, [(14, 1), (26, .55), (20, .8)]),
            (2, [(30, .6), (18, .9)]), (2, [(16, 1), (34, .6)]), (1, [(8, .6)]), (1, []),
            (1, [(26, 1), (22, .6), (12, .9)]), (2, [(36, .55), (16, .8)]), (3, [(20, .9), (28, .55)]),
            (2, [(8, .6)]), (1, [(18, 1), (24, .6)]), (0, [(8, .6)])]
    for k, (ind, toks) in enumerate(code):
        y = -126 + k * 9.5
        p.line(f"M-96 {f(y)}h6", 1.6, .35)
        x = -82 + ind * 12
        for w, o in toks:
            p.line(f"M{f(x)} {f(y)}h{w}", 2.4, o)
            x += w + 5
    # linha atual destacada e cursor
    cy = -126 + 9 * 9.5
    p.fill(f"M-100 {f(cy - 5)}h220v10h-220Z", .12)
    p.shape(f"M{-82 + 3 * 12 + 20 + 5 + 28 + 4} {f(cy - 5)}h5v10h-5Z", 1, .9)
    # minimapa
    p.line("".join(f"M106 {-130 + k * 5}h{4 + (k * 7) % 9}" for k in range(22)), 1.2, .4)
    # terminal
    p.shape("M-100 -4h220v32h-220Z", 1.2, .2)
    p.line("M-100 4h220", .8, .5)
    p.line("M-94 14l5 3-5 3M-84 20h40", 1.6, .9)
    p.line("M-36 20h30", 1.6, .55)
    p.line("M100 12l4 4 8-9", 1.8)
    # base com teclado em perspectiva
    base = "M-176 40H136L178 106H-218Z"
    p.shape(base, 2.4, .12)
    p.shape("M-218 106H178v6a6 6 0 0 1-6 6H-212a6 6 0 0 1-6-6Z", 1.8, .22)
    rows = 5
    keys = ""
    for r in range(rows + 1):
        t = .08 + r * .11
        y = 40 + 66 * t
        xl = -176 + (-218 + 176) * t + 18
        xr = 136 + (178 - 136) * t - 18
        keys += f"M{f(xl)} {f(y)}H{f(xr)}"
    for c in range(15):
        u = c / 14
        x_top = -158 + (118 + 158) * u
        x_bot = -158 + (-218 + 176) * .63 + ((118 + (178 - 136) * .63) - (-158 + (-218 + 176) * .63)) * u
        keys += f"M{f(x_top)} {f(40 + 66 * .08)}L{f(x_bot)} {f(40 + 66 * .63)}"
    p.line(keys, .9, .6)
    p.shape("M-52 88h64l4 14h-72Z", 1.4, .15)
    # caneca com vapor
    p.shape("M190 50h40v52c0 8-6 12-12 12h-16c-6 0-12-4-12-12Z", 2, .16)
    p.line("M230 62c14 0 14 26 0 26", 2)
    p.line("M200 40c-6-10 6-14 0-24M214 40c-6-10 6-14 0-24", 1.4, .7)
    # nota adesiva e símbolos flutuantes
    p.raw('<g transform="translate(150 -150) rotate(8)">')
    p.shape("M0 0h46v44h-46Z", 1.6, .3)
    p.line("M8 14h28M8 24h20M8 34h24", 1.4, .7)
    p.raw('</g>')
    p.raw(f'<text x="-214" y="-118" font-family="{MONO}" font-size="44" font-weight="700" fill="{p.a}" fill-opacity=".15" stroke="{p.a}" stroke-width="3" text-anchor="middle">{{}}</text>')
    p.raw(f'<text x="200" y="10" font-family="{MONO}" font-size="30" font-weight="700" fill="{p.a}" fill-opacity=".15" stroke="{p.a}" stroke-width="2.6" text-anchor="middle">&lt;/&gt;</text>')
    p.dim_h(-176, 136, 130)
    p.node(-20, -160, 2.6)


@motif("medicina", "Estetoscópio sobre traçado de eletrocardiograma")
def medicina(p):
    # tira de ECG com grade
    p.shape("M-230 -10h300v110h-300Z", 1.2, .06, .5)
    p.line("".join(f"M{x} -10v110" for x in range(-210, 70, 20)) + "".join(f"M-230 {y}h300" for y in range(10, 100, 20)), .7, .25)
    p.line("M-230 60h46l10-8 10 8h18l8 14 12-92 14 112 10-32h22l12-10 14 10h40l10-8 10 8h18l8 14 12-92 10 64", 2.4, 1)
    # estetoscópio
    p.line("M120 -160c-6 40-2 80 22 104M182 -160c6 40 2 80-22 104", 2.6, 1)
    p.shape("M114 -170a6 6 0 1 1 12 0a6 6 0 1 1-12 0ZM176 -170a6 6 0 1 1 12 0a6 6 0 1 1-12 0Z", 1.6, .4)
    p.line("M142 -56c14 14 18 14 18 14s4 0 18-14M151 -46c0 40 0 70-22 104-20 30-56 40-78 26", 3, 1)
    p.line("M151 -46c0 40 0 70-22 104-20 30-56 40-78 26", 1, .5)
    p.circle(38, 78, 30, 2.4, fo=.16)
    p.circle(38, 78, 21, 1.4, .8)
    p.circle(38, 78, 8, 1.4, .8, fo=.3)
    p.hatch("M8 78a30 30 0 1 0 60 0a30 30 0 1 0-60 0Z", 35, 6, .8, .3)
    p.line("M38 40v8M38 108v8M0 78h8M68 78h8", 1.4, .7)
    p.dim_v(214, -160, 104)
    p.node(38, 78, 3)
    p.label(-228, -40, 2, 60)


@motif("musica", "Violão e pauta musical")
def musica(p):
    # pauta
    for i in range(5):
        p.line(f"M-230 {-150 + i * 12}H40", 1, .45)
    for (x, y) in ((-200, -114), (-160, -126), (-120, -102), (-80, -132), (-40, -120), (0, -108)):
        p.shape(f"M{x} {y}c0-5 9-8 13-4 3 4-2 10-9 10-5 0-4-3-4-6Z", 1.4, .7)
        p.line(f"M{x+13} {y-2}v-34", 1.6)
    p.line("M-187 -148h40M-67 -156h80", 3, .9)
    # violão inclinado
    g = '<g transform="translate(78 14) rotate(-32) scale(.8) translate(-40 -6)">'
    p.raw(g)
    body = "M40 -20c34 0 48 22 44 46-3 18-18 26-18 40 0 16 26 30 24 62-2 40-30 64-50 64s-48-24-50-64c-2-32 24-46 24-62 0-14-15-22-18-40-4-24 10-46 44-46Z"
    p.shape(body, 2.4, .16)
    p.hatch(body, 70, 7, .8, .18)
    p.circle(40, 90, 20, 2, fo=.25)
    p.circle(40, 90, 26, 1, .6, dash="2 3")
    p.circle(40, 90, 30, 1, .4)
    p.shape("M24 150h32v10h-32Z", 1.6, .3)
    p.shape("M33 -200h14v180h-14Z", 1.8, .2)
    p.line("".join(f"M33 {y}h14" for y in range(-190, -20, 16)), 1, .7)
    p.shape("M28 -232h24l-3 32h-18Z", 1.8, .25)
    for k in range(3):
        p.circle(24, -224 + k * 10, 3, 1.2)
        p.circle(56, -224 + k * 10, 3, 1.2)
    p.line("".join(f"M{36 + k * 1.6} -200V155" for k in range(6)), .7, .9)
    p.raw("</g>")
    p.dim_h(-230, 40, -176)
    p.sparkle(150, -110, 9)
    p.sparkle(-10, 60, 6)


@motif("geologia", "Corte geológico com dobra e falha", "rect")
def geologia(p):
    def band(y0, y1, phase, amp):
        top = []
        bot = []
        for i in range(41):
            x = -230 + i * 11.5
            off = 26 if x > 40 else 0
            top.append((x, y0 + amp * math.sin(x / 70 + phase) - off))
            bot.append((x, y1 + amp * math.sin(x / 70 + phase) - off))
        return top, bot
    layers = [(-60, -26, 34, 45, .22), (-26, 8, 34, 135, .12), (8, 40, 34, 90, .2), (40, 78, 34, 0, .1), (78, 120, 34, 30, .16)]
    for (y0, y1, amp, ang, fo) in layers:
        top, bot = band(y0, y1, 0.4, amp * .5)
        # divide no plano de falha em x=40
        for side in (0, 1):
            tp = [pt for pt in top if (pt[0] <= 40) == (side == 0)]
            bt = [pt for pt in bot if (pt[0] <= 40) == (side == 0)]
            d = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in tp) + "L" + "L".join(f"{f(x)} {f(y)}" for x, y in reversed(bt)) + "Z"
            p.shape(d, 1.6, fo)
            p.hatch(d, ang, 6 + (y0 % 3), .8, .35)
    # falha
    p.line("M64 -150L18 150", 2.8, 1, dash="10 6")
    p.line("M78 -110l-10 26 18-10M8 110l10-26-18 10", 2, .9)
    # superfície e vegetação
    p.line("M-230 -96c40-18 80-20 120-8s70 6 110-14 80-30 110-26 60 10 120 6", 2, .9)
    for x in (-180, -120, 150, 200):
        p.line(f"M{x} -102v-16m-6 6 6-6 6 6", 1.4, .7)
    # martelo
    p.raw('<g transform="translate(-170 -150) rotate(-24)">')
    p.shape("M-6 0h12v70h-12Z", 1.6, .25)
    p.shape("M-26 -14h52v16h-52Z", 1.8, .3)
    p.raw('</g>')
    # cristais
    p.shape("M170 -150l18-24 18 24-6 34h-24Z", 1.6, .25)
    p.line("M188 -174v58M176 -150h24", 1, .6)
    p.dim_v(-212, -60, 120)
    p.label(110, 140, 2, 60)
    p.node(41, 0, 3)
