"""Kit das pranchas técnicas: todos os banners de curso no mesmo acabamento.

Cada banner é uma prancha 1200 × 420, fundo transparente (a cor do curso vem do CSS),
com papel milimetrado, linhas de construção e o motivo do curso em traço luminoso.
O motivo é desenhado em coordenadas locais centradas em (0, 0); o kit o posiciona em CX, CY.
"""
import math, random

W, H = 1200, 420
CX, CY = 900, 210
SW = 1.8  # multiplicador de traço: o desenho é reduzido nos cartões


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Plate:
    def __init__(self, accent, seed=1, cx=CX, cy=CY):
        self.a = accent
        self.cx, self.cy = cx, cy
        self.rnd = random.Random(seed)
        self.back = []    # por trás do motivo (sem brilho)
        self.parts = []   # motivo (com brilho)
        self.front = []   # detalhes por cima, sem brilho
        self.defs = []
        self.uid = 0

    # ---------- primitivas ----------
    def id(self, prefix="c"):
        self.uid += 1
        return f"{prefix}{self.uid}"

    def raw(self, s, layer="parts"):
        getattr(self, layer).append(s)

    def line(self, d, w=2, o=1, layer="parts", dash=None, cap="round"):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<path d="{d}" stroke="{self.a}" stroke-width="{f(w * SW)}" stroke-opacity="{o}" stroke-linecap="{cap}" stroke-linejoin="round"{extra}/>', layer)

    def fill(self, d, o=.14, layer="parts", color=None):
        self.raw(f'<path d="{d}" fill="{color or self.a}" fill-opacity="{o}"/>', layer)

    def shape(self, d, w=2, fo=.12, o=1, layer="parts"):
        self.fill(d, fo, layer)
        self.line(d, w, o, layer)

    def circle(self, x, y, r, w=2, o=1, fo=0, layer="parts", dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        fill = f'fill="{self.a}" fill-opacity="{fo}"' if fo else 'fill="none"'
        self.raw(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" {fill} stroke="{self.a}" stroke-width="{f(w * SW)}" stroke-opacity="{o}"{extra}/>', layer)

    def dot(self, x, y, r=3, o=1, layer="parts", color=None):
        self.raw(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{color or self.a}" fill-opacity="{o}"/>', layer)

    def node(self, x, y, r=4, layer="front"):
        self.raw(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r + 3)}" fill="{self.a}" fill-opacity=".18"/>', layer)
        self.raw(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#fff" fill-opacity=".92"/>', layer)

    def hatch(self, clip_d, angle=45, gap=7, w=1, o=.35, layer="parts"):
        cid = self.id("h")
        self.defs.append(f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath>')
        rad = math.radians(angle)
        dx, dy = math.cos(rad), math.sin(rad)
        nx, ny = -dy, dx
        span = 600
        segs = []
        k = -span
        while k <= span:
            x0, y0 = nx * k - dx * span, ny * k - dy * span
            x1, y1 = nx * k + dx * span, ny * k + dy * span
            segs.append(f"M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}")
            k += gap
        self.raw(f'<g clip-path="url(#{cid})"><path d="{"".join(segs)}" stroke="{self.a}" stroke-width="{f(w * SW)}" stroke-opacity="{o}"/></g>', layer)

    def text_lines(self, x, y, widths, gap=9, w=2.2, o=.5, layer="parts"):
        d = "".join(f"M{f(x)} {f(y + i * gap)}h{f(wd)}" for i, wd in enumerate(widths))
        self.line(d, w, o, layer)

    def label(self, x, y, n=2, width=46, layer="front"):
        ws = [width * self.rnd.uniform(.55, 1) for _ in range(n)]
        self.text_lines(x, y, ws, 7, 1.6, .38, layer)

    def dim_h(self, x1, x2, y, o=.42, layer="front", tick=6):
        a = 5
        d = (f"M{f(x1)} {f(y)}H{f(x2)}M{f(x1)} {f(y - tick)}v{f(tick * 2)}M{f(x2)} {f(y - tick)}v{f(tick * 2)}"
             f"M{f(x1 + a * 1.6)} {f(y - a * .7)}L{f(x1)} {f(y)}l{f(a * 1.6)} {f(a * .7)}"
             f"M{f(x2 - a * 1.6)} {f(y - a * .7)}L{f(x2)} {f(y)}l{f(-a * 1.6)} {f(a * .7)}")
        self.line(d, 1.1, o, layer)
        mid = (x1 + x2) / 2
        self.raw(f'<rect x="{f(mid - 18)}" y="{f(y - 4)}" width="36" height="8" rx="2" fill="{self.a}" fill-opacity=".0"/>', layer)
        self.line(f"M{f(mid - 14)} {f(y - 9)}h28", 1.6, o * .9, layer)

    def dim_v(self, x, y1, y2, o=.42, layer="front", tick=6):
        a = 5
        d = (f"M{f(x)} {f(y1)}V{f(y2)}M{f(x - tick)} {f(y1)}h{f(tick * 2)}M{f(x - tick)} {f(y2)}h{f(tick * 2)}"
             f"M{f(x - a * .7)} {f(y1 + a * 1.6)}L{f(x)} {f(y1)}l{f(a * .7)} {f(a * 1.6)}"
             f"M{f(x - a * .7)} {f(y2 - a * 1.6)}L{f(x)} {f(y2)}l{f(a * .7)} {f(-a * 1.6)}")
        self.line(d, 1.1, o, layer)
        mid = (y1 + y2) / 2
        self.line(f"M{f(x + 9)} {f(mid - 14)}v28", 1.6, o * .9, layer)

    def center_mark(self, x, y, r=10, o=.5, layer="front"):
        self.line(f"M{f(x - r)} {f(y)}h{f(2 * r)}M{f(x)} {f(y - r)}v{f(2 * r)}", 1, o, layer)
        self.circle(x, y, r * .45, 1, o, layer=layer)

    def gear(self, x, y, r, teeth, depth=None, w=2, fo=.1, hub=True, holes=0, rot=0):
        depth = depth or r * .14
        pts = []
        for i in range(teeth * 4):
            ang = math.radians(rot) + 2 * math.pi * i / (teeth * 4)
            rr = r if (i % 4) in (1, 2) else r - depth
            pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
        d = "M" + "L".join(f"{f(px)} {f(py)}" for px, py in pts) + "Z"
        self.shape(d, w, fo)
        self.circle(x, y, r - depth * 1.9, 1.1, .6)
        if hub:
            self.circle(x, y, r * .26, w, 1, fo=.12)
            self.circle(x, y, r * .1, 1.2, .8)
        for k in range(holes):
            ang = 2 * math.pi * k / holes + math.radians(rot)
            self.circle(x + r * .55 * math.cos(ang), y + r * .55 * math.sin(ang), r * .12, 1.2, .8)

    def ruler(self, x1, x2, y, step=10, o=.4, layer="front"):
        d = f"M{f(x1)} {f(y)}H{f(x2)}"
        i, x = 0, x1
        while x <= x2 + .1:
            h = 9 if i % 5 == 0 else 4
            d += f"M{f(x)} {f(y)}v{h}"
            x += step
            i += 1
        self.line(d, 1, o, layer)

    def wave(self, x1, x2, y, amp, length, phase=0, w=1.6, o=.7, layer="parts", steps=80):
        pts = []
        for i in range(steps + 1):
            x = x1 + (x2 - x1) * i / steps
            pts.append((x, y + amp * math.sin(2 * math.pi * (x - x1) / length + phase)))
        self.line("M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts), w, o, layer)

    def sparkle(self, x, y, s=7, layer="front"):
        self.raw(f'<path d="M{f(x)} {f(y - s)}C{f(x + s * .15)} {f(y - s * .15)} {f(x + s * .15)} {f(y - s * .15)} {f(x + s)} {f(y)}C{f(x + s * .15)} {f(y + s * .15)} {f(x + s * .15)} {f(y + s * .15)} {f(x)} {f(y + s)}C{f(x - s * .15)} {f(y + s * .15)} {f(x - s * .15)} {f(y + s * .15)} {f(x - s)} {f(y)}C{f(x - s * .15)} {f(y - s * .15)} {f(x - s * .15)} {f(y - s * .15)} {f(x)} {f(y - s)}Z" fill="#fff" fill-opacity=".85"/>', layer)

    # ---------- composição ----------
    def svg(self, title, frame="circle", frame_r=188, extras=True):
        a, rnd = self.a, self.rnd
        cx, cy = self.cx, self.cy
        head = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none">
<title>{title}</title>
<defs>
  <pattern id="minor" width="15" height="15" patternUnits="userSpaceOnUse"><path d="M15 0H0v15" stroke="{a}" stroke-width=".6" stroke-opacity=".16"/></pattern>
  <pattern id="major" width="75" height="75" patternUnits="userSpaceOnUse" x="{cx % 75}" y="{cy % 75}"><path d="M75 0H0v75" stroke="{a}" stroke-width="1" stroke-opacity=".22"/></pattern>
  <radialGradient id="reach" cx="{cx}" cy="{cy}" r="430" gradientUnits="userSpaceOnUse"><stop stop-color="#fff"/><stop offset=".55" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="paper"><rect width="{W}" height="{H}" fill="url(#reach)"/></mask>
  <radialGradient id="halo" cx="{cx}" cy="{cy}" r="250" gradientUnits="userSpaceOnUse"><stop stop-color="{a}" stop-opacity=".26"/><stop offset=".5" stop-color="{a}" stop-opacity=".08"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5" result="b"/><feColorMatrix in="b" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 .75 0"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  {"".join(self.defs)}
</defs>
<g mask="url(#paper)"><rect width="{W}" height="{H}" fill="url(#minor)"/><rect width="{W}" height="{H}" fill="url(#major)"/></g>
<rect width="{W}" height="{H}" fill="url(#halo)"/>'''
        body = []
        # moldura de construção
        cons = []
        if frame == "circle":
            cons.append(f'<circle cx="{cx}" cy="{cy}" r="{frame_r}" stroke="{a}" stroke-opacity=".2" stroke-dasharray="2 7" stroke-width="1.2"/>')
            cons.append(f'<circle cx="{cx}" cy="{cy}" r="{frame_r + 16}" stroke="{a}" stroke-opacity=".1" stroke-width="1"/>')
            for k in range(72):
                ang = 2 * math.pi * k / 72
                l = 8 if k % 6 == 0 else 4
                r0 = frame_r + 16
                cons.append(f'<path d="M{f(cx + r0 * math.cos(ang))} {f(cy + r0 * math.sin(ang))}L{f(cx + (r0 + l) * math.cos(ang))} {f(cy + (r0 + l) * math.sin(ang))}" stroke="{a}" stroke-opacity=".2"/>')
        elif frame == "rect":
            x0, y0, x1, y1 = cx - 230, cy - 178, cx + 230, cy + 178
            cons.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" stroke="{a}" stroke-opacity=".16" stroke-dasharray="2 7" stroke-width="1.2"/>')
            for (px, py, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                cons.append(f'<path d="M{px} {py + sy * 16}V{py}H{px + sx * 16}" stroke="{a}" stroke-opacity=".5" stroke-width="1.4"/>')
        cons.append(f'<path d="M{cx - 330} {cy}H{W}M{cx} 0V{H}" stroke="{a}" stroke-opacity=".09" stroke-width="1"/>')
        if extras:
            # régua inferior, marcas de registro e anotações
            self.ruler(cx - 240, cx + 250, H - 22, 10, .28, layer="back")
            self.label(cx + 176, 30, 2, 44, layer="back")
            self.label(cx - 300, H - 64, 3, 52, layer="back")
            self.center_mark(cx - 330, cy, 9, .35, layer="back")
        body.append("".join(cons))
        body.append(f'<g>{"".join(self.back)}</g>')
        body.append(f'<g transform="translate({cx} {cy})" filter="url(#glow)">{"".join(self.parts)}</g>')
        body.append(f'<g transform="translate({cx} {cy})">{"".join(self.front)}</g>')
        return head + "\n" + "\n".join(body) + "\n</svg>\n"
