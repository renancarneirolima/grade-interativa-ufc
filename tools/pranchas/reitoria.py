"""Gera assets/reitoria.svg: fachada da Reitoria da UFC (Benfica) para o topo da página inicial."""
import math, random, sys

W, H = 1240, 460
CX = 760            # eixo do pórtico central
HALF = 600          # meia largura da fachada
L, R = CX - HALF, CX + HALF

# Alturas (y cresce para baixo)
ATTIC_TOP, ATTIC_BOT = 70, 104
CENTER_ATTIC_TOP = 46
ENT_TOP, ENT_BOT = 104, 134          # entablamento com a inscrição
UP_TOP, UP_BOT = 134, 252            # pavimento superior
BAL_TOP, BAL_BOT = 222, 252          # balaustrada
BAND_TOP, BAND_BOT = 252, 276        # cornija entre pavimentos
GF_TOP, GF_BOT = 276, 420            # térreo
GROUND = 420

C = dict(
    wall="#eda591", wall_lit="#f2b2a0", wall_shade="#dc8d78", veranda="#d98571",
    trim="#fff9f5", trim_shade="#f0ddd6", line="#b8614f", line_soft="#c97a66",
    glass="#5d4a52", shutter="#f6ece7", shutter_line="#d8c4bc",
    navy="#1f3f8f", gold="#f2c14e", green="#3f8f4a", flame="#f6a13a",
    hedge="#2f6b3c", hedge_dark="#245631", hedge_lit="#3f8148", leaf="#2c5f37", flower="#e5483b", flower_lit="#f37a5c",
    stone="#c9c3bb", bronze="#6c5a4c",
)

out = []
def add(s): out.append(s)
def rect(x, y, w, h, fill, extra=""):
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {extra}/>')
def line(x1, y1, x2, y2, stroke, sw=1, extra=""):
    add(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

# ---------- Estrutura do documento ----------
head = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none">
<title>Reitoria da Universidade Federal do Ceará, no Benfica</title>
<defs>
  <linearGradient id="fade" x2="1"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff" stop-opacity=".55"/><stop offset=".34" stop-color="#fff"/></linearGradient>
  <mask id="edge"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <linearGradient id="wallGrad" y2="1"><stop stop-color="{C['wall_lit']}"/><stop offset="1" stop-color="{C['wall']}"/></linearGradient>
  <linearGradient id="verandaGrad" y2="1"><stop stop-color="#c9725f"/><stop offset=".35" stop-color="{C['veranda']}"/><stop offset="1" stop-color="#e29884"/></linearGradient>
  <linearGradient id="colGrad" x2="1"><stop stop-color="#f3e3dc"/><stop offset=".35" stop-color="#fffaf7"/><stop offset=".7" stop-color="#fff"/><stop offset="1" stop-color="#ead5cd"/></linearGradient>
  <linearGradient id="glassGrad" y2="1"><stop stop-color="#6e5a62"/><stop offset="1" stop-color="#3f3138"/></linearGradient>
  <linearGradient id="hedgeGrad" y2="1"><stop stop-color="{C['hedge_lit']}"/><stop offset="1" stop-color="{C['hedge_dark']}"/></linearGradient>
  <pattern id="louver" width="8" height="5" patternUnits="userSpaceOnUse"><rect width="8" height="5" fill="{C['shutter']}"/><path d="M0 4.4h8" stroke="{C['shutter_line']}" stroke-width="1.1"/></pattern>
  <pattern id="rust" width="10" height="13" patternUnits="userSpaceOnUse"><path d="M0 12.4h10" stroke="#fff3ee" stroke-width="1.5" opacity=".85"/></pattern>
  <g id="baluster"><path d="M-2.6 0h5.2v2.2h-1c1.9 2.6 2.3 5.4 1.1 8.2-.9 2-1.2 4-1 6h1.6v2.6h-5.4v-2.6h1.6c.2-2-.1-4-1-6-1.2-2.8-.8-5.6 1.1-8.2h-1z" fill="{C['trim']}" stroke="{C['trim_shade']}" stroke-width=".6"/></g>
</defs>
<g>'''
add(head)

# ---------- Céu: nuvens leves ----------
def cloud(x, y, s, op):
    add(f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity="{op}">'
        '<path d="M0 30c0-11 9-19 20-18 4-10 14-17 26-15 9 1 17 8 20 17 3-2 7-3 11-3 11 0 19 9 19 19z"/></g>')
cloud(R - 470, 10, 1.15, .75)
cloud(R - 330, 26, .8, .6)
cloud(L + 150, 2, .9, .5)

# ---------- Ático e entablamento ----------
rect(L, ATTIC_TOP, R - L, ATTIC_BOT - ATTIC_TOP, "url(#wallGrad)")
rect(L, ATTIC_TOP - 4, R - L, 5, C['trim'])                       # coroamento
rect(L, ATTIC_BOT - 4, R - L, 4, C['trim_shade'])
# painéis recuados do ático
x = L + 14
while x < R - 60:
    w = 92
    if abs((x + w / 2) - CX) > 120:
        rect(x, ATTIC_TOP + 8, w, ATTIC_BOT - ATTIC_TOP - 18, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width="1"')
    x += w + 16
# ático central elevado
cw = 210
rect(CX - cw / 2, CENTER_ATTIC_TOP, cw, ATTIC_BOT - CENTER_ATTIC_TOP, "url(#wallGrad)")
rect(CX - cw / 2 - 6, CENTER_ATTIC_TOP - 5, cw + 12, 6, C['trim'])
for i, w in enumerate((56, 56, 56)):
    px = CX - cw / 2 + 12 + i * 64
    rect(px, CENTER_ATTIC_TOP + 9, w, 18, C['trim'], f'stroke="{C["trim_shade"]}"')
rect(CX - cw / 2 - 18, ATTIC_BOT - 30, cw + 36, 30, C['wall_lit'])
# entablamento com cornija
rect(L - 6, ENT_TOP, R - L + 12, 7, C['trim'])
rect(L, ENT_TOP + 7, R - L, ENT_BOT - ENT_TOP - 7, C['wall'])
for dy in (12, 16):
    line(L, ENT_TOP + dy, R, ENT_TOP + dy, C['trim'], 1.4)
rect(L - 4, ENT_BOT - 7, R - L + 8, 7, C['trim'])
line(L - 4, ENT_BOT - .5, R + 4, ENT_BOT - .5, C['trim_shade'], 1)
# frontão central com a inscrição
rect(CX - 128, ENT_TOP - 8, 256, ENT_BOT - ENT_TOP + 10, C['trim'])
rect(CX - 116, ENT_TOP + 6, 232, 17, C['wall'])
add(f'<text x="{CX}" y="{ENT_TOP + 19}" fill="{C["trim"]}" font-family="Georgia, \'Times New Roman\', serif" font-size="11.5" font-weight="700" letter-spacing="2.6" text-anchor="middle">UNIVERSIDADE DO CEARÁ</text>')

# ---------- Pavimento superior ----------
rect(L, UP_TOP, R - L, UP_BOT - UP_TOP, "url(#wallGrad)")
rect(L, UP_TOP, R - L, BAL_TOP - UP_TOP, "url(#rust)")

def window(x, y, w, h):
    # moldura, bandeira e venezianas
    rect(x - 7, y - 9, w + 14, h + 9, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width="1"')
    rect(x - 10, y - 14, w + 20, 6, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width=".8"')
    rect(x, y - 2, w, 12, C['trim_shade'])
    rect(x + 3, y + 1, w - 6, 6, "#fff", f'stroke="{C["line_soft"]}" stroke-width=".6" opacity=".9"')
    rect(x, y + 13, w, h - 13, "url(#louver)", f'stroke="{C["shutter_line"]}" stroke-width=".8"')
    for k in (1, 2, 3):
        line(x + w * k / 4, y + 13, x + w * k / 4, y + h, C['shutter_line'], 1)
    line(x - 2, y + h + .5, x + w + 2, y + h + .5, C['line_soft'], .8, 'opacity=".5"')

bay = 120
for k in range(-5, 6):
    if k == 0:
        continue
    wx = CX + k * bay - 30 + (6 if k > 0 else -6)
    if L + 10 < wx < R - 60:
        window(wx, UP_TOP + 26, 60, BAL_TOP - UP_TOP - 26)

# corpo central saliente
cb = 104
rect(CX - cb, UP_TOP, cb * 2, UP_BOT - UP_TOP, C['wall_lit'])
rect(CX - cb, UP_TOP, cb * 2, BAL_TOP - UP_TOP, "url(#rust)", 'opacity=".55"')
rect(CX - cb - 4, UP_TOP, 5, UP_BOT - UP_TOP, C['wall_shade'], 'opacity=".55"')
rect(CX + cb - 1, UP_TOP, 5, UP_BOT - UP_TOP, C['wall_shade'], 'opacity=".55"')

def column(x, top, bot, w, capital=True):
    rect(x - w / 2, top + 7, w, bot - top - 13, "url(#colGrad)")
    for fx in (-w * .22, 0, w * .22):
        line(x + fx, top + 10, x + fx, bot - 8, C['trim_shade'], .7)
    if capital:  # capitel jônico
        rect(x - w / 2 - 4, top, w + 8, 4, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width=".6"')
        add(f'<path d="M{x - w/2 - 3:.1f} {top + 4}h{w + 6:.1f}v3h-{w + 6:.1f}z" fill="{C["trim"]}"/>')
        for sx in (-1, 1):
            cx_ = x + sx * (w / 2 + 1)
            add(f'<circle cx="{cx_:.1f}" cy="{top + 6:.1f}" r="2.6" fill="{C["trim"]}" stroke="{C["line_soft"]}" stroke-width=".7"/>')
            add(f'<circle cx="{cx_:.1f}" cy="{top + 6:.1f}" r=".9" fill="{C["line_soft"]}"/>')
    rect(x - w / 2 - 3, bot - 6, w + 6, 6, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width=".6"')

for d in (46, 68, 90):
    for s in (-1, 1):
        column(CX + s * d, UP_TOP + 2, BAL_TOP, 10)

# brasão da UFC
def crest(x, y):
    g = []
    g.append(f'<g transform="translate({x} {y}) scale(.86)">')
    # tochas
    for tx in (-15, 0, 15):
        g.append(f'<path d="M{tx-4} -26h8l-2 10h-4z" fill="#3b3540"/>')
        g.append(f'<rect x="{tx-5}" y="-28" width="10" height="3" rx="1" fill="#57505a"/>')
        g.append(f'<path d="M{tx} -46c-5 6-6 10-4 15 1 2 3 3 4 3 2 0 4-1 5-3 1-4 0-8-5-15z" fill="{C["flame"]}"/>')
        g.append(f'<path d="M{tx} -38c-2 3-2 6-1 8 .6 1 1.6 1 2 0 .9-2 .6-5-1-8z" fill="#ffe39a"/>')
    # escudo
    g.append(f'<path d="M-24 -16h48v30c0 14-11 22-24 26-13-4-24-12-24-26z" fill="{C["navy"]}" stroke="{C["gold"]}" stroke-width="2.2"/>')
    g.append(f'<path d="M-24 -10 24 28v-10L-14 -16h-10z" fill="{C["gold"]}"/>')
    for (lx, ly, rot) in ((-14, -5, -38), (0, 6, -38), (13, 17, -38)):
        g.append(f'<g transform="translate({lx} {ly}) rotate({rot})" fill="{C["green"]}">'
                 '<ellipse rx="7" ry="2.4"/><ellipse rx="7" ry="2.4" transform="rotate(60)"/><ellipse rx="7" ry="2.4" transform="rotate(-60)"/>'
                 '<circle r="1.5" fill="#8b5a2b"/></g>')
    # fita com o lema
    g.append(f'<path d="M-34 40c10-6 58-6 68 0l-4 6 5 5c-12-5-58-5-70 0l5-5z" fill="{C["gold"]}" stroke="#c99a2c" stroke-width=".8"/>')
    g.append('<path d="M-22 44h44" stroke="#7a5a1a" stroke-width="1.4" stroke-dasharray="3 1.6" opacity=".7"/>')
    g.append('</g>')
    add("".join(g))
crest(CX, UP_TOP + 40)

# ---------- Balaustrada ----------
rect(L, BAL_TOP - 3, R - L, 4, C['trim'])
x = L + 6
while x < R:
    add(f'<use href="#baluster" x="{x:.1f}" y="{BAL_TOP + 2}"/>')
    x += 8.4
rect(L, BAL_BOT - 9, R - L, 3, C['trim_shade'])
for k in range(-5, 6):
    px = CX + k * bay
    if k == 0:
        continue
    if L < px < R:
        rect(px - 9, BAL_TOP - 6, 18, BAL_BOT - BAL_TOP + 2, C['wall'], f'stroke="{C["trim"]}" stroke-width="1.6"')
        if abs(k) in (1, 3, 5):   # vasos sobre os pilaretes
            add(f'<path d="M{px-6:.1f} {BAL_TOP - 14}h12l-2 7h-8z" fill="{C["trim"]}" stroke="{C["trim_shade"]}" stroke-width=".7"/>')
            if abs(k) != 1:
                add(f'<path d="M{px:.1f} {BAL_TOP - 14}c-6-6-9-10-9-14m9 14c1-7 0-12-3-16m3 16c5-5 9-8 11-12" stroke="{C["green"]}" stroke-width="1.6" stroke-linecap="round"/>')
rect(L - 4, BAL_TOP - 7, R - L + 8, 5, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width=".6"')

# ---------- Cornija entre pavimentos ----------
rect(L - 6, BAND_TOP, R - L + 12, BAND_BOT - BAND_TOP, C['trim'])
line(L - 6, BAND_TOP + 6, R + 6, BAND_TOP + 6, C['trim_shade'], 1)
line(L - 6, BAND_BOT - 7, R + 6, BAND_BOT - 7, C['trim_shade'], 1)
x = L
while x < R:   # dentículos
    rect(x, BAND_TOP + 9, 4, 5, C['trim_shade'], 'opacity=".8"')
    x += 8
rect(L, BAND_BOT - 3, R - L, 3, C['wall_shade'], 'opacity=".5"')

# ---------- Térreo com varanda ----------
rect(L, GF_TOP, R - L, GF_BOT - GF_TOP, "url(#verandaGrad)")
rect(L, GF_TOP, R - L, 14, "#000", 'opacity=".09"')
def door(x, y, w, h):
    rect(x - 10, y - 10, w + 20, h + 10, C['trim'], f'stroke="{C["trim_shade"]}" stroke-width="1"')
    rect(x, y, w, h, "url(#glassGrad)")
    # vidros superiores
    for r_ in range(2):
        for c_ in range(4):
            rect(x + 3 + c_ * (w - 6) / 4, y + 3 + r_ * 12, (w - 6) / 4 - 3, 9, "#8a7a80", 'opacity=".55"')
    rect(x, y + 28, w, h - 28, "url(#louver)", f'stroke="{C["shutter_line"]}" stroke-width=".8"')
    for k in (1, 2, 3):
        line(x + w * k / 4, y + 28, x + w * k / 4, y + h, C['shutter_line'], 1)

for k in range(-5, 5):
    dx = CX + k * bay + bay / 2 - 34
    if L - 40 < dx < R:
        door(dx, GF_TOP + 34, 68, GF_BOT - GF_TOP - 34)
for k in range(-5, 6):
    px = CX + k * bay
    if L - 10 < px < R + 10:
        column(px, GF_TOP + 2, GF_BOT, 15)
# embasamento
rect(L - 6, GF_BOT, R - L + 12, GROUND - GF_BOT + 8, C['trim_shade'])

# ---------- Busto em frente ----------
bx = CX - 10
rect(bx - 34, GF_BOT - 66, 68, 70, C['stone'], 'stroke="#aaa298" stroke-width="1"')
rect(bx - 34, GF_BOT - 66, 68, 6, "#ddd7cf")
add(f'<path d="M{bx-11} {GF_BOT-14}c0-10 2-26 11-29 9 3 11 19 11 29-3 3-19 3-22 0z" fill="{C["bronze"]}"/>')
add(f'<ellipse cx="{bx}" cy="{GF_BOT-44}" rx="9.5" ry="12" fill="{C["bronze"]}"/>')
add(f'<path d="M{bx-6} {GF_BOT-49}c3-3 9-3 12 0" stroke="#8d7a69" stroke-width="1.6" stroke-linecap="round"/>')

# ---------- Sebe com ixoras ----------
rnd = random.Random(7)
def bushes(y0, amp, step, fill, count_flowers, scale=1.0, flower_r=(2.0, 3.6)):
    d = f"M{L - 8} {H}V{y0 + 10}"
    x = L - 8
    tops = []
    while x < R + 40:
        w = step * rnd.uniform(.75, 1.25)
        h = amp * rnd.uniform(.7, 1.2)
        d += f"q{w/2:.1f} {-h:.1f} {w:.1f} 0"
        tops.append((x + w / 2, y0 - h * .55))
        x += w
    d += f"V{H}z"
    add(f'<path d="{d}" fill="{fill}"/>')
    # textura de folhas
    for (tx, ty) in tops:
        for _ in range(int(6 * scale)):
            lx = tx + rnd.uniform(-step * .45, step * .45)
            ly = ty + rnd.uniform(0, amp * 1.4)
            rot = rnd.uniform(-60, 60)
            add(f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="{4.6*scale:.1f}" ry="{1.8*scale:.1f}" transform="rotate({rot:.0f} {lx:.1f} {ly:.1f})" fill="{C["hedge_lit"]}" opacity=".7"/>')
    # cachos de flores
    for (tx, ty) in tops:
        if rnd.random() < count_flowers:
            fx, fy = tx + rnd.uniform(-step * .3, step * .3), ty + rnd.uniform(-2, amp * .6)
            for _ in range(7):
                ox, oy = rnd.uniform(-5, 5) * scale, rnd.uniform(-4, 4) * scale
                r_ = rnd.uniform(*flower_r) * scale * .7
                col = C['flower'] if rnd.random() < .6 else C['flower_lit']
                add(f'<circle cx="{fx+ox:.1f}" cy="{fy+oy:.1f}" r="{r_:.1f}" fill="{col}"/>')

bushes(GROUND - 34, 22, 36, "url(#hedgeGrad)", .75)
# arremate arredondado da sebe na ponta esquerda
add(f'<path d="M{L-46} {H}c-6-30 10-58 40-62 10-16 34-14 42 2 4 20 2 40-2 60z" fill="url(#hedgeGrad)"/>')
bushes(GROUND + 6, 26, 48, C['hedge'], .6, 1.25)
# folhagem em primeiro plano: folhas elípticas de ixora em tufos
def leaf(x, y, l, rot, fill):
    add(f'<path d="M0 0C{l*.3:.1f} {-l*.22:.1f} {l*.75:.1f} {-l*.2:.1f} {l:.1f} 0C{l*.75:.1f} {l*.2:.1f} {l*.3:.1f} {l*.22:.1f} 0 0z" transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f})" fill="{fill}"/>')
    add(f'<path d="M{l*.08:.1f} 0H{l*.9:.1f}" transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f})" stroke="#1f4a2a" stroke-width=".8" opacity=".5"/>')
x = L - 20
while x < R + 30:
    base_y = H - rnd.uniform(4, 16)
    for j in range(7):
        rot = -90 + rnd.uniform(-75, 75)
        leaf(x + rnd.uniform(-6, 6), base_y + rnd.uniform(-6, 10), rnd.uniform(22, 34), rot,
             rnd.choice([C["leaf"], C["hedge_dark"], C["hedge"], "#357444"]))
    if rnd.random() < .45:
        cxx, cyy = x + rnd.uniform(-8, 8), base_y - rnd.uniform(26, 34)
        for _ in range(14):
            a = rnd.uniform(0, 6.28); r0 = rnd.uniform(0, 8)
            add(f'<circle cx="{cxx+math.cos(a)*r0:.1f}" cy="{cyy+math.sin(a)*r0*.7:.1f}" r="{rnd.uniform(1.8,3):.1f}" fill="{C["flower"] if rnd.random()<.55 else C["flower_lit"]}"/>')
    x += rnd.uniform(24, 34)

add('</g></svg>')
open(sys.argv[1], "w").write("\n".join(out))
print("ok", len("\n".join(out)))
