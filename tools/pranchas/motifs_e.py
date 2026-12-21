"""Motivos — lote E: artes, filosofia e negócios."""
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

def figure(p, joints, w=6):
    """Manequim articulado de desenho: segmentos afunilados e juntas esféricas."""
    J = joints
    def seg(a, b, wa, wb, fo=.2):
        (x1, y1), (x2, y2) = J[a], J[b]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        pts = [(x1 + nx * wa, y1 + ny * wa), (x2 + nx * wb, y2 + ny * wb), (x2 - nx * wb, y2 - ny * wb), (x1 - nx * wa, y1 - ny * wa)]
        p.shape("M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z", 1.5, fo)
    # tronco: peito e quadril
    (nx_, ny_), (hx_, hy_) = J["neck"], J["hip"]
    dx, dy = hx_ - nx_, hy_ - ny_
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    chest = [(nx_ + px * 17, ny_ + py * 17), (nx_ + ux * L * .55 + px * 11, ny_ + uy * L * .55 + py * 11),
             (nx_ + ux * L * .55 - px * 11, ny_ + uy * L * .55 - py * 11), (nx_ - px * 17, ny_ - py * 17)]
    p.shape("M" + "L".join(f"{f(x)} {f(y)}" for x, y in chest) + "Z", 1.6, .22)
    pelvis = [(nx_ + ux * L * .7 + px * 10, ny_ + uy * L * .7 + py * 10), (hx_ + px * 14, hy_ + py * 14),
              (hx_ - px * 14, hy_ - py * 14), (nx_ + ux * L * .7 - px * 10, ny_ + uy * L * .7 - py * 10)]
    p.shape("M" + "L".join(f"{f(x)} {f(y)}" for x, y in pelvis) + "Z", 1.6, .22)
    for a, b, wa, wb in (("neck", "le", 6, 5), ("le", "lh", 5, 3.5), ("neck", "re", 6, 5), ("re", "rh", 5, 3.5),
                         ("hip", "lk", 8.5, 6), ("lk", "lf", 6, 4), ("hip", "rk", 8.5, 6), ("rk", "rf", 6, 4)):
        seg(a, b, wa, wb)
    hx, hy = J["head"]
    p.raw(f'<ellipse cx="{f(hx)}" cy="{f(hy)}" rx="13" ry="16" transform="rotate({f(math.degrees(math.atan2(J["neck"][1] - hy, J["neck"][0] - hx)) - 90)} {f(hx)} {f(hy)})" fill="{p.a}" fill-opacity=".3" stroke="{p.a}" stroke-width="{f(2.2 * 1.8)}"/>')
    for k in ("le", "re", "lk", "rk", "neck", "hip"):
        p.circle(*J[k], 5.5, 1.4, fo=.45)
    p.line("".join(f"M{f(J[a][0])} {f(J[a][1])}L{f(J[b][0])} {f(J[b][1])}" for a, b in (("neck", "hip"), ("le", "lh"), ("re", "rh"), ("lk", "lf"), ("rk", "rf"))), .8, .35, dash="2 3")


@motif("cinema-audiovisual", "Câmera de cinema, película e claquete")
def cinema(p):
    # câmera
    p.shape("M-140 -30h150v90h-150Z", 2.4, .14)
    p.hatch("M-140 -30h150v90h-150Z", 45, 9, .7, .2)
    for (x, y, r) in ((-110, -80, 46), (-20, -80, 46)):
        p.circle(x, y, r, 2.2, fo=.1)
        p.circle(x, y, 12, 1.6, fo=.3)
        for k in range(5):
            a = 2 * math.pi * k / 5
            p.circle(x + 28 * math.cos(a), y + 28 * math.sin(a), 8, 1.4)
    p.shape("M10 -6l60-24v90l-60-24Z", 2.2, .2)
    p.shape("M70 -36h14v102h-14Z", 1.8, .3)
    p.line("M-80 60l-30 100M-80 60v100M-80 60l30 100", 2.2)
    p.circle(-80, 60, 6, 1.6, fo=.4)
    # cone de projeção
    p.fill("M84 -36L230 -110V140L84 66Z", .08)
    p.line("M84 -36L230 -110M84 66L230 140", 1, .5, dash="4 5")
    # película
    p.raw('<g transform="translate(160 20) rotate(-10)">')
    p.shape("M-40 -120h80v240h-80Z", 1.8, .1)
    for y in range(-110, 120, 20):
        p.shape(f"M-34 {y}h8v10h-8ZM26 {y}h8v10h-8Z", 1, .4)
    for y in (-100, -30, 40):
        p.shape(f"M-20 {y}h40v56h-40Z", 1.4, .2)
    p.raw('</g>')
    # claquete
    p.raw('<g transform="translate(-190 110) rotate(-6)">')
    p.shape("M-40 -10h80v50h-80Z", 1.8, .15)
    p.shape("M-40 -24l80-10 2 14-80 10Z", 1.8, .4)
    p.line("M-30 -22l8 10M-10 -25l8 10M10 -27l8 10", 1.6, .8)
    p.raw('</g>')
    p.node(-65, -80, 3)


@motif("danca-bacharelado", "Bailarina em arabesque com estudo de movimento")
def danca_b(p):
    J = {"head": (-12, -118), "neck": (-6, -96), "hip": (10, 6), "le": (-60, -130), "lh": (-110, -150),
         "re": (50, -110), "rh": (100, -120), "lk": (-2, 80), "lf": (-8, 158), "rk": (90, -10), "rf": (176, -36)}
    p.circle(10, 6, 170, 1.2, .4, dash="2 5")
    p.line("M-160 158H160", 1.4, .6)
    figure(p, J)
    # arcos de movimento
    p.line("M-120 -160A160 160 0 0 1 120 -150", 1.6, .7, dash="6 5")
    p.line("M190 -60A180 180 0 0 1 160 60", 1.6, .7, dash="6 5")
    p.center_mark(10, 6, 10)
    p.node(176, -36, 3)
    p.sparkle(-160, -60, 8)


@motif("design-moda", "Manequim, moldes e tesoura")
def moda(p):
    # manequim
    form = "M-60 -130C-40 -140 40 -140 60 -130C76 -90 60 -60 50 -30C70 0 80 40 76 60H-76C-80 40-70 0-50 -30C-60 -60-76 -90-60 -130Z"
    p.shape(form, 2.6, .14)
    p.line("M-60 -130C-30 -110 30 -110 60 -130M-50 -30H50M0 -128V60", 1.4, .6, dash="5 4")
    p.shape("M-12 -150h24v20h-24Z", 1.8, .3)
    p.line("M0 60V140M-40 150L0 140L40 150", 2.4)
    p.shape("M-50 -40h100v14h-100Z", 1.6, .35)
    # fita métrica
    p.line("M-76 60C-110 90-140 70-170 100S-200 150-230 140", 4, .5)
    p.line("".join(f"M{x} {f(70 + (x + 76) * -.4)}l0 0" for x in range(-160, -80, 10)), 1, .8)
    # moldes
    p.raw('<g transform="translate(150 -40) rotate(8)">')
    pat = "M-60 -90L40 -100C50 -60 60 0 70 80L-40 90C-30 20-50 -40-60 -90Z"
    p.shape(pat, 1.8, .08)
    p.line("M-50 -80L30 -88C40 -50 48 0 58 70L-30 78C-22 18-40 -40-50 -80Z", 1, .6, dash="6 4")
    p.line("M0 -60v120M-8 -48l8-12 8 12M-8 48l8 12 8-12", 1.4, .8)
    p.raw('</g>')
    # tesoura
    p.raw('<g transform="translate(-170 -120) rotate(30)">')
    p.circle(-14, 34, 12, 2)
    p.circle(14, 34, 12, 2)
    p.line("M-8 24L10 -50M8 24L-10 -50", 2.6)
    p.dot(0, 0, 3)
    p.raw('</g>')
    p.node(0, -30, 3)


@motif("gastronomia", "Prato em vista superior, colher e faca de chef")
def gastronomia(p):
    p.circle(-30, 0, 132, 2.4, fo=.08)
    p.circle(-30, 0, 100, 1.6, .7)
    p.circle(-30, 0, 140, 1, .35, dash="2 5")
    # comida
    p.shape("M-90 -10c10-30 50-40 70-20 30-10 50 20 34 40-10 30-50 30-70 18-20 8-44-8-34-38Z", 2, .22)
    for (x, y, rot) in ((-60, -20, 20), (-20, -36, -30), (10, 10, 60), (-50, 30, -10)):
        p.raw(f'<g transform="translate({x} {y}) rotate({rot})">')
        p.shape("M-16 0C-8 -10 8 -10 16 0C8 10 -8 10 -16 0Z", 1.6, .4)
        p.line("M-14 0H14", 1, .6)
        p.raw('</g>')
    for (x, y) in ((-6, 50), (24, -14), (-86, 10), (-30, -50)):
        p.dot(x, y, 4, .8)
    # colher
    p.raw('<g transform="translate(150 -10) rotate(-12)">')
    p.raw(f'<ellipse cx="0" cy="-110" rx="24" ry="36" fill="{p.a}" fill-opacity=".14" stroke="{p.a}" stroke-width="4"/>')
    p.shape("M-5 -74h10l4 220h-18Z", 2, .2)
    p.raw('</g>')
    # faca
    p.raw('<g transform="translate(205 0) rotate(-6)">')
    p.shape("M-6 -160C20 -120 20 -40 12 0H-10Z", 2, .16)
    p.hatch("M-6 -160C20 -120 20 -40 12 0H-10Z", 70, 6, .7, .3)
    p.shape("M-12 0h26v90h-26Z", 2, .3)
    p.dot(1, 30, 2.6)
    p.dot(1, 60, 2.6)
    p.raw('</g>')
    p.dim_h(-162, 102, 158)
    p.node(-30, 0, 3)


@motif("jornalismo", "Jornal dobrado e microfone")
def jornalismo(p):
    p.raw('<g transform="rotate(-6)">')
    p.shape("M-210 -150h250v290h-250Z", 2.4, .1)
    p.line("M-196 -120h222", 4)
    p.line("M-196 -100h222", 1, .6)
    p.shape("M-196 -88h120v80h-120Z", 1.8, .2)
    p.line("M-190 -14l40-40 30 26 20-18 30 32", 1.6, .8)
    p.circle(-110, -66, 8, 1.4, .8)
    p.text_lines(-64, -84, [90, 80, 90, 70, 90, 60, 84], 12, 1.6, .5)
    p.text_lines(-196, 8, [100, 90, 104, 80, 100, 96, 60, 100, 90], 13, 1.6, .5)
    p.text_lines(-80, 8, [106, 96, 110, 90, 106, 70, 100, 106, 80], 13, 1.6, .5)
    p.raw('</g>')
    # microfone
    p.raw('<g transform="translate(150 -20) rotate(14)">')
    p.shape("M-26 -120a26 26 0 0 1 52 0v60a26 26 0 0 1-52 0Z", 2.4, .14)
    p.line("".join(f"M-26 {y}h52" for y in range(-126, -56, 10)) + "M0 -146V-34", 1, .55)
    p.line("M-40 -84v24a40 40 0 0 0 80 0v-24M0 0v50M-30 50h60", 2.4)
    p.shape("M-30 -20h60v22h-60Z", 1.8, .35)
    p.raw('</g>')
    for k in range(3):
        p.line(f"M{214 + k * 10} {-130 - k * 8}a{30 + k * 14} {30 + k * 14} 0 0 1 0 {50 + k * 18}", 1.6, .8 - k * .2)
    p.node(150, -96, 3)


@motif("publicidade-propaganda", "Prancheta de layout, paleta e megafone", "rect")
def publicidade(p):
    p.raw('<g transform="rotate(-8 -40 0)">')
    p.shape("M-200 -140h260v200h-260Z", 2.4, .1)
    p.line("M-200 -110h260M-170 -140v200", 1, .45, dash="3 4")
    p.shape("M-150 -90l70 10-10 70-60 -20Z", 2, .3)
    p.hatch("M-150 -90l70 10-10 70-60 -20Z", 45, 6, .8, .5)
    p.text_lines(-60, -80, [90, 70, 100], 14, 2, .6)
    p.shape("M-60 -20h100v30h-100Z", 1.8, .25)
    p.circle(20, 34, 10, 1.4, .8)
    p.raw('</g>')
    # amostras de cor
    for i in range(4):
        p.shape(f"M90 {-150 + i * 40}h40v34h-40Z", 1.8, .15 + i * .15)
    # megafone
    p.raw('<g transform="translate(110 100) rotate(-18)">')
    p.shape("M-40 -18h30l70-34v104l-70-34h-30Z", 2.4, .16)
    p.shape("M-26 18l10 36h18l-6-36Z", 1.8, .25)
    p.line("M-40 -18v36", 2)
    for k in range(3):
        p.line(f"M{80 + k * 14} {-30 - k * 6}a{40 + k * 12} {40 + k * 12} 0 0 1 0 {60 + k * 12}", 1.6, .8 - k * .2)
    p.raw('</g>')
    p.line("M-220 120l20 20M-200 120l-20 20", 1.6, .7)
    p.node(-80, -80, 3)


@motif("teatro", "Palco com cortinas, refletor e máscaras", "rect")
def teatro(p):
    p.shape("M-220 -160h440v20h-440Z", 2, .3)
    p.line("M-220 -140C-180 -60-170 40-200 150M-180 -140C-150 -60-140 40-160 150M-140 -140C-118 -80-110 -20-120 40", 1.6, .8)
    p.line("M220 -140C180 -60 170 40 200 150M180 -140C150 -60 140 40 160 150M140 -140C118 -80 110 -20 120 40", 1.6, .8)
    p.fill("M-220 -140C-180 -60-170 40-200 150H-232V-140Z", .25)
    p.fill("M220 -140C180 -60 170 40 200 150H232V-140Z", .25)
    p.shape("M-230 150h460v14h-460Z", 1.8, .25)
    p.hatch("M-230 150h460v14h-460Z", 30, 6, .7, .4)
    # luz
    p.shape("M-14 -140h28l-6 14h-16Z", 1.6, .5)
    p.fill("M-8 -126L-110 150H110L8 -126Z", .1)
    p.raw(f'<ellipse cx="0" cy="150" rx="110" ry="12" fill="{p.a}" fill-opacity=".2" stroke="{p.a}" stroke-width="1.8" stroke-opacity=".6"/>')
    # máscaras
    def mask(x, y, rot, happy):
        p.raw(f'<g transform="translate({x} {y}) rotate({rot})">')
        p.shape("M-34 -36C-20 -46 20 -46 34 -36C40 0 30 40 0 50C-30 40-40 0-34 -36Z", 2.2, .2)
        eye = "M-22 -14c4-6 12-6 16 0" if happy else "M-22 -10c4 6 12 6 16 0"
        p.line(eye + eye.replace("M-22", "M6"), 2)
        mouth = "M-16 16c8 12 24 12 32 0" if happy else "M-16 24c8-12 24-12 32 0"
        p.line(mouth, 2.2)
        p.raw('</g>')
    mask(-36, 40, -12, True)
    mask(36, 50, 14, False)
    p.dim_h(-110, 110, 120, tick=4)
    p.node(0, -126, 3)


@motif("filosofia-bacharelado", "Livro com pena e coruja estilizada")
def filo_b(p):
    p.shape("M-210 120L-200 -30C-140 -52-60 -46 0 -16C60 -46 140 -52 200 -30L210 120C140 100 60 106 0 132C-60 106-140 100-210 120Z", 2.4, .12)
    p.line("M0 -16V132", 2)
    p.text_lines(-180, 0, [140, 120, 150, 100, 140, 90], 18, 1.6, .5)
    p.text_lines(30, 0, [140, 120, 150, 100, 130, 80], 18, 1.6, .5)
    # pena
    p.raw('<g transform="translate(120 -60) rotate(30)">')
    feather = "M0 -130C40 -100 40 -20 0 60C-40 -20-40 -100 0 -130Z"
    p.shape(feather, 2.2, .2)
    p.line("M0 -126V90", 1.8)
    p.line("".join(f"M0 {y}l{-26 + abs(y + 40) * .14} -14M0 {y}l{26 - abs(y + 40) * .14} -14" for y in range(-100, 50, 14)), 1, .6)
    p.raw('</g>')
    # coruja
    p.raw('<g transform="translate(-120 -110)">')
    p.shape("M-36 -20C-36 -50 36 -50 36 -20V30C36 50-36 50-36 30Z", 2.2, .16)
    p.line("M-36 -40l10 12M36 -40l-10 12", 2)
    p.circle(-14, -14, 12, 2, fo=.2)
    p.circle(14, -14, 12, 2, fo=.2)
    p.dot(-14, -14, 4)
    p.dot(14, -14, 4)
    p.line("M-4 0l4 8 4-8", 1.8)
    p.line("M-20 20c6 6 14 6 20 0s14-6 20 0", 1.2, .6)
    p.raw('</g>')
    p.node(0, -16, 3)


@motif("filosofia-licenciatura", "Diálogo em balões sobre quadro de aula", "rect")
def filo_l(p):
    p.shape("M-220 -150h440v250h-440Z", 2.2, .07)
    p.shape("M-206 -136h412v222h-412Z", 1.2, .04, .6)
    p.line("M-160 100v40M160 100v40M-200 140h400", 2)
    def bub(x, y, w, h, side):
        tail = f"l{-14 * side} 22l{28 * side} -22" if True else ""
        d = f"M{x} {y}h{w}v{h}H{x + (w * .3 if side > 0 else w * .7)}{tail}H{x}Z"
        p.shape(d, 2.2, .14)
    bub(-180, -110, 180, 80, 1)
    bub(10, -40, 180, 80, -1)
    p.text_lines(-164, -86, [140, 120, 90], 14, 2, .7)
    p.text_lines(26, -16, [150, 110, 130], 14, 2, .7)
    glyph_q = "M-80 40c0-14 24-14 24 0 0 10-12 10-12 22M-68 76v2"
    p.line(glyph_q, 3)
    p.line("M110 70l10 10 22-26", 3)
    p.line("M-40 -20C0 0 0 0 20 -10", 1.4, .6, dash="4 4")
    p.node(-56, 40, 3)


@motif("administracao-diurno", "Caderno com gráficos, organograma e lápis")
def adm(p):
    p.raw('<g transform="rotate(-6)">')
    p.shape("M-180 -150h300v290h-300Z", 2.4, .1)
    for y in range(-130, 130, 22):
        p.circle(-180, y, 6, 1.6)
    p.line("M-150 20H90M-150 20V-120", 1.6, .8)
    for i, h in enumerate((40, 70, 56, 100, 120)):
        p.shape(f"M{-130 + i * 44} 20h26v-{h}h-26Z", 1.8, .2 + i * .04)
    p.line("M-120 -40L-76 -60L-32 -50L12 -100L56 -120", 2)
    p.line("M44 -124l12 4-4 12", 2)
    # organograma
    p.shape("M-40 50h60v28h-60Z", 1.8, .3)
    p.line("M-10 78v14M-110 92h200M-110 92v10M-10 92v10M90 92v10", 1.6)
    for x in (-110, -10, 90):
        p.shape(f"M{x - 30} 102h60v24h-60Z", 1.6, .18)
    p.raw('</g>')
    # lápis
    p.raw('<g transform="translate(180 -20) rotate(26)">')
    p.shape("M-10 -130h20v200h-20Z", 2, .2)
    p.shape("M-10 70L0 100L10 70Z", 1.8, .4)
    p.shape("M-10 -146h20v16h-20Z", 1.6, .35)
    p.line("M-3 -130v200M3 -130v200", .8, .6)
    p.raw('</g>')
    p.node(56, -120, 3)


@motif("ciencias-atuariais", "Tábua de sobrevivência e curva de risco", "rect")
def atuariais(p):
    p.shape("M-210 -150h300v260h-300Z", 2, .06)
    p.line("M-190 80H70M-190 80V-130", 1.8)
    p.line("".join(f"M-190 {y}h260" for y in range(-110, 80, 30)), .8, .25)
    steps = [(-190, -120), (-150, -110), (-120, -96), (-90, -84), (-60, -60), (-30, -30), (0, 6), (30, 40), (60, 70)]
    d = "M" + f"{steps[0][0]} {steps[0][1]}"
    for (x0, y0), (x1, y1) in zip(steps, steps[1:]):
        d += f"H{x1}V{y1}"
    p.line(d, 2.6)
    curve = [(x, -120 + 190 / (1 + math.exp(-(x + 20) / 34))) for x in range(-190, 71, 5)]
    p.line(poly(curve), 1.8, .8, dash="6 4")
    p.fill(d + "V80H-190Z", .12)
    # tabela
    p.shape("M110 -150h120v260h-120Z", 2, .1)
    p.line("M110 -124h120M150 -150v260M190 -150v260", 1.4, .7)
    p.line("".join(f"M110 {y}h120" for y in range(-100, 110, 20)), .8, .4)
    p.text_lines(118, -138, [24, 0], 1, 2, .7)
    p.text_lines(158, -138, [24], 1, 2, .7)
    p.text_lines(198, -138, [24], 1, 2, .7)
    for r in range(10):
        p.line(f"M120 {-90 + r * 20}h{18 + (r * 7) % 10}M160 {-90 + r * 20}h{20 - r}M200 {-90 + r * 20}h{10 + r}", 1.6, .6)
    p.node(-20, -36, 3)


@motif("ciencias-contabeis", "Livro-razão com colunas e calculadora")
def contabeis(p):
    p.raw('<g transform="rotate(-4)">')
    p.shape("M-220 -140C-150 -156-70 -150 -10 -124C50 -150 130 -156 200 -140V130C130 116 50 120 -10 146C-70 120-150 116-220 130Z", 2.4, .1)
    p.line("M-10 -124V146", 2)
    for side, x0 in ((-1, -206), (1, 6)):
        p.line(f"M{x0 + 90} -128V128M{x0 + 150} -128V128", 1.2, .6)
        for k in range(12):
            y = -104 + k * 19
            p.line(f"M{x0} {y}h180", .7, .35)
            p.line(f"M{x0 + 6} {y - 6}h{50 + (k * 13) % 30}M{x0 + 100} {y - 6}h{30 + (k * 7) % 14}M{x0 + 158} {y - 6}h{16 + (k * 5) % 10}", 1.6, .6)
    p.line("M100 116h80M100 120h80", 1.2, .9)
    p.raw('</g>')
    # calculadora
    p.raw('<g transform="translate(150 -40) rotate(12)">')
    p.shape("M-50 -80h100v150h-100Z", 2.2, .2)
    p.shape("M-38 -68h76v30h-76Z", 1.6, .35)
    for r in range(4):
        for c in range(4):
            p.shape(f"M{-38 + c * 20} {-26 + r * 22}h14v14h-14Z", 1.2, .3)
    p.raw('</g>')
    p.node(-10, -124, 3)


@motif("ciencias-economicas", "Oferta e demanda com ponto de equilíbrio", "rect")
def economicas(p):
    p.line("M-200 140V-150M-200 140H200", 2.2)
    p.line("M-206 -140l6-10 6 10M190 134l10 6-10 6", 1.8)
    p.line("".join(f"M{x} 140v8" for x in range(-160, 201, 40)) + "".join(f"M-208 {y}h8" for y in range(-110, 140, 40)), 1.2, .7)
    p.line("M-170 -120C-80 -40 20 40 170 110", 3)
    p.line("M-170 110C-60 60 40 -20 170 -120", 3, .7)
    ex, ey = 0, 12
    p.line(f"M-200 {ey}H{ex}V140", 1.4, .8, dash="5 5")
    p.circle(ex, ey, 10, 2.2, fo=.4)
    p.fill(f"M-200 {ey}H{ex}L-170 -120L-200 -120Z", .1)
    p.fill(f"M-200 {ey}H{ex}L-170 110L-200 110Z", .18)
    # deslocamento
    p.line("M-130 110C-20 60 80 -20 210 -120", 1.6, .5, dash="6 5")
    p.line("M80 -40l26-4-14 22", 1.6, .7)
    p.label(120, 60, 2, 60)
    p.node(ex, ey, 3)


@motif("financas", "Gráfico de cotações, moedas e calculadora")
def financas(p):
    p.shape("M-220 -150h290v220h-290Z", 2, .06)
    p.line("".join(f"M-220 {y}h290" for y in range(-120, 70, 30)), .8, .3)
    rnd = p.rnd
    price = 20
    for i in range(14):
        x = -204 + i * 20
        o, c = price, price + rnd.uniform(-14, 22)
        hi, lo = max(o, c) + rnd.uniform(4, 12), min(o, c) - rnd.uniform(4, 12)
        up = c > o
        p.line(f"M{x + 6} {f(40 - hi)}V{f(40 - lo)}", 1.4, .8)
        p.shape(f"M{x} {f(40 - max(o, c))}h12v{f(abs(c - o) + 2)}h-12Z", 1.6, .45 if up else .1)
        price = c
    p.line("M-204 10C-140 0-100 -20-60 -40S20 -60 60 -100", 2, .7, dash="6 4")
    # moedas
    for i in range(5):
        y = 120 - i * 14
        p.raw(f'<ellipse cx="-150" cy="{y}" rx="40" ry="12" fill="{p.a}" fill-opacity=".2" stroke="{p.a}" stroke-width="3.6"/>')
    p.raw(f'<ellipse cx="-60" cy="132" rx="40" ry="12" fill="{p.a}" fill-opacity=".2" stroke="{p.a}" stroke-width="3.6"/>')
    # calculadora
    p.raw('<g transform="translate(160 20) rotate(-10)">')
    p.shape("M-54 -90h108v170h-108Z", 2.2, .2)
    p.shape("M-42 -78h84v34h-84Z", 1.6, .35)
    p.text_lines(-10, -62, [40], 1, 2.4, .8)
    for r in range(4):
        for c in range(4):
            p.shape(f"M{-42 + c * 22} {-30 + r * 26}h16v18h-16Z", 1.2, .3)
    p.raw('</g>')
    p.node(60, -100, 3)


@motif("secretariado-executivo", "Agenda com calendário, caneta e relógio")
def secretariado(p):
    p.raw('<g transform="rotate(-6)">')
    p.shape("M-200 -130h280v250h-280Z", 2.4, .1)
    for x in range(-180, 70, 30):
        p.circle(x, -130, 6, 1.6, fo=.3)
    p.line("M-200 -100h280", 1.6)
    p.text_lines(-186, -114, [80], 1, 2.4, .8)
    for r in range(5):
        for c in range(7):
            x, y = -190 + c * 38, -88 + r * 40
            p.shape(f"M{x} {y}h32v34h-32Z", 1, .06, .6)
    p.line("M-110 -42l8 8 16-18M-34 38l8 8 16-18", 2.4)
    p.circle(4, 74, 16, 2, .9)
    p.raw('</g>')
    # caneta
    p.raw('<g transform="translate(140 -20) rotate(36)">')
    p.shape("M-8 -120h16v170h-16Z", 2, .25)
    p.shape("M-8 50L0 80L8 50Z", 1.8, .45)
    p.line("M8 -110h6v40h-6", 1.6)
    p.raw('</g>')
    # relógio
    p.circle(170, -110, 40, 2.2, fo=.14)
    p.line("".join(f"M{f(170 + 32 * math.cos(a))} {f(-110 + 32 * math.sin(a))}L{f(170 + 38 * math.cos(a))} {f(-110 + 38 * math.sin(a))}" for a in [k * math.pi / 6 for k in range(12)]), 1.4, .8)
    p.line("M170 -110V-136M170 -110l18 10", 2.2)
    p.node(170, -110, 3)
