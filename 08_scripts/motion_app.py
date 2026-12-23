#!/usr/bin/env python3
"""tare: motion «el momento tare». 3D de Blender (8 s) + textos + música + efectos.
Uso: motion_app.py video3d.mp4 musica.mp3 carpeta_sfx salida.mp4 [--frames a,b,c]"""
import sys, os, subprocess
import numpy as np, cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motion_logo import glyph_paths, draw_rec, ramp, eo, eio, bracket
W, H, FPS = 1920, 1080, 30; DUR = 8.0; N = int(DUR * FPS)
INK = (15/255,)*3; GRAPH = (94/255, 94/255, 90/255); READ = (1, 90/255, 54/255)

def texto(cr, s, x, y, size, col, a, fuente='Inter Display', peso=cairo.FONT_WEIGHT_NORMAL, esp=0.0):
    cr.select_font_face(fuente, cairo.FONT_SLANT_NORMAL, peso); cr.set_font_size(size)
    if esp == 0:
        cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(s); return cr.text_extents(s)[4]
    for c in s:
        cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(c); x += cr.text_extents(c)[4] + esp

def capa(cr, t):
    X = 150
    # bloque 1: lo que dice el banco
    a1 = eo(ramp(t, 0.5, 1.1)) * (1 - ramp(t, 2.3, 2.7)); d1 = (1 - eo(ramp(t, 0.5, 1.1))) * 14
    if a1 > 0:
        texto(cr, 'YOUR BANK SAYS', X, 470 + d1, 20, GRAPH, a1, 'JetBrains Mono', esp=3.5)
        texto(cr, '$4,920.18', X - 4, 580 + d1, 96, INK, a1)
    # bloque 2: lo que es tuyo
    a2 = eo(ramp(t, 4.4, 5.0)) * (1 - ramp(t, 6.9, 7.3)); d2 = (1 - eo(ramp(t, 4.4, 5.0))) * 14
    if a2 > 0:
        texto(cr, 'ONLY THIS IS YOURS', X, 470 + d2, 20, GRAPH, a2, 'JetBrains Mono', esp=3.5)
        cr.set_source_rgba(*READ, a2); cr.arc(X + 8, 545 + d2, 9, 0, 6.2832); cr.fill()
        texto(cr, '$1,284.50', X + 34, 580 + d2, 96, INK, a2)
    # en el medio: el verbo
    a3 = eo(ramp(t, 2.6, 3.0)) * (1 - ramp(t, 4.1, 4.4))
    if a3 > 0:
        texto(cr, 'tare it.', X - 4, 580, 96, INK, a3)
    # cierre: lockup chico abajo a la izquierda
    a4 = eo(ramp(t, 7.0, 7.5))
    if a4 > 0:
        cr.save(); cr.translate(X, 960); cr.scale(0.42, 0.42)
        from motion_logo import GL, LW, GAP, LH, LS, LA, LD, xh
        cr.set_source_rgba(*INK, a4); top = -xh / 2 - LH / 2
        bracket(cr, 0, top, LH, LS, LA, True); bracket(cr, LW, top, LH, LS, LA, False)
        cr.set_source_rgba(*READ, a4); cr.arc(LW / 2, top + LH / 2, LD / 2, 0, 6.2832); cr.fill()
        cr.translate(LW + GAP, 0); cr.set_source_rgba(*INK, a4)
        for rec in GL: draw_rec(cr, rec); cr.fill()
        cr.restore()
        texto(cr, "ONLY WHAT'S YOURS.", W - 150 - 330, 960, 20, GRAPH, a4, 'JetBrains Mono', esp=3.5)

def main():
    v3d, mus, sfxd, sal = sys.argv[1:5]
    pruebas = [int(x) for x in sys.argv[sys.argv.index('--frames') + 1].split(',')] if '--frames' in sys.argv else []
    lee = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v3d, '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
    tmpv = sal + '.video.mp4'
    esc = None if pruebas else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                                 '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmpv], stdin=subprocess.PIPE)
    sup = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for i in range(N):
        b = lee.stdout.read(W * H * 4)
        if len(b) < W * H * 4: break
        if pruebas and i not in pruebas: continue
        fondo = np.frombuffer(b, np.uint8).reshape(H, W, 4)
        cr = cairo.Context(sup); cr.set_operator(cairo.OPERATOR_CLEAR); cr.paint(); cr.set_operator(cairo.OPERATOR_OVER)
        capa(cr, i / FPS); sup.flush()
        fg = np.frombuffer(sup.get_data(), np.uint8).reshape(H, W, 4); a = fg[:, :, 3:4].astype(np.uint16)
        out = (fondo.astype(np.uint16) * (255 - a) // 255 + fg).clip(0, 255).astype(np.uint8); out[:, :, 3] = 255
        if pruebas:
            import cv2; cv2.imwrite(f'{sal}_{i}.png', out[:, :, :3])
        else: esc.stdin.write(out.tobytes())
    if pruebas: return
    esc.stdin.close(); esc.wait()
    S = lambda n: os.path.join(sfxd, n)
    cues = [('sfx_whoosh_161021.mp3', 0.15, -16), ('sfx_letra_pop_suave_348820.mp3', 0.55, -12)]
    for k in range(9): cues.append(('sfx_letra_tecla_102918.mp3', 2.45 + k * 0.2, -20))   # el número baja
    cues += [('sfx_letra_sub_boom_627605.mp3', 4.35, -12), ('sfx_letra_pop_suave_348820.mp3', 4.42, -6), ('sfx_letra_tap4_183899.mp3', 7.05, -12)]
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmpv, '-ss', '18', '-i', mus]
    for n, _, _ in cues: cmd += ['-i', S(n)]
    fil = [f'[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.8,afade=t=out:st={DUR-1.2}:d=1.2,volume=-11dB[m]']
    for j, (_, st, db) in enumerate(cues): fil.append(f'[{j+2}:a]adelay={int(st*1000)}|{int(st*1000)},volume={db}dB[s{j}]')
    fil.append('[m]' + ''.join(f'[s{j}]' for j in range(len(cues))) + f'amix=inputs={len(cues)+1}:normalize=0,alimiter=limit=0.9,loudnorm=I=-16:TP=-1.5[a]')
    cmd += ['-filter_complex', ';'.join(fil), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), sal]
    subprocess.run(cmd, check=True); os.remove(tmpv)

if __name__ == '__main__':
    main()
