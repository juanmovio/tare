#!/usr/bin/env python3
"""tare — generador del logo (isotipo [•], wordmark, lockups, ícono de app).
Salida: SVG y PNG en ../01_identidad/logo/"""
import os, subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

OUT = os.path.join(os.path.dirname(__file__), '..', '01_identidad', 'logo')
os.makedirs(OUT, exist_ok=True)
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'

PAPER, INK, GRAPHITE, FOG, READOUT = '#F4F3EF', '#0F0F0F', '#5E5E5A', '#DCDBD5', '#FF5A36'

# ---------- isotipo [•] en una grilla de 100 de alto ----------
H = 100          # alto de los corchetes
S = 12           # trazo
ARM = 24         # largo de los brazos horizontales
INNER = 64       # aire entre corchetes
DOT = 26         # diámetro del punto
W = S + INNER + S + 0  # ancho total = trazo + aire + trazo (los brazos van hacia adentro)
W = 2 * S + INNER

def isotipo(x, y, k, ink, dot, h_=None, s_=None, arm_=None, inner_=None, dot_=None):
    """Devuelve elementos SVG del isotipo con origen arriba-izq (x,y) y escala k."""
    h0 = h_ or H; s0 = s_ or S; a0 = arm_ or ARM; i0 = inner_ or INNER; d0 = dot_ or DOT
    s, a, h = s0 * k, a0 * k, h0 * k
    w = (2 * s0 + i0) * k
    def bracket(left):
        if left:
            d = (f'M{x+a},{y} H{x} V{y+h} H{x+a} V{y+h-s} H{x+s} V{y+s} H{x+a} Z')
        else:
            X = x + w
            d = (f'M{X-a},{y} H{X} V{y+h} H{X-a} V{y+h-s} H{X-s} V{y+s} H{X-a} Z')
        return f'<path d="{d}" fill="{ink}"/>'
    cx, cy, r = x + w / 2, y + h / 2, d0 * k / 2
    return bracket(True) + bracket(False) + f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{dot}"/>'

# ---------- wordmark «tare» con contornos de Inter Display SemiBold ----------
f = TTFont(FONT); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
XH = f['OS/2'].sxHeight
TRACK = -0.025 * upm

def wordmark(x, baseline, size, ink, texto='tare'):
    k = size / upm; out = []; pen_x = 0.0
    for ch in texto:
        gn = cmap[ord(ch)]; g = gs[gn]
        sp = SVGPathPen(gs)
        tp = TransformPen(sp, (k, 0, 0, -k, x + pen_x * k, baseline))
        g.draw(tp)
        out.append(f'<path d="{sp.getCommands()}" fill="{ink}"/>')
        pen_x += g.width + TRACK
    width = (pen_x - TRACK) * k
    return ''.join(out), width

def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{rect}{body}</svg>'

def guardar(nombre, contenido, png_w=None):
    p = os.path.join(OUT, nombre + '.svg'); open(p, 'w').write(contenido)
    if png_w:
        subprocess.run(['rsvg-convert', '-w', str(png_w), p, '-o', os.path.join(OUT, nombre + '.png')], check=True)

pad = 40
# isotipo solo
for nom, ink, dot, bg in (('tare-isotipo', INK, READOUT, None), ('tare-isotipo-paper', PAPER, READOUT, None),
                          ('tare-isotipo-mono-ink', INK, INK, None), ('tare-isotipo-mono-paper', PAPER, PAPER, None)):
    guardar(nom, svg(W + 2 * pad, H + 2 * pad, isotipo(pad, pad, 1, ink, dot), bg), 1200)

# wordmark solo: x-height = 0.62 del alto del isotipo
size = (H * 0.62) / (XH / upm)
for nom, ink in (('tare-wordmark', INK), ('tare-wordmark-paper', PAPER)):
    body, ww = wordmark(pad, pad + 100, size, ink)
    guardar(nom, svg(ww + 2 * pad, 100 + 2 * pad, body), 1600)

# lockup horizontal: [•] + tare, la base del wordmark alineada con la base del isotipo
# en el lockup el isotipo se adapta al wordmark: mismo trazo que las astas, alto = 1,32 x-height, centrado en la x-height
xh = XH / upm * size
LH, LS, LA, LI, LD = xh * 1.32, 12, 18, 44, 20
LW = 2 * LS + LI
gap = 30
def lockup(ink, dot):
    base = pad + H
    top = base - xh / 2 - LH / 2
    b2, ww = wordmark(pad + LW + gap, base, size, ink)
    return isotipo(pad, top, 1, ink, dot, LH, LS, LA, LI, LD) + b2, LW + gap + ww + 2 * pad
for nom, ink, dot in (('tare-lockup', INK, READOUT), ('tare-lockup-paper', PAPER, READOUT)):
    body, tw = lockup(ink, dot)
    guardar(nom, svg(tw, H + 2 * pad, body), 2400)

# ícono de app 1024: fondo tinta, corchetes papel, punto readout
IC = 1024; k = 420 / H
x0 = (IC - W * k) / 2; y0 = (IC - H * k) / 2
icon = f'<rect width="{IC}" height="{IC}" rx="230" fill="{INK}"/>' + isotipo(x0, y0, k, PAPER, READOUT)
guardar('tare-app-icon', svg(IC, IC, icon), 1024)
icon_sq = f'<rect width="{IC}" height="{IC}" fill="{INK}"/>' + isotipo(x0, y0, k, PAPER, READOUT)
guardar('tare-app-icon-cuadrado', svg(IC, IC, icon_sq), 1024)
icon_l = f'<rect width="{IC}" height="{IC}" rx="230" fill="{PAPER}"/>' + isotipo(x0, y0, k, INK, READOUT)
guardar('tare-app-icon-claro', svg(IC, IC, icon_l), 1024)
print('ok', W, H, round(size, 1))
