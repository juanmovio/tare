#!/usr/bin/env python3
"""tare: motion del logo. 3D de Blender (0–5 s) → fundido → lockup 2D animado (5–7,5 s) + música y efectos.
Uso: motion_logo.py video3d.mp4 musica.mp3 carpeta_sfx salida.mp4 [--frames 30,160,...]"""
import sys, os, math, subprocess
import numpy as np, cairocffi as cairo
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen

W, H, FPS = 1920, 1080, 30
DUR = 7.5; N = int(DUR * FPS)
INK = (15/255, 15/255, 15/255); PAPER = (244/255, 243/255, 239/255); READ = (1.0, 90/255, 54/255); GRAPH = (141/255, 140/255, 134/255)
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
f = TTFont(FONT); gs = f.getGlyphSet(); cmap = f.getBestCmap(); UPM = f['head'].unitsPerEm; XH = f['OS/2'].sxHeight
def cl(x, a=0, b=1): return max(a, min(b, x))
def ramp(t, a, b): return cl((t - a) / (b - a))
def eo(x): return 1 - (1 - x) ** 3
def eio(x): return x * x * (3 - 2 * x)
def back(x, s=1.4): x -= 1; return x * x * ((s + 1) * x + s) + 1

def glyph_paths(texto, size):
    k = size / UPM; out = []; px = 0
    for ch in texto:
        g = gs[cmap[ord(ch)]]; rp = RecordingPen(); g.draw(TransformPen(rp, (k, 0, 0, -k, px * k, 0))); out.append(rp.value); px += g.width - 0.025 * UPM
    return out, (px + 0.025 * UPM) * k

def draw_rec(cr, rec):
    for op, pts in rec:
        if op == 'moveTo': cr.move_to(*pts[0])
        elif op == 'lineTo': cr.line_to(*pts[0])
        elif op == 'curveTo': cr.curve_to(*pts[0], *pts[1], *pts[2])
        elif op == 'qCurveTo':
            # convertir cuádricas (por si acaso) a cúbicas aproximadas
            cur = cr.get_current_point(); ps = list(pts)
            for i in range(len(ps) - 1):
                c = ps[i]; e = ps[i + 1] if i == len(ps) - 2 else ((ps[i][0] + ps[i + 1][0]) / 2, (ps[i][1] + ps[i + 1][1]) / 2)
                cr.curve_to(cur[0] + 2 / 3 * (c[0] - cur[0]), cur[1] + 2 / 3 * (c[1] - cur[1]), e[0] + 2 / 3 * (c[0] - e[0]), e[1] + 2 / 3 * (c[1] - e[1]), *e); cur = e
        elif op in ('closePath', 'endPath'): cr.close_path()

SIZE = 170
GL, WW = glyph_paths('tare', SIZE)
xh = XH / UPM * SIZE
LH, LS, LA, LI, LD = xh * 1.32, xh * 1.32 / 100 * 14, xh * 1.32 / 100 * 22, xh * 1.32 / 100 * 52, xh * 1.32 / 100 * 23
LW = 2 * LS + LI; GAP = SIZE * 0.25
TOTAL = LW + GAP + WW
X0 = (W - TOTAL) / 2; BASE = H / 2 + xh / 2

def bracket(cr, x, y, h, s, a, left):
    if left: pts = [(x + a, y), (x, y), (x, y + h), (x + a, y + h), (x + a, y + h - s), (x + s, y + h - s), (x + s, y + s), (x + a, y + s)]
    else: pts = [(x - a, y), (x, y), (x, y + h), (x - a, y + h), (x - a, y + h - s), (x - s, y + h - s), (x - s, y + s), (x - a, y + s)]
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path(); cr.fill()

def lockup_2d(cr, t):
    """t en segundos desde el inicio del tramo 2D."""
    top = BASE - xh / 2 - LH / 2
    # corchetes: se cierran desde afuera
    p = eo(ramp(t, 0.1, 0.75)); off = (1 - p) * 260
    cr.set_source_rgba(*PAPER, ramp(t, 0.05, 0.35))
    bracket(cr, X0 - off, top, LH, LS, LA, True)
    bracket(cr, X0 + LW + off, top, LH, LS, LA, False)
    # punto: aparece con rebote
    q = ramp(t, 0.7, 1.05)
    if q > 0:
        r = LD / 2 * back(q)
        cr.set_source_rgb(*READ); cr.arc(X0 + LW / 2, top + LH / 2, max(r, 0), 0, 2 * math.pi); cr.fill()
    # wordmark: se revela de izquierda a derecha con una máscara
    m = eio(ramp(t, 0.95, 1.6))
    if m > 0:
        cr.save(); cr.rectangle(X0 + LW + GAP - 5, 0, (WW + 20) * m, H); cr.clip()
        cr.translate(X0 + LW + GAP, BASE + (1 - m) * 8); cr.set_source_rgb(*PAPER)
        for rec in GL: draw_rec(cr, rec); cr.fill()
        cr.restore()
    a = ramp(t, 1.55, 2.0)
    if a > 0:
        cr.select_font_face('JetBrains Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(24)
        txt = "ONLY WHAT'S YOURS."; esp = 4.5
        ws = [cr.text_extents(c)[4] for c in txt]; tw = sum(ws) + esp * (len(txt) - 1)
        x = W / 2 - tw / 2; cr.set_source_rgba(*GRAPH, a)
        for c, w_ in zip(txt, ws): cr.move_to(x, BASE + 120 + (1 - a) * 10); cr.show_text(c); x += w_ + esp

def main():
    v3d, mus, sfxd, sal = sys.argv[1:5]
    pruebas = []
    if '--frames' in sys.argv: pruebas = [int(x) for x in sys.argv[sys.argv.index('--frames') + 1].split(',')]
    lee = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v3d, '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
    tmpv = sal + '.video.mp4'
    esc = None if pruebas else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                                 '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmpv], stdin=subprocess.PIPE)
    sup = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ultimo = None
    for i in range(N):
        t = i / FPS
        b = lee.stdout.read(W * H * 4) if i < 150 else b''
        if len(b) == W * H * 4: ultimo = np.frombuffer(b, np.uint8).reshape(H, W, 4).copy()
        if pruebas and i not in pruebas: continue
        fondo = ultimo.copy()
        # fundido a tinta entre 4,6 y 5,2 s, con un leve empuje digital del último cuadro
        fa = eio(ramp(t, 4.6, 5.2))
        if t > 5.0:
            fondo[:] = (15, 15, 15, 255)
        elif fa > 0:
            fondo = (fondo.astype(np.float32) * (1 - fa) + np.array([15, 15, 15, 255], np.float32) * fa).astype(np.uint8)
        cr = cairo.Context(sup); cr.set_operator(cairo.OPERATOR_CLEAR); cr.paint(); cr.set_operator(cairo.OPERATOR_OVER)
        if t >= 5.0: lockup_2d(cr, t - 5.0)
        sup.flush(); fg = np.frombuffer(sup.get_data(), np.uint8).reshape(H, W, 4)
        a = fg[:, :, 3:4].astype(np.uint16)
        out = (fondo.astype(np.uint16) * (255 - a) // 255 + fg).clip(0, 255).astype(np.uint8); out[:, :, 3] = 255
        if pruebas:
            import cv2; cv2.imwrite(f'{sal}_{i}.png', out[:, :, :3])
        else: esc.stdin.write(out.tobytes())
    if pruebas: return
    esc.stdin.close(); esc.wait(); lee.kill()
    # audio: música + efectos, música por debajo
    S = lambda n: os.path.join(sfxd, n)
    cues = [('sfx_whoosh_161021.mp3', 0.30, -14), ('sfx_whoosh_161021.mp3', 0.44, -16), ('sfx_letra_sub_boom_627605.mp3', 2.17, -10),
            ('sfx_letra_pop_suave_348820.mp3', 2.20, -8), ('sfx_whoosh_sub_384631.mp3', 4.55, -16), ('sfx_letra_tap4_183899.mp3', 5.55, -10),
            ('sfx_letra_pop_suave_348820.mp3', 5.75, -6), ('sfx_letra_tick_336779.mp3', 6.0, -18)]
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmpv, '-i', mus]
    for n, _, _ in cues: cmd += ['-i', S(n)]
    fil = [f'[1:a]atrim=0:{DUR},afade=t=in:st=0:d=0.8,afade=t=out:st={DUR-1.2}:d=1.2,volume=-11dB[m]']
    for j, (_, st, db) in enumerate(cues):
        fil.append(f'[{j+2}:a]adelay={int(st*1000)}|{int(st*1000)},volume={db}dB[s{j}]')
    fil.append('[m]' + ''.join(f'[s{j}]' for j in range(len(cues))) + f'amix=inputs={len(cues)+1}:normalize=0,alimiter=limit=0.9,loudnorm=I=-16:TP=-1.5[a]')
    cmd += ['-filter_complex', ';'.join(fil), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), sal]
    subprocess.run(cmd, check=True); os.remove(tmpv)

if __name__ == '__main__':
    main()
