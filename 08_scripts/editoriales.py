#!/usr/bin/env python3
"""tare: piezas editoriales para Behance (HTML de 1920 de ancho, exportadas a PNG @2x y PDF).
Uso: editoriales.py [ids...]. Salida en ../05_behance/"""
import os, sys, re
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '05_behance')
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '01_identidad', 'logo')

def svg_inline(nombre, ancho):
    s = open(os.path.join(LOGO, nombre + '.svg')).read()
    return re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{ancho}" style="display:block"', s, count=1)

CSS = """
@font-face{font-family:Inter;src:url(../fonts/Inter-Regular.otf);font-weight:400}
@font-face{font-family:Inter;src:url(../fonts/Inter-Medium.otf);font-weight:500}
@font-face{font-family:Inter;src:url(../fonts/Inter-SemiBold.otf);font-weight:600}
@font-face{font-family:InterD;src:url(../fonts/InterDisplay-Light.otf);font-weight:300}
@font-face{font-family:InterD;src:url(../fonts/InterDisplay-Regular.otf);font-weight:400}
@font-face{font-family:InterD;src:url(../fonts/InterDisplay-SemiBold.otf);font-weight:600}
@font-face{font-family:Mono;src:url(../fonts/JetBrainsMono-Regular.ttf);font-weight:400}
@font-face{font-family:Mono;src:url(../fonts/JetBrainsMono-Medium.ttf);font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#777}
.p{position:relative;width:1920px;overflow:hidden;font-family:Inter;font-feature-settings:"tnum" 1;-webkit-font-smoothing:antialiased}
.paper{background:#F4F3EF;color:#0F0F0F}.ink{background:#0F0F0F;color:#F4F3EF}.fog{background:#E9E8E2;color:#0F0F0F}
.a{position:absolute}
.mono{font-family:Mono;font-weight:500;letter-spacing:.12em;text-transform:uppercase;font-size:15px}
.g{color:#5E5E5A}.ink .g{color:#8D8C86}
.h1{font:300 120px/0.98 InterD;letter-spacing:-.045em}
.h2{font:300 76px/1.02 InterD;letter-spacing:-.035em}
.h3{font:400 40px/1.15 InterD;letter-spacing:-.02em}
.body{font:400 21px/1.6 Inter;max-width:520px}
.r{color:#FF5A36}
.dot{display:inline-block;width:13px;height:13px;border-radius:50%;background:#FF5A36;margin-right:14px;vertical-align:1px}
.rule{height:1px;background:#DCDBD5}.ink .rule{background:#2A2A28}
img.full{position:absolute;left:0;top:0;width:1920px;display:block}
"""

def pieza(nombre, alto, clase, cuerpo):
    html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>tare · {nombre}</title><style>{CSS}</style></head><body><div class="p {clase}" id="p" style="height:{alto}px">{cuerpo}</div></body></html>'
    open(os.path.join(B, f'tare-{nombre}.html'), 'w').write(html)
    return nombre, alto

P = []
# 01 PORTADA (render dedicado con aire a la izquierda)
P.append(pieza('01-portada', 1200, 'ink', f'''
<img class="full" src="img/tare-00-portada.jpg" style="height:1200px;object-fit:cover">
<div class="a mono g" style="left:120px;top:120px">Brand identity · App design · 3D · Motion</div>
<div class="a" style="left:120px;top:440px">{svg_inline('tare-lockup-paper', 600)}</div>
<div class="a h3" style="left:126px;top:740px;color:#F4F3EF">only what's yours.</div>
<div class="a mono g" style="left:120px;bottom:110px">Juan Manuel Movio — 2026</div>
<div class="a mono" style="right:120px;bottom:110px;color:#F4F3EF;opacity:.8">Personal finance app · Concept</div>
'''))
# 02 CONCEPTO
P.append(pieza('02-concepto', 1200, 'paper', '''
<div class="a mono g" style="left:120px;top:120px">01 — The idea</div>
<div class="a h1" style="left:120px;top:250px">Your bank says<br>$4,920.</div>
<div class="a h1" style="left:120px;top:520px">Only <span class="r">$1,284</span><br>is yours.</div>
<div class="a" style="left:1180px;top:250px;width:620px">
 <div class="mono">tare /tɛər/ <span class="g">· noun</span></div>
 <div class="h3" style="margin-top:22px">The weight of the container, deducted to find the net weight of what's inside.</div>
 <div class="rule" style="margin:48px 0"></div>
 <div class="body">On a scale, the tare button zeroes out the bowl so you only see what you put in it. Money works the same way. Your balance includes rent, bills, subscriptions and savings: money that is already spoken for.</div>
 <div class="body" style="margin-top:24px">tare takes it off first and shows a single number: what you can actually spend. No dashboards, no noise. One number, and calm.</div>
</div>
<div class="a mono g" style="left:120px;bottom:110px">Insight: the problem isn't knowing how much you have — it's believing you have more.</div>
'''))
# 03 LOGO + CONSTRUCCION
H, S, ARM, INNER, DOT = 100, 12, 24, 64, 26
k = 5.2; ox, oy = 1240, 300
W = 2 * S + INNER
def bpath(left):
    x = ox; y = oy; a = ARM * k; s = S * k; h = H * k; w = W * k
    if left: return f'M{x+a},{y} H{x} V{y+h} H{x+a} V{y+h-s} H{x+s} V{y+s} H{x+a} Z'
    X = x + w; return f'M{X-a},{y} H{X} V{y+h} H{X-a} V{y+h-s} H{X-s} V{y+s} H{X-a} Z'
def dim(x1, y1, x2, y2, txt, tx, ty, anchor='middle'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#FF5A36" stroke-width="1.5"/><text x="{tx}" y="{ty}" font-family="Mono" font-size="15" fill="#FF5A36" text-anchor="{anchor}" letter-spacing="1.5">{txt}</text>'
grid = ''.join(f'<line x1="{ox-80}" y1="{oy+i*k*10}" x2="{ox+W*k+80}" y2="{oy+i*k*10}" stroke="#DCDBD5" stroke-width="1"/>' for i in range(11))
grid += ''.join(f'<line x1="{ox+i*k*11}" y1="{oy-60}" x2="{ox+i*k*11}" y2="{oy+H*k+60}" stroke="#DCDBD5" stroke-width="1"/>' for i in range(9))
cx, cy = ox + W * k / 2, oy + H * k / 2
cons = f'''<svg class="a" style="left:0;top:0" width="1920" height="1200" viewBox="0 0 1920 1200">{grid}
<path d="{bpath(True)}" fill="#0F0F0F"/><path d="{bpath(False)}" fill="#0F0F0F"/>
<circle cx="{cx}" cy="{cy}" r="{DOT*k/2}" fill="#FF5A36"/>
<circle cx="{cx}" cy="{cy}" r="{DOT*k/2+14}" fill="none" stroke="#FF5A36" stroke-width="1" stroke-dasharray="4 5"/>
{dim(ox-40, oy, ox-40, oy+H*k, '', 0, 0)}<text x="{ox-56}" y="{cy}" font-family="Mono" font-size="15" fill="#FF5A36" text-anchor="end">100</text>
{dim(ox, oy+H*k+40, ox+S*k, oy+H*k+40, '12', ox+S*k/2, oy+H*k+66)}
{dim(ox, oy-30, ox+ARM*k, oy-30, '24', ox+ARM*k/2, oy-42)}
{dim(ox+S*k, cy+DOT*k/2+70, ox+S*k+INNER*k, cy+DOT*k/2+70, '64', cx, cy+DOT*k/2+96)}
{dim(cx-DOT*k/2, cy-DOT*k/2-34, cx+DOT*k/2, cy-DOT*k/2-34, 'Ø 26', cx, cy-DOT*k/2-46)}
</svg>'''
P.append(pieza('03-logo', 1200, 'paper', f'''
<div class="a mono g" style="left:120px;top:120px">02 — Logo</div>
<div class="a" style="left:120px;top:250px">{svg_inline('tare-lockup', 640)}</div>
<div class="a" style="left:120px;top:560px;width:640px">
 <div class="h3">The brackets are the container — what tare takes off. The dot is the net: what's left, and yours.</div>
 <div class="body" style="margin-top:30px">The mark is the same sign the app uses to frame your number. Brackets match the wordmark's stem weight and sit centered on its x-height. The wordmark is set in Inter Display SemiBold, always lowercase, tracked −2.5%.</div>
</div>
{cons}
<div class="a mono g" style="left:1240px;top:{oy+H*k+130}px">Grid · height 100 · stroke 12 · arm 24 · counter 64 · dot 26</div>
'''))
# 04 COLOR + TIPO
sw = [('Paper', '#F4F3EF', '244 243 239', 'Background', '#0F0F0F', True), ('Ink', '#0F0F0F', '15 15 15', 'Text · dark mode', '#F4F3EF', False),
      ('Graphite', '#5E5E5A', '94 94 90', 'Secondary text', '#F4F3EF', False), ('Fog', '#DCDBD5', '220 219 213', 'Lines · surfaces', '#0F0F0F', True),
      ('Readout', '#FF5A36', '255 90 54', 'Only what\'s yours', '#0F0F0F', False)]
sws = ''.join(f'''<div class="a" style="left:{120+i*340}px;top:250px;width:320px;height:420px;background:{c};color:{tc};{'border:1px solid #2A2A28;' if n=='Ink' else ''}">
<div class="a" style="left:28px;top:28px;font:400 34px InterD;letter-spacing:-.02em">{n}</div>
<div class="a mono" style="left:28px;bottom:84px;font-size:14px;opacity:.8">{c}</div>
<div class="a mono" style="left:28px;bottom:58px;font-size:14px;opacity:.6">RGB {rgb}</div>
<div class="a mono" style="left:28px;bottom:28px;font-size:14px;opacity:.6">{rol}</div></div>''' for i, (n, c, rgb, rol, tc, _) in enumerate(sw))
P.append(pieza('04-color-tipo', 1500, 'ink', f'''
<div class="a mono g" style="left:120px;top:120px">03 — Color</div>
<div class="a mono g" style="right:120px;top:120px">One rule: readout only marks what's yours.</div>
{sws}
<div class="a rule" style="left:120px;top:780px;width:1680px"></div>
<div class="a mono g" style="left:120px;top:840px">04 — Type</div>
<div class="a" style="left:120px;top:920px;width:560px"><div style="font:300 150px/1 InterD;letter-spacing:-.05em">Aa</div><div class="h3" style="margin-top:26px">Inter Display</div><div class="mono g" style="margin-top:12px">Light · Regular · SemiBold — headlines, numbers, wordmark</div></div>
<div class="a" style="left:700px;top:920px;width:520px"><div style="font:400 150px/1 Inter;letter-spacing:-.04em">Aa</div><div class="h3" style="margin-top:26px">Inter</div><div class="mono g" style="margin-top:12px">Regular · Medium · SemiBold — interface, tabular figures</div></div>
<div class="a" style="left:1280px;top:920px;width:520px"><div style="font:400 120px/1.25 Mono;letter-spacing:-.02em">0.00</div><div class="h3" style="margin-top:26px">JetBrains Mono</div><div class="mono g" style="margin-top:12px">Medium — labels and data, like a scale's readout</div></div>
<div class="a" style="left:120px;bottom:100px;font:300 64px InterD;letter-spacing:-.03em"><span class="dot" style="width:16px;height:16px"></span>$1,284.50 <span class="g" style="font-size:34px">yours until payday</span></div>
'''))
# 05 UI GRID
ids = ['onboarding', 'today', 'tare', 'add', 'subs', 'week', 'today-dark', 'lock', 'splash']
cap = ['Onboarding', 'Today', 'The tare', 'Add expense', 'Subscriptions', 'Week', 'Today · dark', 'Lock screen', 'Splash']
cells = ''.join(f'''<div class="a" style="left:{120+(i%5)*340}px;top:{260+(i//5)*760}px;width:300px">
<img src="../02_app/pantallas/{d}.png" style="width:300px;border-radius:38px;display:block;box-shadow:0 30px 60px rgba(0,0,0,.10)">
<div class="mono g" style="margin-top:22px;font-size:13px">{str(i+1).zfill(2)} · {c}</div></div>''' for i, (d, c) in enumerate(zip(ids, cap)))
P.append(pieza('05-interfaz', 1860, 'fog', f'''
<div class="a mono g" style="left:120px;top:120px">05 — Interface</div>
<div class="a mono g" style="right:120px;top:120px">One number. Everything else is the tare.</div>
{cells}
<div class="a" style="left:1480px;top:1040px;width:320px"><div class="h3">Calm by default.</div><div class="body" style="margin-top:20px;font-size:18px">The home screen answers one question. Breakdowns, subscriptions and weekly notes are one tap away, never in the way.</div></div>
'''))
# 06..10 MOCKUPS a sangre con texto mínimo
def mock(nom, img, clase, titulo, sub, lado='left', top=110, color_t=None):
    pos = f'left:120px' if lado == 'left' else 'right:120px;text-align:right'
    return pieza(nom, 1200, clase, f'''<img class="full" src="img/{img}" style="height:1200px;object-fit:cover">
<div class="a" style="{pos};top:{top}px"><div class="mono g">{sub}</div><div class="h2" style="margin-top:18px;{('color:'+color_t) if color_t else ''}">{titulo}</div></div>''')
P.append(mock('06-heroe', 'tare-01-heroe-v2.jpg', 'paper', 'One number,<br>and calm.', '06 — App'))
P.append(mock('07-trio', 'tare-02-trio-cenital-v2.jpg', 'fog', 'Light, dark,<br>and the week.', '07 — Screens', 'right', 90))
P.append(mock('08-fila', 'tare-05-fila-pantallas-v2.jpg', 'paper', '', '08 — Flow'))
P.append(pieza('09-icono', 1200, 'paper', f'''<img class="full" src="img/tare-04-icono-3d-v3.jpg" style="height:1200px;object-fit:cover">
<div class="a" style="left:120px;top:110px"><div class="mono g">09 — App icon</div><div class="h2" style="margin-top:18px">[•] in your<br>pocket.</div></div>
<div class="a" style="right:120px;bottom:110px;display:flex;gap:28px;align-items:flex-end">
<img src="../01_identidad/logo/tare-app-icon.png" style="width:180px"><img src="../01_identidad/logo/tare-app-icon-claro.png" style="width:120px"><img src="../01_identidad/logo/tare-app-icon.png" style="width:72px"></div>'''))
P.append(mock('10-bloqueo', 'tare-06-bloqueo-v2.jpg', 'fog', 'Payday, handled.', '10 — Notifications', 'left', 110))
# 12 MOTION (cuadros de los dos videos)
P.append(pieza('10b-motion', 1500, 'ink', '''
<div class="a mono g" style="left:120px;top:120px">11 — Motion</div>
<div class="a mono g" style="right:120px;top:120px">Blender · Cycles · 30 fps</div>
<img class="a" src="img/motion/logo_2.3.jpg" style="left:120px;top:220px;width:830px">
<img class="a" src="img/motion/logo_6.8.jpg" style="left:970px;top:220px;width:830px;outline:1px solid #2A2A28">
<div class="a mono g" style="left:120px;top:705px">Logo — the container closes, the net drops in.</div>
<img class="a" src="img/motion/app_0.9.jpg" style="left:120px;top:800px;width:543px">
<img class="a" src="img/motion/app_3.2.jpg" style="left:688px;top:800px;width:543px">
<img class="a" src="img/motion/app_5.5.jpg" style="left:1257px;top:800px;width:543px">
<div class="a mono g" style="left:120px;top:1135px">App — $4,920.18 becomes $1,284.50. The tare happens on screen.</div>
<div class="a h2" style="left:120px;top:1240px">Watch it move.</div>
'''))
# 11 CIERRE
P.append(pieza('11-cierre', 1080, 'ink', f'''
<div class="a" style="left:50%;top:400px;transform:translateX(-50%)">{svg_inline('tare-lockup-paper', 520)}</div>
<div class="a mono g" style="left:0;width:1920px;text-align:center;top:640px">only what's yours.</div>
<div class="a mono g" style="left:120px;bottom:100px">Juan Manuel Movio · Multimedia designer · Buenos Aires</div>
<div class="a mono g" style="right:120px;bottom:100px">Concept project · 2026</div>'''))

if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    pedidos = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        for nom, alto in P:
            if pedidos and not any(nom.startswith(x) for x in pedidos): continue
            pg = b.new_page(viewport={'width': 1920, 'height': alto}, device_scale_factor=2)
            f = os.path.abspath(os.path.join(B, f'tare-{nom}.html'))
            pg.goto('file://' + f); pg.wait_for_timeout(500)
            pg.locator('#p').screenshot(path=f.replace('.html', '.png'))
            pg.pdf(path=f.replace('.html', '.pdf'), width='1920px', height=f'{alto}px', print_background=True, page_ranges='1')
            pg.close(); print(nom)
        b.close()
