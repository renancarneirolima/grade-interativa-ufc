"""Motivos — lote C: ciências exatas, da terra e agrárias."""
import math
from kit import f

M = {}
def motif(name, title, frame="circle"):
    def deco(fn):
        M[name] = (fn, title, frame)
        return fn
    return deco

def poly(pts):
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts)


@motif("estatistica", "Curva normal sobre histograma e diagrama de caixa", "rect")
def estatistica(p):
    p.line("M-220 110H220M-200 120V-150", 2)
    p.line("".join(f"M{x} 110v8" for x in range(-180, 221, 40)), 1.4, .7)
    sig = 62
    bars = []
    for k in range(-5, 6):
        x = k * 34
        h = 220 * math.exp(-(x / sig) ** 2 / 2) * (.9 + .2 * p.rnd.random())
        p.shape(f"M{x - 15} 110h30v-{f(h)}h-30Z", 1.4, .18)
    curve = [(x, 110 - 226 * math.exp(-(x / sig) ** 2 / 2)) for x in range(-210, 211, 6)]
    p.line(poly(curve), 2.8)
    p.fill(poly(curve) + "L210 110L-210 110Z", .06)
    for k in (-1, 1):
        p.line(f"M{k * sig} 110V{f(110 - 226 * math.exp(-.5))}", 1.2, .7, dash="4 4")
    p.line("M0 110V-124", 1.4, .8, dash="6 4")
    # diagrama de caixa
    p.line("M-160 -150H160M-160 -160v20M160 -160v20", 1.6, .8)
    p.shape("M-60 -164h120v28h-120Z", 2, .25)
    p.line("M8 -164v28", 2.4)
    p.dot(196, -150, 4)
    p.dot(-190, -150, 3)
    p.dim_h(-sig, sig, 140, tick=5)
    p.node(0, -116, 3)
    p.label(120, -110, 3, 60)


@motif("fisica-bacharelado", "Prisma decompondo a luz")
def fisica_b(p):
    prism = "M-20 -130L80 60H-120Z"
    p.shape(prism, 2.6, .14)
    p.hatch(prism, 60, 8, .7, .22)
    p.line("M-235 -10L-58 -20", 3.4)
    p.line("M-235 -14L-58 -24M-235 -6L-58 -16", 1, .45)
    # leque espectral
    for k in range(7):
        y = -60 + k * 22
        op = .45 + k * .08
        p.line(f"M38 -6L235 {y}", 2.2 - k * .1, op)
    p.fill("M38 -6L235 -66L235 80Z", .1)
    # trajetória interna
    p.line("M-58 -20L38 -6", 2, .8)
    # normal e ângulos
    p.line("M-74 -70L-42 30", 1, .5, dash="4 4")
    p.line("M-100 -28a30 30 0 0 1 24 -22", 1.2, .7)
    # banco óptico
    p.line("M-230 150H230", 2)
    p.line("".join(f"M{x} 150v10" for x in range(-220, 231, 20)), 1, .6)
    for x in (-180, 150):
        p.shape(f"M{x - 6} 104h12v46h-12Z", 1.6, .25)
    p.shape("M-200 -30h30v40h-30Z", 1.6, .3)
    p.dim_h(-120, 80, 90)
    p.node(-58, -20, 3)
    p.node(38, -6, 3)


@motif("fisica-licenciatura", "Pêndulo, transferidor e átomo")
def fisica_l(p):
    # suporte
    p.shape("M-160 -160h200v12h-200Z", 1.8, .25)
    p.hatch("M-160 -172h200v12h-200Z", 45, 6, .8, .5)
    # transferidor
    p.line("M-160 -148A100 100 0 0 0 40 -148", 1.6, .8)
    for k in range(0, 19):
        a = math.radians(k * 10)
        r0, r1 = 92, 100 if k % 3 else 84
        p.line(f"M{f(-60 + r0 * math.cos(a))} {f(-148 + r0 * math.sin(a))}L{f(-60 + r1 * math.cos(a))} {f(-148 + r1 * math.sin(a))}", 1, .7)
    # pêndulo e trajetória
    for ang, o in ((-28, .35), (0, .45), (24, 1)):
        a = math.radians(90 + ang)
        bx, by = -60 + 230 * math.cos(a), -148 + 230 * math.sin(a)
        p.line(f"M-60 -148L{f(bx)} {f(by)}", 1.6 if o == 1 else 1, o, dash=None if o == 1 else "4 5")
        p.circle(bx, by, 20 if o == 1 else 16, 2 if o == 1 else 1.2, o, fo=.25 if o == 1 else 0)
    p.line(f"M{f(-60 + 230 * math.cos(math.radians(118)))} {f(-148 + 230 * math.sin(math.radians(118)))}A230 230 0 0 0 {f(-60 + 230 * math.cos(math.radians(66)))} {f(-148 + 230 * math.sin(math.radians(66)))}", 1.2, .6, dash="2 5")
    p.line("M-60 -148a40 40 0 0 0 16 36", 1.4)
    # átomo
    for rot in (0, 60, 120):
        p.raw(f'<ellipse cx="150" cy="-40" rx="66" ry="22" transform="rotate({rot} 150 -40)" stroke="{p.a}" stroke-width="3.2" fill="none"/>')
    p.circle(150, -40, 10, 2, fo=.5)
    for rot in (20, 140, 260):
        a = math.radians(rot)
        p.dot(150 + 66 * math.cos(a) * math.cos(math.radians(rot / 3)), -40 + 22 * math.sin(a), 4)
    p.dim_v(214, 30, 120)
    p.node(-60, -148, 3)
    p.label(110, 80, 3, 70)


@motif("geografia-bacharelado", "Curvas de nível e rosa dos ventos", "rect")
def geo_b(p):
    rnd = p.rnd
    for k in range(9):
        r = 22 + k * 20
        pts = []
        for i in range(73):
            a = 2 * math.pi * i / 72
            wob = 1 + .16 * math.sin(3 * a + k * .3) + .08 * math.sin(5 * a + 1)
            pts.append((-40 + r * 1.35 * wob * math.cos(a), -10 + r * wob * math.sin(a)))
        p.line(poly(pts) + "Z", 2 if k % 4 == 0 else 1.1, .95 if k % 4 == 0 else .6)
    p.dot(-40, -10, 4)
    p.line("M-52 -10l12-20 12 20", 1.6)
    # rio
    p.line("M-235 150C-160 110-140 60-90 70S0 120 40 80 120 20 160 40", 2.6, .9)
    p.line("M-235 156C-160 116-140 66-90 76S0 126 40 86 120 26 160 46", 1, .45)
    # rosa dos ventos
    x, y = 170, -100
    p.circle(x, y, 44, 1.4, .7)
    p.circle(x, y, 34, 1, .45, dash="2 3")
    for a, l in ((0, 58), (90, 58), (180, 58), (270, 58), (45, 34), (135, 34), (225, 34), (315, 34)):
        r = math.radians(a - 90)
        tx, ty = x + l * math.cos(r), y + l * math.sin(r)
        lx, ly = x + 8 * math.cos(r + math.pi / 2), y + 8 * math.sin(r + math.pi / 2)
        rx, ry = x + 8 * math.cos(r - math.pi / 2), y + 8 * math.sin(r - math.pi / 2)
        p.shape(f"M{f(lx)} {f(ly)}L{f(tx)} {f(ty)}L{f(rx)} {f(ry)}Z", 1.4, .35 if a % 90 == 0 else .15)
    p.line(f"M{x - 5} {y - 70}l5-8 5 8", 1.6)
    # escala gráfica
    p.shape("M100 150h40v6h-40ZM180 150h40v6h-40Z", 1.2, .6)
    p.line("M100 150h120v6h-120Z", 1.2, .9)
    p.node(-40, -10, 2.6)


@motif("geografia-licenciatura", "Mapa dobrado com rota e bússola")
def geo_l(p):
    panels = [(-210, -110, -80, -130, -70, 120, -200, 140), (-80, -130, 50, -110, 60, 140, -70, 120), (50, -110, 180, -130, 190, 120, 60, 140)]
    for i, (x1, y1, x2, y2, x3, y3, x4, y4) in enumerate(panels):
        d = f"M{x1} {y1}L{x2} {y2}L{x3} {y3}L{x4} {y4}Z"
        p.shape(d, 2, .1 + .06 * (i % 2))
        if i % 2:
            p.hatch(d, 100, 10, .6, .15)
    # costa e relevo
    p.line("M-206 20C-170 0-150 40-110 30S-60-20-20 0 30 60 80 40 150-10 186 10", 1.6, .7)
    p.line("M-120 -70c10-14 24-14 30 0M-40 -84c8-10 18-10 24 0M100 -70c10-14 24-14 30 0", 1.4, .7)
    # rota
    p.line("M-170 90C-120 60-110 -20-40 -10S40 80 100 40 150 -40 150 -80", 2.6, 1, dash="8 6")
    for (x, y) in ((-170, 90), (-40, -10), (100, 40)):
        p.circle(x, y, 6, 2, fo=.4)
    p.shape("M150 -118c-14 0-22 10-22 20 0 14 22 36 22 36s22-22 22-36c0-10-8-20-22-20Z", 2, .3)
    p.circle(150, -98, 6, 1.6)
    # bússola
    p.circle(-170, -150, 26, 2, fo=.15)
    p.shape("M-170 -172l6 22h-12Z", 1.2, .6)
    p.shape("M-170 -128l6-22h-12Z", 1.2, .2)
    p.dim_h(-200, 190, 162)
    p.node(-40, -10, 3)


@motif("matematica-bacharelado", "Gráfico de função com área integrada e círculo trigonométrico")
def mat_b(p):
    p.line("M-220 100H180M-200 130V-160", 2)
    p.line("M172 94l10 6-10 6M-206 -150l6-10 6 10", 1.6)
    pts = [(x, 100 - (60 + 50 * math.sin((x + 200) / 60) + (x + 200) * .18)) for x in range(-200, 171, 4)]
    p.line(poly(pts), 2.8)
    area = [pt for pt in pts if -120 <= pt[0] <= 60]
    p.fill(poly(area) + f"L60 100L-120 100Z", .2)
    p.hatch(poly(area) + "L60 100L-120 100Z", 60, 7, .8, .4)
    p.line("M-120 100V" + f(area[0][1]) + "M60 100V" + f(area[-1][1]), 1.4, .8, dash="4 4")
    # retângulos de Riemann
    for x in range(-120, 60, 30):
        y = 100 - (60 + 50 * math.sin((x + 200) / 60) + (x + 200) * .18)
        p.line(f"M{x} 100V{f(y)}H{x + 30}V100", 1, .45)
    # tangente
    x0 = -150
    y0 = 100 - (60 + 50 * math.sin((x0 + 200) / 60) + (x0 + 200) * .18)
    slope = -(50 / 60 * math.cos((x0 + 200) / 60) + .18)
    p.line(f"M{x0 - 50} {f(y0 - slope * 50)}L{x0 + 60} {f(y0 + slope * 60)}", 1.4, .8)
    p.dot(x0, y0, 4)
    # círculo trigonométrico
    cx, cy, r = 150, -100, 56
    p.circle(cx, cy, r, 2)
    p.line(f"M{cx - r - 10} {cy}h{2 * r + 20}M{cx} {cy - r - 10}v{2 * r + 20}", 1, .6)
    a = math.radians(-40)
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    p.line(f"M{cx} {cy}L{f(px)} {f(py)}V{cy}", 1.8)
    p.line(f"M{cx + 18} {cy}A18 18 0 0 0 {f(cx + 18 * math.cos(a))} {f(cy + 18 * math.sin(a))}", 1.4)
    p.dot(px, py, 4)
    p.dim_h(-120, 60, 124)
    p.node(-30, 100, 3)


@motif("matematica-licenciatura", "Teorema de Pitágoras com compasso e esquadro", "rect")
def mat_l(p):
    A, B, C = (-60, 60), (60, 60), (-60, -30)
    # triângulo retângulo com quadrados
    p.shape(f"M{A[0]} {A[1]}L{B[0]} {B[1]}L{C[0]} {C[1]}Z", 2.6, .25)
    p.shape("M-60 60h120v120h-120Z".replace("v120", "v100").replace("h-120Z", "h-120Z"), 2, .1)
    p.shape("M-60 60h-90v-90h90Z", 2, .1)
    p.hatch("M-60 60h-90v-90h90Z", 45, 8, .8, .35)
    dx, dy = B[0] - C[0], B[1] - C[1]
    p.shape(f"M{C[0]} {C[1]}L{B[0]} {B[1]}L{B[0] + dy} {B[1] - dx}L{C[0] + dy} {C[1] - dx}Z", 2, .14)
    p.hatch(f"M{C[0]} {C[1]}L{B[0]} {B[1]}L{B[0] + dy} {B[1] - dx}L{C[0] + dy} {C[1] - dx}Z", 120, 9, .8, .3)
    p.line("M-60 46h14v14", 1.4)
    p.hatch("M-60 60h120v100h-120Z", 0, 10, .6, .3)
    # compasso
    p.raw('<g transform="translate(170 -40)">')
    p.circle(0, -120, 8, 2, fo=.3)
    p.shape("M-4 -112L-40 40l6 2L2 -110Z", 1.8, .25)
    p.shape("M4 -112L40 40l-6 2L-2 -110Z", 1.8, .25)
    p.line("M-36 40l-4 14M36 40l2 14", 2)
    p.line("M-26 0H26", 1.4, .8)
    p.line("M-40 54A40 40 0 0 0 38 54", 1.2, .6, dash="3 4")
    p.raw('</g>')
    # esquadro
    p.shape("M-220 150L-130 150L-220 60Z", 2, .15)
    p.shape("M-206 136L-160 136L-206 90Z", 1.2, .05, .7)
    p.line("".join(f"M{-220 + k * 10} 150v-6" for k in range(1, 9)), 1, .7)
    p.label(-60, -170, 2, 60)
    p.node(-60, 60, 3)


@motif("quimica-bacharelado", "Espectro com picos e suporte de tubos de ensaio")
def quim_b(p):
    # espectro
    p.shape("M-220 -150h260v170h-260Z", 1.4, .06, .6)
    p.line("".join(f"M{x} -150v170" for x in range(-196, 40, 26)), .7, .25)
    peaks = [(-160, 40, 6), (-110, 120, 5), (-80, 70, 4), (-30, 150, 4), (0, 90, 6)]
    pts = []
    for x in range(-220, 41, 2):
        y = 20 - sum(h * math.exp(-((x - c) / w) ** 2) for c, h, w in peaks)
        pts.append((x, y))
    p.line(poly(pts), 2.6)
    p.fill(poly(pts) + "L40 20L-220 20Z", .14)
    for c, h, w in peaks[1::2]:
        p.line(f"M{c} {20 - h - 8}v-10", 1.2, .7)
    # suporte e tubos
    p.shape("M70 40h160v12h-160ZM70 140h160v12h-160Z", 1.8, .2)
    p.line("M80 52v88M220 52v88", 2)
    for i, lvl in enumerate((60, 40, 75, 52)):
        x = 96 + i * 34
        tube = f"M{x} -90v190a12 12 0 0 0 24 0V-90"
        p.line(tube, 2)
        p.fill(f"M{x} {100 - lvl}h24v{lvl}a12 12 0 0 1-24 0Z", .35 + i * .06)
        p.line(f"M{x - 4} -90h32", 2)
        p.wave(x, x + 24, 100 - lvl, 2, 12, 0, 1, .8, steps=12)
    p.dim_h(-160, -30, 46, tick=4)
    p.node(-30, -130, 3)
    p.label(-220, 80, 3, 70)


@motif("quimica-licenciatura", "Anel benzênico, molécula e balão volumétrico")
def quim_l(p):
    cx, cy, r = -120, -40, 62
    hexa = [(cx + r * math.cos(math.radians(30 + 60 * k)), cy + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    p.shape(poly(hexa) + "Z", 2.6, .12)
    p.circle(cx, cy, r * .58, 1.8, .8)
    for (x, y) in hexa:
        ox, oy = cx + (x - cx) * 1.5, cy + (y - cy) * 1.5
        p.line(f"M{f(x)} {f(y)}L{f(ox)} {f(oy)}", 1.6, .8)
        p.circle(ox, oy, 7, 1.6, fo=.3)
    # seta de reação
    p.line("M-24 -40H44M34 -48l10 8-10 8", 2.2)
    p.line("M-10 -54h40", 1.2, .6)
    # balão volumétrico
    p.shape("M110 -170h28v96c34 12 54 40 54 74 0 46-36 76-68 76s-68-30-68-76c0-34 20-62 54-74Z", 2.4, .1)
    p.fill("M66 20c6 34 32 52 58 52s52-18 58-52Z", .35)
    p.line("M104 -170h40M110 -120h28", 1.8)
    p.wave(66, 182, 20, 3, 30, 0, 1.4, .8)
    for (x, y, rr) in ((110, 40, 5), (138, 52, 4), (120, -10, 3)):
        p.circle(x, y, rr, 1.2, .8)
    # molécula 3D
    atoms = [(-60, 110, 14), (-16, 84, 10), (-16, 136, 10), (-104, 84, 10), (-104, 136, 10)]
    p.line("".join(f"M-60 110L{x} {y}" for x, y, _ in atoms[1:]), 2)
    for x, y, rr in atoms:
        p.circle(x, y, rr, 1.8, fo=.35)
    p.dim_v(214, -170, 150)
    p.node(124, -74, 3)


@motif("agronomia", "Plântula, perfil do solo e linhas de cultivo", "rect")
def agronomia(p):
    # linhas de cultivo em perspectiva
    for k in range(-5, 6):
        p.line(f"M{k * 14} -40L{k * 58} 40", 1.2, .5)
    p.line("M-235 -40H235", 2)
    # horizontes do solo
    for i, (y0, y1, ang) in enumerate(((40, 80, 30), (80, 124, 120), (124, 170, 60))):
        d = f"M-235 {y0}H235V{y1}H-235Z"
        p.shape(d, 1.4, .08 + i * .05)
        p.hatch(d, ang, 7 + i, .7, .3)
    for (x, y, r) in ((-150, 140, 8), (60, 150, 10), (180, 100, 7), (-60, 104, 5)):
        p.circle(x, y, r, 1.4, fo=.3)
    # plântula com raízes
    p.line("M0 40V-110", 2.6)
    p.shape("M0 -60C-50 -70-80 -110-80 -150C-40 -150-6 -120 0 -60Z", 2.2, .25)
    p.shape("M0 -90C40 -96 70 -130 70 -170C30 -166 2 -140 0 -90Z", 2.2, .25)
    p.line("M0 -60C-30 -90-50 -120-72 -144M0 -90C20 -120 40 -146 62 -164", 1, .6)
    p.line("M0 40C-6 70-30 90-50 110M0 40C10 74 40 90 54 120M0 60C-2 90 4 120 0 150M-20 74l-20 6M22 76l18 10", 1.4, .8)
    # sol e chuva
    p.circle(170, -140, 22, 1.8, fo=.2)
    p.line("M-200 -150l-8 16M-180 -150l-8 16M-160 -150l-8 16M-190 -120l-8 16M-170 -120l-8 16", 1.4, .7)
    p.dim_v(214, -40, 170)
    p.node(0, -110, 3)


@motif("economia-ecologica", "Ciclo de recursos com gráfico e folha")
def eco_eco(p):
    r = 130
    for k in range(3):
        a0 = math.radians(-80 + k * 120)
        a1 = math.radians(20 + k * 120)
        x0, y0 = r * math.cos(a0), r * math.sin(a0)
        x1, y1 = r * math.cos(a1), r * math.sin(a1)
        p.line(f"M{f(x0)} {f(y0)}A{r} {r} 0 0 1 {f(x1)} {f(y1)}", 3)
        ah = math.radians(20 + k * 120)
        tx, ty = -math.sin(ah), math.cos(ah)
        p.line(f"M{f(x1 - tx * 14 + math.cos(ah) * 8)} {f(y1 - ty * 14 + math.sin(ah) * 8)}L{f(x1)} {f(y1)}L{f(x1 - tx * 14 - math.cos(ah) * 8)} {f(y1 - ty * 14 - math.sin(ah) * 8)}", 3)
    p.circle(0, 0, r + 14, 1, .35, dash="2 5")
    # barras
    p.line("M-70 60H70", 1.6)
    for i, h in enumerate((40, 64, 52, 90)):
        p.shape(f"M{-60 + i * 32} 60h22v-{h}h-22Z", 1.8, .25)
    p.line("M-56 0L-20 -20 14 -8 50 -48", 1.6, .8)
    for (x, y) in ((-56, 0), (-20, -20), (14, -8), (50, -48)):
        p.dot(x, y, 3.5)
    # nós do ciclo
    icons = [(-80, "leaf"), (40, "coin"), (160, "drop")]
    for ang, kind in icons:
        a = math.radians(ang)
        x, y = r * math.cos(a), r * math.sin(a)
        p.circle(x, y, 24, 2, fo=.3)
        if kind == "leaf":
            p.line(f"M{f(x - 10)} {f(y + 10)}C{f(x - 10)} {f(y - 6)} {f(x + 2)} {f(y - 12)} {f(x + 12)} {f(y - 12)}C{f(x + 12)} {f(y + 2)} {f(x + 2)} {f(y + 10)} {f(x - 10)} {f(y + 10)}Z", 1.8)
        elif kind == "coin":
            p.circle(x, y, 12, 1.8)
            p.line(f"M{f(x)} {f(y - 7)}v14", 1.8)
        else:
            p.line(f"M{f(x)} {f(y - 13)}c6 8 11 13 11 18a11 11 0 0 1-22 0c0-5 5-10 11-18Z", 1.8)
    p.label(150, -160, 2, 60)
    p.node(0, -r, 3)


@motif("pesca", "Peixe, rede e barco de pesca")
def pesca(p):
    # ondas
    for i, y in enumerate((-60, -46)):
        p.wave(-235, 235, y, 4, 40, i, 1.6 - i * .4, .8 - i * .3)
    # barco
    p.shape("M-210 -66h120l-16 26h-88Z", 2.2, .2)
    p.line("M-160 -66V-150M-160 -150L-110 -80H-160M-160 -140l-40 70", 2)
    p.line("M-110 -80L40 30", 1.2, .7, dash="5 4")
    # rede
    net = "M20 20L180 0L200 150L0 160Z"
    p.shape(net, 1.8, .06)
    grid = ""
    for t in [k / 8 for k in range(1, 8)]:
        grid += f"M{f(20 + 160 * t)} {f(20 - 20 * t)}L{f(0 + 200 * t)} {f(160 - 10 * t)}"
        grid += f"M{f(20 - 20 * t)} {f(20 + 140 * t)}L{f(180 + 20 * t)} {f(0 + 150 * t)}"
    p.line(grid, .9, .5)
    for k in range(5):
        p.circle(20 + k * 40, 16 - k * 4, 5, 1.4, fo=.4)
    # peixe
    p.raw('<g transform="translate(-60 80)">')
    fish = "M-110 0C-70-46 40-48 90-6C40 40-70 40-110 0Z"
    p.shape(fish, 2.6, .18)
    p.shape("M90 -6L140 -40L128 -4L140 34Z", 2.2, .22)
    p.shape("M-20 -36L10 -64L30 -40Z", 1.8, .25)
    p.line("M-56 -26c10 14 10 36 0 52", 1.8)
    p.circle(-82, -6, 5, 1.6, fo=.6)
    p.hatch(fish, 60, 9, .7, .25)
    p.line("M-40 -14c16 6 50 6 80 0M-40 12c16-6 50-6 80 0", 1, .6)
    p.raw('</g>')
    for (x, y, rr) in ((-140, 20, 4), (-150, 0, 3), (-136, -14, 2.5)):
        p.circle(x, y, rr, 1.2, .8)
    p.dim_h(-170, 80, 150)
    p.node(-160, -150, 3)


@motif("zootecnia", "Bovino em vista técnica com cocho")
def zootecnia(p):
    cow = ("M-150 -30C-140 -70-90 -80-30 -76S90 -80 130 -80C146 -82 156 -86 166 -92"
           "L186 -92C196 -86 204 -74 210 -58L226 -22C230 -12 226 -2 216 0L196 2C186 2 180 -6 174 -14"
           "L160 10C150 40 150 60 150 100H134L128 30"
           "C100 40 40 44 0 40L-10 100H-26L-34 32C-60 30-90 26-110 10L-120 100H-136L-140 0C-150 -10-152 -20-150 -30Z")
    p.shape(cow, 2.6, .14)
    p.hatch(cow, 120, 9, .7, .2)
    p.line("M-150 -30c-14 20-14 50-6 70l-6 16", 1.8)
    p.line("M172 -92c-6-10-16-14-26-12M184 -92c4-12 14-16 24-14", 2.2)
    p.shape("M168 -80l-24 8 6 8 22-4Z", 1.6, .3)
    p.circle(192, -62, 3.6, 1.4, fo=.7)
    p.shape("M206 -20c8-2 18 0 20 8-2 6-10 10-18 8Z", 1.4, .3)
    p.line("M150 0c6 18 6 30 2 44M128 30c10 6 22 6 30 0", 1, .5)
    # manchas
    for d in ("M-60 -60c20-10 40 0 40 20s-20 26-40 16-20-28 0-36Z", "M40 -50c16-8 34 4 30 22s-28 18-38 6-6-22 8-28Z"):
        p.shape(d, 1.4, .3)
    # medidas
    p.dim_h(-150, 226, 140)
    p.dim_v(-196, -76, 100)
    # pasto e cocho
    p.line("M-235 104H235", 1.6, .8)
    for x in range(-220, 231, 18):
        p.line(f"M{x} 104l-4-10M{x + 4} 104l2-12M{x + 8} 104l6-8", 1, .55)
    p.shape("M130 112h90l-10 30h-70Z", 1.8, .2)
    p.line("M140 112c10-10 20-10 30 0s20 10 30 0", 1.2, .7)
    p.node(130, -80, 3)
