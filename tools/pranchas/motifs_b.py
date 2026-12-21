"""Motivos — lote B: engenharias e ciências."""
import math
from kit import f

M = {}
def motif(name, title, frame="circle"):
    def deco(fn):
        M[name] = (fn, title, frame)
        return fn
    return deco


@motif("eletrica", "Torre de transmissão e senoide", "rect")
def eletrica(p):
    # torre treliçada
    p.shape("M-40 160L-14 -150H14L40 160Z", 2, .06)
    d = ""
    ys = [-150, -110, -70, -30, 10, 50, 90, 130, 160]
    def half(y):
        return 14 + (y + 150) / 310 * 26
    for y0, y1 in zip(ys, ys[1:]):
        d += f"M{-half(y0)} {y0}L{half(y1)} {y1}M{half(y0)} {y0}L{-half(y1)} {y1}M{-half(y1)} {y1}H{half(y1)}"
    p.line(d, 1.1, .75)
    # mísulas com isoladores
    for y, span in ((-120, 92), (-62, 118)):
        p.shape(f"M-{span} {y}H{span}l-12 12H-{span - 12}Z", 1.8, .16)
        for s in (-1, 1):
            x = s * (span - 8)
            p.line(f"M{x} {y + 12}v10", 1.4)
            for k in range(4):
                p.raw(f'<ellipse cx="{x}" cy="{y + 24 + k * 6}" rx="6" ry="2.2" stroke="{p.a}" stroke-width="1.8" fill="{p.a}" fill-opacity=".2"/>')
    p.line("M-6 -150L0 -170L6 -150", 1.6)
    # cabos em catenária
    for y, span in ((-120, 92), (-62, 118)):
        for s in (-1, 1):
            x = s * (span - 8)
            p.line(f"M{x} {y + 46}Q{x + s * 60} {y + 76} {x + s * 140} {y + 52}", 1.3, .7)
    # senoide trifásica
    for k, o in enumerate((1, .55, .35)):
        p.wave(-235, 235, 110, 34, 190, k * 2.094, 2.2 if k == 0 else 1.4, o)
    p.line("M-235 110H235", 1, .4, dash="3 5")
    p.dim_v(-200, 76, 144)
    p.node(-92, -96, 3)
    p.node(110, -38, 3)
    p.sparkle(176, -150, 8)


@motif("alimentos", "Maçã em corte com frasco de laboratório")
def alimentos(p):
    apple = "M10 -96c30-24 92-22 118 20 26 42 10 112-24 148-22 24-46 26-62 16-14-8-26-8-40 0-16 10-40 8-62-16-34-36-50-106-24-148 26-42 88-44 118-20Z"
    p.raw('<g transform="translate(-30 30)"><g id="slice">')
    p.shape(apple, 2.6, .14)
    p.shape("M10 -70c22-14 72-12 92 18 20 32 8 86-18 114-16 18-34 20-46 12-12-6-22-6-32 0-12 8-30 6-46-12-26-28-38-82-18-114 20-30 70-32 92-18Z", 1.4, .1, .7)
    p.hatch(apple, 120, 8, .7, .16)
    p.line("M10 -96c-2-18 4-34 16-44", 2.6)
    p.shape("M26 -134c20-20 54-20 68-6-20 18-48 20-68 6Z", 1.8, .3)
    p.line("M30 -132c14-4 34-6 56-4", 1, .7)
    p.raw('</g>')
    # caroço em estrela
    p.raw('<g id="seed">')
    star = ""
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        star += f"M10 20L{f(10 + 46 * math.cos(a))} {f(20 + 46 * math.sin(a))}"
        p.raw(f'<ellipse cx="{f(10 + 30 * math.cos(a))}" cy="{f(20 + 30 * math.sin(a))}" rx="5.5" ry="10" transform="rotate({f(math.degrees(a) + 90)} {f(10 + 30 * math.cos(a))} {f(20 + 30 * math.sin(a))})" fill="{p.a}" fill-opacity=".55" stroke="{p.a}" stroke-width="2"/>')
    p.line(star, 1.2, .6)
    p.raw('</g>')
    p.circle(10, 20, 52, 1, .4, dash="2 4")
    p.raw('</g>')
    # frasco Erlenmeyer
    p.shape("M162 -60h26v40l36 92c4 10-2 18-12 18h-74c-10 0-16-8-12-18l36-92Z", 2.2, .1)
    p.fill("M150 40h76l10 26c3 8-2 16-12 16h-72c-10 0-15-8-12-16Z", .3)
    p.line("M156 -60h38M172 -40v16M172 -8v6", 1.6, .8)
    for (x, y, r) in ((176, 54, 4), (194, 62, 3), (166, 66, 2.5)):
        p.circle(x, y, r, 1.2, .9)
    p.dim_h(-140, 98, 160)
    p.label(150, -150, 3, 64)
    p.node(-20, 50, 3)


@motif("ambiental", "Estação de tratamento de água")
def ambiental(p):
    # tanques circulares em planta
    for (x, y, r) in ((-120, -40, 76), (60, -70, 58)):
        p.circle(x, y, r, 2.2, fo=.1)
        p.circle(x, y, r - 14, 1.2, .6)
        p.circle(x, y, 10, 1.6, fo=.3)
        p.line("".join(f"M{f(x + 12 * math.cos(a))} {f(y + 12 * math.sin(a))}L{f(x + (r - 16) * math.cos(a))} {f(y + (r - 16) * math.sin(a))}" for a in [k * math.pi / 4 for k in range(8)]), 1, .5)
        p.wave(x - r + 18, x + r - 18, y + 20, 3, 22, 0, 1, .55)
    # tubulações
    p.line("M-44 -40H2M-120 36V90H40V-12M118 -70H180V60H230", 3, .9)
    p.line("M-44 -46H2M-44 -34H2", 1, .5)
    for (x, y) in ((40, 90), (180, -70), (180, 60)):
        p.circle(x, y, 7, 1.6, fo=.3)
    # tanque retangular (decantador) com fluxo
    p.shape("M80 40h120v86h-120Z", 2, .1)
    p.hatch("M80 96h120v30h-120Z", 30, 6, .8, .45)
    for k in range(3):
        p.line(f"M{94 + k * 34} 62h22l-6-5m6 5-6 5", 1.4, .8)
    # gota
    p.shape("M-200 66c12-20 26-36 26-52a26 26 0 0 0-52 0c0 16 14 32 26 52Z", 2.2, .2)
    p.line("M-210 14c0-10 6-18 12-20", 1.4, .7)
    p.dim_h(-196, -44, 150)
    p.node(-120, -40, 3)
    p.node(60, -70, 3)
    p.label(110, -160, 2, 60)


@motif("renovaveis", "Aerogeradores e painéis solares", "rect")
def renovaveis(p):
    # sol técnico
    p.circle(-110, -86, 50, 2.2, fo=.16)
    p.circle(-110, -86, 64, 1, .45, dash="3 5")
    p.line("".join(f"M{f(-110 + 74 * math.cos(a))} {f(-86 + 74 * math.sin(a))}L{f(-110 + 88 * math.cos(a))} {f(-86 + 88 * math.sin(a))}" for a in [k * math.pi / 8 for k in range(16)]), 1.6, .7)
    # turbinas
    def turbine(x, y, h, rot, s=1.0):
        p.shape(f"M{x - 5 * s} {y}L{x - 2.5 * s} {y - h}h{5 * s}L{x + 5 * s} {y}Z", 1.6, .2)
        hx, hy = x, y - h
        p.shape(f"M{hx - 4} {hy - 6}h22v12h-22Z", 1.4, .3)
        for k in range(3):
            a = math.radians(rot + k * 120)
            bx, by = hx + 72 * s * math.cos(a), hy + 72 * s * math.sin(a)
            px, py = -math.sin(a) * 7 * s, math.cos(a) * 7 * s
            p.shape(f"M{f(hx)} {f(hy)}Q{f(hx + (bx - hx) * .4 + px)} {f(hy + (by - hy) * .4 + py)} {f(bx)} {f(by)}Q{f(hx + (bx - hx) * .5 - px * .3)} {f(hy + (by - hy) * .5 - py * .3)} {f(hx)} {f(hy)}Z", 1.6, .25)
        p.circle(hx, hy, 6, 1.6, fo=.5)
        p.circle(hx, hy, 76 * s, 1, .25, dash="2 5")
    turbine(40, 120, 190, -20, 1)
    turbine(170, 120, 130, 30, .7)
    # painéis solares em perspectiva
    for i in range(2):
        x0 = -220 + i * 112
        d = f"M{x0} 150l30-56h80l-30 56Z"
        p.shape(d, 1.8, .2)
        grid = "".join(f"M{f(x0 + k * 20)} 150l30-56" for k in range(1, 4)) + "".join(f"M{f(x0 + 30 * t)} {f(150 - 56 * t)}h80" for t in (1 / 3, 2 / 3))
        p.line(grid, 1, .7)
        p.line(f"M{x0 + 40} 150v14M{x0 + 70} 128v36", 1.4, .7)
    p.line("M-235 164H235", 1.4, .6)
    p.dim_v(214, -70, 120)
    p.node(40, -70, 3)
    p.sparkle(-110, -86, 10)


@motif("telecom", "Antena parabólica e ondas de sinal")
def telecom(p):
    # prato parabólico inclinado
    p.raw('<g transform="rotate(-28 -30 20)">')
    dish = "M-150 -20Q-30 110 90 -20Z"
    p.shape(dish, 2.4, .16)
    for t in (.25, .5, .75):
        p.line(f"M{f(-150 + 240 * t)} -20Q{f(-150 + 240 * t)} {f(-20 + 70 * math.sin(math.pi * t))} {f(-150 + 240 * t)} {f(-20 + 70 * math.sin(math.pi * t) * 1.02)}", .9, .5)
    for k in range(1, 4):
        p.line(f"M{f(-150 + 30 * k)} -20Q-30 {f(110 - 30 * k)} {f(90 - 30 * k)} -20", 1, .45)
    p.line("M-150 -20L-30 -110L90 -20M-30 -110V30", 1.4, .8)
    p.shape("M-38 -122h16v14h-16Z", 1.6, .4)
    p.raw('</g>')
    # base e suporte
    p.line("M-20 70L-60 160M-20 70L20 160M-20 70v-28", 2.4)
    p.shape("M-80 160h120v10h-120Z", 1.6, .25)
    p.circle(-20, 70, 8, 1.8, fo=.4)
    # ondas
    for k in range(4):
        r = 50 + k * 34
        a0, a1 = math.radians(-62), math.radians(-8)
        x0, y0 = 40 + r * math.cos(a0), -130 + r * math.sin(a0)
        x1, y1 = 40 + r * math.cos(a1), -130 + r * math.sin(a1)
        p.line(f"M{f(x0)} {f(y0 + 90)}A{r} {r} 0 0 1 {f(x1)} {f(y1 + 90)}", 2.2 - k * .3, 1 - k * .2)
    # satélite
    p.raw('<g transform="translate(176 -130) rotate(20)">')
    p.shape("M-12 -10h24v20h-24Z", 1.8, .3)
    p.shape("M-60 -8h40v16h-40ZM20 -8h40v16h-40Z", 1.4, .2)
    p.line("M-50 -8v16M-40 -8v16M-30 -8v16M30 -8v16M40 -8v16M50 -8v16", .9, .7)
    p.line("M0 10v12", 1.6)
    p.raw('</g>')
    p.line("M150 -98L62 -48", 1.2, .6, dash="4 5")
    p.dim_h(-120, 60, 160)
    p.node(176, -130, 3)
    p.label(-228, -150, 3, 54)


@motif("metalurgica", "Laminador e chapa em brasa", "rect")
def metalurgica(p):
    # cilindros do laminador
    for (x, y, r) in ((-40, -70, 54), (-40, 48, 54), (-40, -150, 28), (-40, 126, 28)):
        p.circle(x, y, r, 2.2, fo=.12)
        p.circle(x, y, r * .7, 1, .5)
        p.circle(x, y, r * .2, 1.6, fo=.35)
        p.hatch(f"M{x - r} {y}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0Z", 30, 6, .7, .25)
    p.line("M-40 -122v-0M-110 -160V158M30 -160V158", 1.4, .5)
    p.shape("M-122 -170h164v12h-164ZM-122 154h164v12h-164Z", 1.6, .2)
    # chapa
    p.shape("M-235 -12H-90L-40 -14L235 -8V6L-40 0L-90 14H-235Z", 2.2, .3)
    p.hatch("M-40 -14L235 -8V6L-40 0Z", 0, 3, .6, .5)
    for k in range(6):
        x = 40 + k * 32
        p.line(f"M{x} -18c4-8 0-14 6-22", 1.2, .6 - k * .07)
    # caçamba de metal líquido
    p.raw('<g transform="translate(150 -110) rotate(18)">')
    p.shape("M-44 -30h88l-12 70h-64Z", 2, .14)
    p.fill("M-38 -22h76l-3 16h-70Z", .5)
    p.line("M-52 -30h104M-50 -10l-14-6M50 -10l14-6", 1.8)
    p.raw('</g>')
    p.line("M170 -62c4 18-2 28 4 44", 3, .8)
    p.dim_v(-170, -70, 48)
    p.dim_h(-90, -40, 120, tick=4)
    p.node(-40, -11, 3)
    p.sparkle(200, 30, 7)


@motif("quimica", "Coluna de destilação e reator")
def quimica(p):
    # coluna
    p.shape("M-150 -160h52v300h-52Z", 2.2, .1)
    p.shape("M-150 -160c0-16 52-16 52 0Z", 1.6, .2)
    for y in range(-130, 140, 22):
        p.line(f"M-150 {y}h40M-108 {y}l-6 6", 1.2, .7)
    p.line("M-98 -140H-40V-176H40M-98 100H-60V160", 2.2)
    # condensador
    p.shape("M40 -186h80v20h-80Z", 1.8, .2)
    p.line("M50 -176h60", 1, .5, dash="4 4")
    # reator encamisado
    p.shape("M30 -40h110v120c0 20-24 34-55 34s-55-14-55-34Z", 2.2, .12)
    p.shape("M18 -50h134v12h-134Z", 1.6, .25)
    p.line("M85 -80V40M60 40h50M66 20h38", 2)
    p.shape("M70 -100h30v20h-30Z", 1.6, .3)
    p.hatch("M30 20h110v60c0 20-24 34-55 34s-55-14-55-34Z", 135, 6, .8, .45)
    p.wave(34, 136, 20, 3, 24, 0, 1.4, .8)
    p.line("M120 -176h40v136M140 114v30h60", 2.2)
    # trocador
    p.shape("M176 100h54v30h-54Z", 1.8, .16)
    p.line("M186 100l8 30 8-30 8 30 8-30", 1.1, .7)
    # instrumentos
    for (x, y) in ((-60, -140), (160, 30)):
        p.circle(x, y, 11, 1.6, fo=.2)
        p.line(f"M{x} {y}l6-5", 1.4)
    p.dim_v(-176, -160, 140)
    p.node(85, -40, 3)
    p.label(150, -150, 2, 56)


@motif("biotecnologia", "Microscópio, dupla hélice e células")
def biotec(p):
    # microscópio
    def rrect(cx, cy, w, h, ang):
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux
        pts = [(cx + ux * w / 2 * sx + vx * h / 2 * sy, cy + uy * w / 2 * sx + vy * h / 2 * sy) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"
    p.raw('<g transform="translate(-110 6)">')
    p.shape("M-80 146h140v16h-140Z", 1.8, .2)
    p.hatch("M-80 146h140v16h-140Z", 45, 6, .8, .4)
    p.shape("M30 146C46 84 48 10 14 -44l-16 12C26 18 26 84 14 146Z", 2, .14)
    p.shape("M-96 54h112v10h-112Z", 1.8, .3)
    p.shape("M-70 46h48v8h-48Z", 1.2, .5)
    p.shape(rrect(-44, -56, 30, 120, -24), 2, .18)
    p.shape(rrect(-72, -122, 22, 34, -24), 1.8, .3)
    p.shape(rrect(-20, -1, 16, 30, -24), 1.8, .35)
    p.line(f"M-14 -34L4 -42", 2.2)
    p.circle(26, 20, 15, 1.8, fo=.25)
    p.circle(26, 20, 6, 1.2)
    p.line("M-30 70V146M-50 70V146", 1, .5, dash="3 4")
    p.raw('</g>')
    # dupla hélice
    pts1, pts2, rungs = [], [], ""
    for i in range(61):
        y = -160 + i * 5.2
        x1 = 70 + 34 * math.sin(i / 6)
        x2 = 70 - 34 * math.sin(i / 6)
        pts1.append((x1, y)); pts2.append((x2, y))
        if i % 4 == 0:
            rungs += f"M{f(x1)} {f(y)}L{f(x2)} {f(y)}"
    p.line("M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts1), 2.4)
    p.line("M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts2), 2.4, .6)
    p.line(rungs, 1.2, .6)
    # células
    for (x, y, r) in ((180, -90, 40), (190, 40, 30), (150, 120, 22)):
        p.circle(x, y, r, 2, fo=.12)
        p.circle(x + r * .2, y - r * .1, r * .36, 1.6, fo=.3)
        p.dot(x - r * .4, y + r * .3, 2.4, .8)
        p.dot(x - r * .1, y + r * .5, 1.8, .7)
    p.line("M108 -60L140 -80M106 60L160 40", 1, .45, dash="3 4")
    p.dim_v(-214, -160, 150)
    p.node(70, -160, 3)
    p.sparkle(220, -150, 7)


@motif("ciencia-dados", "Dispersão com regressão, histograma e rede")
def dados(p):
    # eixos
    p.line("M-200 120V-150M-200 120H120", 2)
    p.line("M-206 -140l6-10 6 10M110 114l10 6-10 6", 1.6)
    p.line("".join(f"M-200 {y}h320" for y in range(-110, 120, 40)), .8, .25)
    # pontos
    rnd = p.rnd
    for i in range(46):
        x = -180 + i * 6.4 + rnd.uniform(-8, 8)
        y = 90 - (x + 180) * .62 + rnd.gauss(0, 18)
        p.dot(x, y, 3.2, .85)
    p.line("M-196 104L112 -96", 2.6)
    p.fill("M-196 74L112 -126L112 -66L-196 134Z", .08)
    p.line("M-196 74L112 -126M-196 134L112 -66", 1, .45, dash="4 4")
    # histograma lateral
    for k, h in enumerate((16, 34, 62, 88, 70, 42, 20)):
        p.shape(f"M128 {-110 + k * 30}h{h}v26h-{h}Z", 1.4, .25)
    # rede neural pequena
    layers = [(-170, [-150, -126]), (-130, [-162, -138, -114]), (-90, [-138])]
    for (x, ys), (x2, ys2) in zip(layers, layers[1:]):
        p.line("".join(f"M{x} {y}L{x2} {y2}" for y in ys for y2 in ys2), .9, .5)
    for x, ys in layers:
        for y in ys:
            p.circle(x, y, 6, 1.6, fo=.4)
    p.dim_h(-200, 112, 150)
    p.node(-42, 4, 3)
    p.label(150, 120, 2, 60)


@motif("ciencias-biologicas-bacharelado", "Folha com nervuras, célula e lupa")
def bio_bach(p):
    # folha grande
    leaf = "M-170 150C-170 40-100-90 40-160C40-40-20 90-170 150Z"
    p.shape(leaf, 2.4, .14)
    p.line("M-170 150C-110 50-40-60 40-160", 2)
    veins = ""
    for t in (.2, .32, .44, .56, .68, .8):
        x = -170 + 210 * t
        y = 150 - 310 * t
        veins += f"M{f(x)} {f(y + 10)}q{f(-40 + t * 10)} {f(-10)} {f(-60 + t * 30)} {f(-50 + t * 20)}M{f(x)} {f(y + 10)}q{f(30)} {f(20)} {f(50)} {f(10 + t * 10)}"
    p.line(veins, 1.2, .7)
    p.hatch(leaf, 70, 7, .7, .2)
    # célula vegetal ampliada
    p.shape("M70 -120h150v110h-150Z", 2, .1)
    p.shape("M84 -106h122v82h-122Z", 1.2, .08, .6)
    p.circle(170, -66, 20, 1.8, fo=.3)
    p.circle(174, -70, 6, 1.2, fo=.5)
    for (x, y) in ((104, -90), (118, -48), (140, -94), (100, -40)):
        p.raw(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="{p.a}" fill-opacity=".35" stroke="{p.a}" stroke-width="2.2"/>')
    # lupa ligando folha e célula
    p.circle(10, -20, 44, 2.4, fo=.08)
    p.circle(10, -20, 36, 1, .5)
    p.line("M42 12l40 40", 5)
    p.line("M54 -38L70 -60M54 2L70 -10", 1, .45, dash="3 4")
    p.dim_h(70, 220, 16, tick=4)
    p.node(10, -20, 3)
    p.label(90, 80, 3, 70)


@motif("ciencias-biologicas-licenciatura", "Livro aberto com dupla hélice e folha")
def bio_lic(p):
    # livro aberto em perspectiva
    p.shape("M-200 120L-190 -40C-130 -60-60 -50 0 -20C60 -50 130 -60 190 -40L200 120C130 100 60 106 0 130C-60 106 -130 100 -200 120Z", 2.4, .12)
    p.line("M0 -20V130", 2)
    p.line("M-206 132C-130 112-60 118 0 142C60 118 130 112 206 132", 1.4, .6)
    p.text_lines(-170, -8, [120, 100, 130, 90, 120, 70], 18, 1.6, .5)
    # página direita: hélice
    for i in range(3):
        pass
    pts1, pts2, rungs = [], [], ""
    for i in range(41):
        x = 30 + i * 3.8
        y1 = 40 + 26 * math.sin(i / 4.2)
        y2 = 40 - 26 * math.sin(i / 4.2)
        pts1.append((x, y1 - x * .12)); pts2.append((x, y2 - x * .12))
        if i % 3 == 0:
            rungs += f"M{f(x)} {f(y1 - x * .12)}L{f(x)} {f(y2 - x * .12)}"
    p.line("M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts1), 2.2)
    p.line("M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts2), 2.2, .6)
    p.line(rungs, 1.1, .55)
    # folha saindo do livro
    leaf = "M-30 -40C-60 -100-20 -160 60 -170C70 -110 30 -60 -30 -40Z"
    p.shape(leaf, 2.2, .2)
    p.line("M-30 -40C0 -90 30 -130 60 -170M-8 -78l-20-6M8 -102l-16-12M18 -96l22-2M30 -122l22-6", 1.2, .7)
    # marcador
    p.shape("M150 -52v70l-12-10-12 10v-74Z", 1.6, .3)
    p.dim_h(-200, 0, 160)
    p.node(60, -170, 3)
    p.sparkle(-150, -120, 8)
