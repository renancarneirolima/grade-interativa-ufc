"""Motivos — lote F: saúde, ambiente, direito, educação e mídias."""
import math
from kit import f
from motifs_e import figure, poly

M = {}
def motif(name, title, frame="circle"):
    def deco(fn):
        M[name] = (fn, title, frame)
        return fn
    return deco


def scales(p, x, y, s=1.0):
    p.raw(f'<g transform="translate({x} {y}) scale({s})">')
    p.shape("M-6 -120h12v196h-12Z", 1.8, .2)
    p.shape("M-50 104c4-16 20-26 50-26s46 10 50 26Z", 2, .18)
    p.shape("M-64 104h128v12h-128Z", 1.8, .2)
    p.circle(0, -128, 12, 2, fo=.18)
    p.shape("M-118 -110c40-12 196-12 236 0l-2 6c-40-10-192-10-232 0Z", 1.8, .22)
    for sx in (-1, 1):
        cx = sx * 112
        p.circle(cx, -106, 4, 1.6)
        p.line(f"M{cx} -102L{cx - 36} 4M{cx} -102L{cx + 36} 4M{cx} -102V4", 1.1, .8, dash="5 3")
        p.shape(f"M{cx - 46} 4h92c-6 22-24 34-46 34s-40-12-46-34Z", 2, .16)
    p.raw('</g>')


def window(p, x, y, w, h, fo=.08):
    p.shape(f"M{x} {y}h{w}v{h}h-{w}Z", 2.2, fo)
    p.line(f"M{x} {y + 22}h{w}", 1.4, .7)
    for i in range(3):
        p.circle(x + 14 + i * 13, y + 11, 3.5, 1.2, .8)


def open_book(p, fo=.12):
    p.shape("M-200 130L-190 -10C-130 -32-60 -26 0 4C60 -26 130 -32 190 -10L200 130C130 110 60 116 0 142C-60 116-130 110-200 130Z", 2.4, fo)
    p.line("M0 4V142", 2)
    p.line("M-206 142C-130 120-60 126 0 152C60 126 130 120 206 142", 1.4, .6)


@motif("fisioterapia", "Joelho em flexão com goniômetro")
def fisio(p):
    # fêmur
    femur = "M-24 -172c8-6 26-6 34 0l-2 112c14 10 22 26 18 44-4 14-18 22-30 20-10 6-30 4-36-10-6-16 0-36 12-50Z"
    p.shape(femur, 2.4, .14)
    p.hatch(femur, 70, 8, .7, .22)
    p.line("M-8 -150v100", 1, .4, dash="4 4")
    # tíbia e fíbula, articuladas no joelho
    p.raw('<g transform="translate(-6 8) rotate(-42)">')
    tibia = "M-30 14c18-8 42-8 58 0-4 12-12 20-14 30l-4 120h-22l-4-120c-2-10-10-18-14-30Z"
    p.shape(tibia, 2.4, .14)
    p.hatch(tibia, 110, 8, .7, .22)
    p.shape("M20 40h8l-2 116h-6Z", 1.4, .2)
    p.shape("M-22 168h34v12h-34Z", 1.6, .25)
    p.raw('</g>')
    p.shape("M-34 -12c4-14 18-20 30-14 12 6 14 20 8 30-8 10-26 8-34-4Z", 1.8, .3)
    p.circle(-6, 8, 6, 1.6, fo=.5)
    # goniômetro: arco entre o eixo do fêmur e a tíbia
    r = 110
    a0, a1 = 90, 48
    p.line(f"M{f(-6 + r * math.cos(math.radians(a0)))} {f(8 + r * math.sin(math.radians(a0)))}A{r} {r} 0 0 0 {f(-6 + r * math.cos(math.radians(a1)))} {f(8 + r * math.sin(math.radians(a1)))}", 2.4)
    for k in range(0, 15):
        a = math.radians(30 + k * 6)
        l = 12 if k % 5 == 0 else 6
        p.line(f"M{f(-6 + (r + 6) * math.cos(a))} {f(8 + (r + 6) * math.sin(a))}L{f(-6 + (r + 6 + l) * math.cos(a))} {f(8 + (r + 6 + l) * math.sin(a))}", 1.2, .8)
    ax, ay = -6 + r * math.cos(math.radians(a1)), 8 + r * math.sin(math.radians(a1))
    p.line(f"M{f(ax - 12)} {f(ay + 2)}L{f(ax)} {f(ay)}L{f(ax - 4)} {f(ay + 12)}", 2.2)
    p.line(f"M-6 8V170", 1, .5, dash="4 5")
    # faixa elástica
    p.line("M90 -160C150 -120 170 -40 150 40S170 140 220 150", 4, .45)
    p.line("M90 -160C150 -120 170 -40 150 40S170 140 220 150", 1.2, .9, dash="8 6")
    p.dim_v(-110, -172, 8)
    p.label(60, -170, 2, 60)
    p.node(-6, 8, 3)


@motif("farmacia", "Frasco, almofariz e cápsulas")
def farmacia(p):
    # frasco
    p.shape("M-190 -90h100v200c0 10-8 18-18 18h-64c-10 0-18-8-18-18Z", 2.4, .12)
    p.shape("M-180 -130h80v40h-80Z", 2, .3)
    p.line("".join(f"M{x} -130v40" for x in range(-172, -100, 8)), .8, .6)
    p.shape("M-176 -30h72v70h-72Z", 1.6, .2)
    p.text_lines(-166, -14, [50, 40, 52], 12, 1.8, .7)
    p.fill("M-190 70h100v40c0 10-8 18-18 18h-64c-10 0-18-8-18-18Z", .3)
    # almofariz e pistilo
    p.shape("M-40 40h160c0 50-36 80-80 80s-80-30-80-80Z", 2.4, .16)
    p.hatch("M-40 40h160c0 50-36 80-80 80s-80-30-80-80Z", 120, 8, .7, .25)
    p.shape("M-20 120h120l10 24h-140Z", 2, .2)
    p.raw('<g transform="rotate(32 60 0)">')
    p.shape("M48 -120h24v130a12 12 0 0 1-24 0Z", 2.2, .25)
    p.raw('</g>')
    p.line("M-48 40h176", 2)
    # cápsulas
    for (x, y, rot) in ((160, -110, 30), (190, -40, -20), (130, -40, 70)):
        p.raw(f'<g transform="translate({x} {y}) rotate({rot})">')
        p.shape("M-12 -26a12 12 0 0 1 24 0v26h-24Z", 1.8, .45)
        p.shape("M-12 0h24v26a12 12 0 0 1-24 0Z", 1.8, .12)
        p.raw('</g>')
    # molécula
    p.line("M40 -150L80 -130L80 -90L40 -70L0 -90L0 -130Z", 1.8, .8)
    p.dim_v(214, 40, 144)
    p.node(80, -130, 3)


@motif("odontologia", "Dente em corte com espelho clínico")
def odonto(p):
    tooth = "M-70 -140C-40 -160-10 -140 0 -136C10 -140 40 -160 70 -140C100 -118 90 -60 70 -30C60 0 56 50 44 110C38 140 20 140 14 110L4 50C2 40-2 40-4 50L-14 110C-20 140-38 140-44 110C-56 50-60 0-70 -30C-90 -60-100 -118-70 -140Z"
    p.shape(tooth, 2.8, .14)
    # esmalte, dentina e polpa
    p.line("M-62 -120C-36 -136-10 -120 0 -116C10 -120 36 -136 62 -120C80 -100 76 -60 60 -40", 1.4, .7)
    pulp = "M-26 -90C-12 -100 12 -100 26 -90C30 -60 24 -30 14 0L8 90H4L0 20-4 90H-8L-14 0C-24 -30-30 -60-26 -90Z"
    p.shape(pulp, 1.6, .3)
    p.hatch(tooth, 120, 8, .6, .18)
    p.line("M-110 -30H110", 1, .5, dash="5 5")
    # espelho clínico
    p.raw('<g transform="translate(150 -20) rotate(28)">')
    p.circle(0, -110, 30, 2.4, fo=.18)
    p.circle(0, -110, 22, 1.2, .6)
    p.line("M0 -80l4 20", 2.2)
    p.shape("M-6 -60h14l-2 200h-10Z", 2, .2)
    p.line("".join(f"M-4 {y}h10" for y in range(40, 130, 8)), 1, .6)
    p.raw('</g>')
    p.dim_v(-140, -150, 140)
    p.label(110, 110, 3, 70)
    p.node(0, -136, 3)


@motif("enfermagem", "Curativo em cruz, pulso e prancheta")
def enfermagem(p):
    # prancheta
    p.raw('<g transform="rotate(-8)">')
    p.shape("M-210 -130h170v250h-170Z", 2.2, .1)
    p.shape("M-160 -144h70v28h-70Z", 2, .3)
    for k in range(6):
        y = -90 + k * 32
        p.shape(f"M-196 {y}h14v14h-14Z", 1.4, .2)
        p.line(f"M-174 {y + 7}h{90 - (k * 13) % 40}", 1.8, .6)
    p.line("M-194 -84l4 4 8-10M-194 -52l4 4 8-10M-194 -20l4 4 8-10", 1.8)
    p.raw('</g>')
    # curativos cruzados
    for rot, fo in ((-45, .2), (45, .14)):
        p.raw(f'<g transform="translate(90 -30) rotate({rot})">')
        band = "M-110 -26h220a26 26 0 0 1 0 52h-220a26 26 0 0 1 0-52Z"
        p.shape(band, 2.2, fo)
        p.shape("M-30 -26h60v52h-60Z", 1.6, .25)
        for i in range(4):
            for j in range(3):
                p.dot(-20 + i * 13, -14 + j * 14, 2.2, .7)
        p.raw('</g>')
    # pulso
    p.line("M-30 130h50l10-14 12 30 16-58 14 50 10-8h40l12-10 14 10h60", 2.6)
    p.line("M-30 130H220", 1, .3)
    p.node(90, -30, 3)


@motif("ciencias-ambientais", "Curvas de nível, folha e gota em transecto", "rect")
def amb(p):
    for k in range(7):
        r = 26 + k * 22
        pts = []
        for i in range(73):
            a = 2 * math.pi * i / 72
            wob = 1 + .14 * math.sin(2 * a + k * .4) + .07 * math.sin(5 * a)
            pts.append((60 + r * 1.3 * wob * math.cos(a), -20 + r * wob * math.sin(a)))
        p.line(poly(pts) + "Z", 1.8 if k % 3 == 0 else 1, .9 if k % 3 == 0 else .55)
    # transecto com pontos de amostragem
    p.line("M-220 120L200 -150", 1.6, .8, dash="8 6")
    for t in (.15, .35, .55, .75):
        x, y = -220 + 420 * t, 120 - 270 * t
        p.circle(x, y, 8, 2, fo=.4)
        p.line(f"M{f(x + 10)} {f(y)}h18", 1, .6)
    # folha
    p.raw('<g transform="translate(-150 -90) rotate(-20)">')
    leaf = "M0 60C-40 20-40 -40 0 -70C40 -40 40 20 0 60Z"
    p.shape(leaf, 2.2, .22)
    p.line("M0 70V-64M0 30l-20-16M0 0l-22-18M0 30l20-16M0 0l22-18M0 -30l-16-14M0 -30l16-14", 1.2, .7)
    p.raw('</g>')
    # gota e gráfico pequeno
    p.shape("M170 80c14 22 24 36 24 50a24 24 0 0 1-48 0c0-14 10-28 24-50Z", 2, .25)
    p.line("M-200 160h120M-200 160v-50", 1.2, .7)
    p.line("M-196 150l24-14 20 6 24-26 26 4", 1.8)
    p.node(60, -20, 3)


@motif("oceanografia", "Navio de pesquisa, sonar e perfil do fundo")
def oceano(p):
    # superfície
    p.wave(-235, 235, -40, 4, 40, 0, 2, .9)
    p.wave(-235, 235, -30, 3, 40, 1, 1, .4)
    # navio
    p.shape("M-90 -52h180l-24 26h-132Z", 2.2, .2)
    p.shape("M-40 -80h80v28h-80Z", 2, .2)
    p.shape("M-20 -100h40v20h-40Z", 1.8, .3)
    p.line("M0 -100V-140M-20 -124h40M30 -80l40-60M70 -140v20", 2)
    p.line("M-30 -66h10M-10 -66h10M10 -66h10", 2, .8)
    # sonar
    p.fill("M0 -26L-120 150H120Z", .1)
    for k in range(1, 6):
        r = k * 34
        p.line(f"M{f(-r * .68)} {f(-26 + r)}A{r * 1.2} {r * 1.2} 0 0 0 {f(r * .68)} {f(-26 + r)}", 1.4, .8 - k * .1)
    # fundo do mar
    floor = "M-235 150C-180 120-150 160-100 140S-20 100 20 130 90 160 140 120 200 110 235 130V176H-235Z"
    p.shape(floor, 2, .16)
    p.hatch(floor, 45, 8, .7, .3)
    # peixes e bolhas
    for (x, y, s) in ((-170, 40, 1), (150, 20, .8), (-130, 80, .6)):
        p.raw(f'<g transform="translate({x} {y}) scale({s})">')
        p.shape("M-20 0C-10 -12 10 -12 20 0C10 12 -10 12 -20 0ZM20 0l14-10v20Z", 1.8, .3)
        p.raw('</g>')
    for (x, y, r) in ((200, -10, 4), (190, 10, 3), (206, 26, 2.5)):
        p.circle(x, y, r, 1.2, .8)
    p.dim_v(-214, -40, 140)
    p.node(0, -26, 3)


@motif("direito-noturno", "Balança da justiça sob lua crescente")
def direito_n(p):
    scales(p, -20, 20, .95)
    # lua e estrelas
    p.shape("M150 -150a46 46 0 1 0 44 60 36 36 0 1 1-44-60Z", 2.2, .3)
    for (x, y, s) in ((80, -160, 6), (210, -30, 5), (-170, -150, 7), (-200, -60, 4)):
        p.sparkle(x, y, s, layer="parts")
    # arco de colunata
    p.line("M-200 150V-40A180 180 0 0 1 160 -40V150", 1.4, .4, dash="3 6")
    p.line("M-224 150H224", 1.6, .7)
    p.node(-20, -102, 3)


@motif("pedagogia-diurno", "Livro aberto com formas geométricas e sol")
def ped_d(p):
    open_book(p)
    p.text_lines(-170, 30, [140, 120, 150, 100, 130], 18, 1.6, .5)
    p.text_lines(30, 30, [140, 120, 110, 140, 90], 18, 1.6, .5)
    # formas que saem do livro
    p.shape("M-90 -90l26-26 26 26-26 26Z", 2.2, .3)
    p.shape("M-14 -150h40v40h-40Z", 2.2, .2)
    p.shape("M60 -80l26-46 26 46Z", 2.2, .3)
    p.circle(140, -150, 20, 2.2, fo=.25)
    p.line("".join(f"M{f(140 + 28 * math.cos(a))} {f(-150 + 28 * math.sin(a))}L{f(140 + 38 * math.cos(a))} {f(-150 + 38 * math.sin(a))}" for a in [k * math.pi / 4 for k in range(8)]), 1.6, .8)
    p.line("M-64 -64C-40 -30-20 -20 0 4M6 -110C4 -60 2 -30 0 4M86 -80C60 -40 30 -20 0 4", 1, .45, dash="3 5")
    # lápis de cor
    for i, x in enumerate((-200, -180, -160)):
        p.raw(f'<g transform="translate({x} -110) rotate({-10 + i * 10})">')
        p.shape("M-6 -40h12v70h-12ZM-6 30L0 44L6 30Z", 1.6, .25 + i * .1)
        p.raw('</g>')
    p.node(0, 4, 3)


@motif("pedagogia-noturno", "Livro aberto com marcador, lua e estrelas")
def ped_n(p):
    open_book(p, .14)
    p.text_lines(-170, 30, [140, 120, 150, 100, 130], 18, 1.6, .5)
    p.text_lines(30, 30, [140, 120, 110, 140, 90], 18, 1.6, .5)
    p.shape("M120 -14v80l-12-10-12 10v-80Z", 1.6, .4)
    p.shape("M-20 -150a40 40 0 1 0 38 52 32 32 0 1 1-38-52Z", 2.2, .3)
    for (x, y, s) in ((-120, -120, 7), (80, -130, 6), (150, -70, 5), (-170, -60, 4), (40, -60, 4)):
        p.sparkle(x, y, s, layer="parts")
    # luminária
    p.line("M190 130V-60l-40-40", 2)
    p.shape("M120 -120l40 40-24 24-40-40Z", 2, .3)
    p.fill("M110 -70L40 20L120 40Z", .08)
    p.node(0, 4, 3)


@motif("educacao-fisica-abi", "Corredor em pista com cronômetro")
def ed_fisica(p):
    # pista em perspectiva
    for k in range(5):
        p.line(f"M-235 {90 + k * 18}C-60 {70 + k * 18} 80 {80 + k * 20} 235 {60 + k * 22}", 1.4 if k in (0, 4) else 1, .8 if k in (0, 4) else .45)
    for x in range(-200, 220, 60):
        p.line(f"M{x} 88l6 80", .8, .35, dash="3 5")
    J = {"head": (36, -116), "neck": (26, -94), "hip": (-6, -10), "le": (-20, -70), "lh": (-56, -44),
         "re": (70, -72), "rh": (100, -102), "lk": (-60, 24), "lf": (-110, 6), "rk": (42, 40), "rf": (30, 96)}
    figure(p, J)
    for k in range(3):
        p.line(f"M{-130 - k * 20} {-60 + k * 30}h{-60 + k * 10}", 2, .5 - k * .12)
    # cronômetro
    p.circle(160, -110, 44, 2.4, fo=.14)
    p.shape("M150 -166h20v12h-20Z", 1.6, .3)
    p.line("M192 -150l10-10", 2)
    p.line("".join(f"M{f(160 + 36 * math.cos(a))} {f(-110 + 36 * math.sin(a))}L{f(160 + 42 * math.cos(a))} {f(-110 + 42 * math.sin(a))}" for a in [k * math.pi / 6 for k in range(12)]), 1.2, .8)
    p.line("M160 -110l22-18", 2.4)
    p.fill("M160 -110L160 -146A36 36 0 0 1 188 -132Z", .3)
    p.node(-6, -10, 3)


@motif("smd-diurno", "Janela de editor com vídeo e curva de animação")
def smd_d(p):
    window(p, -210, -150, 300, 200)
    p.shape("M-180 -110h170v110h-170Z", 1.8, .12)
    p.shape("M-108 -78l34 23-34 23Z", 2, .5)
    p.line("M-180 26h240", 2.4, .6)
    p.circle(-110, 26, 7, 2, fo=.6)
    p.text_lines(10, -110, [60, 44, 70, 50, 64], 14, 1.8, .6)
    # curva de animação
    window(p, -40, 20, 260, 140, .14)
    pts = [(-20 + i * 4, 140 - 90 / (1 + math.exp(-(i - 28) / 6))) for i in range(58)]
    p.line(poly(pts), 2.6)
    p.line("M-20 140L-20 56M100 50h60M-20 140h220", 1, .45)
    for (x, y) in (pts[0], pts[-1]):
        p.shape(f"M{f(x - 6)} {f(y)}l6-6 6 6-6 6Z", 1.6, .6)
    p.line(f"M{f(pts[0][0])} {f(pts[0][1])}l40 0M{f(pts[-1][0])} {f(pts[-1][1])}l-40 0", 1.2, .7, dash="3 3")
    p.node(-110, 26, 3)


@motif("smd-noturno", "Linha do tempo de edição com nós e lua")
def smd_n(p):
    window(p, -220, -150, 400, 270)
    # trilhas
    for i, y in enumerate((-90, -50, -10)):
        p.line(f"M-200 {y}H160", .8, .35)
        x = -190 + i * 30
        while x < 150:
            w = 40 + (x * 7 + i * 13) % 50
            p.shape(f"M{x} {y - 14}h{min(w, 156 - x)}v28h-{min(w, 156 - x)}Z", 1.6, .14 + .08 * i)
            x += w + 10
    p.line("M-40 -120V10", 2.4)
    p.shape("M-48 -130h16l-8 10Z", 1.6, .6)
    # grafo de nós
    nodes = [(-170, 60), (-90, 80), (-10, 50), (70, 80), (140, 56)]
    p.line(poly(nodes), 1.8, .8)
    for (x, y) in nodes:
        p.shape(f"M{x - 14} {y - 10}h28v20h-28Z", 1.6, .25)
    p.shape("M190 -170a30 30 0 1 0 28 38 24 24 0 1 1-28-38Z", 2, .3)
    p.node(-40, -50, 3)


@motif("danca-licenciatura", "Dançarina em salto com trajetória")
def danca_l(p):
    J = {"head": (10, -134), "neck": (6, -108), "hip": (-4, -24), "le": (-40, -138), "lh": (-66, -170),
         "re": (48, -136), "rh": (84, -164), "lk": (60, -30), "lf": (128, -42), "rk": (-62, -2), "rf": (-128, 16)}
    p.line("M-200 120C-120 120-60 -60 0 -40S120 120 200 120", 1.8, .7, dash="8 6")
    p.line("M-230 150H230", 1.4, .6)
    p.raw(f'<ellipse cx="0" cy="150" rx="70" ry="8" fill="{p.a}" fill-opacity=".2"/>')
    figure(p, J)
    p.circle(0, -10, 180, 1, .3, dash="2 6")
    for (x, y, s) in ((-180, -100, 7), (170, -80, 6)):
        p.sparkle(x, y, s)
    p.node(120, 8, 3)
