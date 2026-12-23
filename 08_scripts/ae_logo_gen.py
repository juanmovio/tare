#!/usr/bin/env python3
"""Genera tare_ae_logo.jsx: un proyecto de After Effects editable con el logo animado (capas de forma).
Los contornos del wordmark salen de Inter Display SemiBold (fontTools) y se pasan a vértices y tangentes de AE."""
import os, json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'after', 'tare_ae_logo.jsx')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
f = TTFont('/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'); gs = f.getGlyphSet(); cmap = f.getBestCmap(); UPM = f['head'].unitsPerEm; XH = f['OS/2'].sxHeight
SIZE = 170; k = SIZE / UPM

def contornos(texto):
    paths = []; px = 0
    for ch in texto:
        g = gs[cmap[ord(ch)]]; rp = RecordingPen(); g.draw(TransformPen(rp, (k, 0, 0, -k, px * k, 0)))
        cur = None
        for op, pts in rp.value:
            if op == 'moveTo':
                cur = {'v': [list(pts[0])], 'i': [[0, 0]], 'o': [[0, 0]]}
            elif op == 'lineTo':
                cur['v'].append(list(pts[0])); cur['i'].append([0, 0]); cur['o'].append([0, 0])
            elif op == 'curveTo':
                c1, c2, e = pts; last = cur['v'][-1]
                cur['o'][-1] = [c1[0] - last[0], c1[1] - last[1]]
                cur['v'].append(list(e)); cur['i'].append([c2[0] - e[0], c2[1] - e[1]]); cur['o'].append([0, 0])
            elif op in ('closePath', 'endPath'):
                v = cur['v']
                if len(v) > 1 and abs(v[0][0] - v[-1][0]) < 1e-6 and abs(v[0][1] - v[-1][1]) < 1e-6:
                    cur['i'][0] = cur['i'][-1]; v.pop(); cur['i'].pop(); cur['o'].pop()
                paths.append(cur); cur = None
        px += g.width - 0.025 * UPM
    return paths, (px + 0.025 * UPM) * k

paths, WW = contornos('tare')
xh = XH / UPM * SIZE
LH = xh * 1.32; LS = LH * 0.14; LA = LH * 0.22; LI = LH * 0.52; LD = LH * 0.23
LW = 2 * LS + LI; GAP = SIZE * 0.25; TOTAL = LW + GAP + WW
X0 = (1920 - TOTAL) / 2; BASE = 540 + xh / 2; TOP = BASE - xh / 2 - LH / 2
data = dict(paths=paths, LH=LH, LS=LS, LA=LA, LW=LW, LD=LD, GAP=GAP, X0=X0, BASE=BASE, TOP=TOP, WW=WW)

JSX = r'''// tare — logo animado (generado por ae_logo_gen.py). Crea un proyecto nuevo, lo arma y lo guarda.
var D = __DATA__;
var OUT = "D:/Desktop/Claude/tare/04_motion/ae/";
var fld = new Folder(OUT); if (!fld.exists) fld.create();
app.newProject();
var comp = app.project.items.addComp("tare-logo-2d", 1920, 1080, 1, 7, 30);
comp.bgColor = [15/255, 15/255, 15/255];
var INK = [15/255, 15/255, 15/255], PAPER = [244/255, 243/255, 239/255], READ = [1, 90/255, 54/255], GRAPH = [141/255, 140/255, 134/255];
var bg = comp.layers.addSolid(INK, "fondo tinta", 1920, 1080, 1); bg.locked = true;
function forma(nombre){ var l = comp.layers.addShape(); l.name = nombre; l.property("Transform").property("Position").setValue([0,0]); l.property("Transform").property("Anchor Point").setValue([0,0]); return l; }
function addPath(grp, verts, inT, outT){
  var p = grp.property("Contents").addProperty("ADBE Vector Shape - Group");
  var s = new Shape(); s.vertices = verts; s.inTangents = inT; s.outTangents = outT; s.closed = true;
  p.property("Path").setValue(s); return p; }
function addFill(grp, col){ var f = grp.property("Contents").addProperty("ADBE Vector Graphic - Fill"); f.property("Color").setValue(col); f.property("Fill Rule").setValue(2); return f; }
function grupo(layer, nombre){ var g = layer.property("Contents").addProperty("ADBE Vector Group"); g.name = nombre; return g; }
function eoKeys(prop, t1, v1, t2, v2){ prop.setValueAtTime(t1, v1); prop.setValueAtTime(t2, v2);
  var n = prop.numKeys; var din = []; var dout = []; var dim = (v1 instanceof Array) ? (prop.propertyValueType == PropertyValueType.TwoD_SPATIAL || prop.propertyValueType == PropertyValueType.ThreeD_SPATIAL ? 1 : v1.length) : 1;
  for (var i = 0; i < dim; i++){ din.push(new KeyframeEase(0, 90)); dout.push(new KeyframeEase(0, 15)); }
  prop.setTemporalEaseAtKey(n-1, [new KeyframeEase(0,33)].concat(dout.slice(1)).slice(0,dim), dout);
  prop.setTemporalEaseAtKey(n, din, [new KeyframeEase(0,33)].concat(din.slice(1)).slice(0,dim)); }
// corchetes
function corchete(nombre, left){
  var l = forma(nombre); var g = grupo(l, nombre); var x = left ? D.X0 : D.X0 + D.LW; var y = D.TOP, h = D.LH, s = D.LS, a = D.LA;
  var v = left ? [[x+a,y],[x,y],[x,y+h],[x+a,y+h],[x+a,y+h-s],[x+s,y+h-s],[x+s,y+s],[x+a,y+s]]
               : [[x-a,y],[x,y],[x,y+h],[x-a,y+h],[x-a,y+h-s],[x-s,y+h-s],[x-s,y+s],[x-a,y+s]];
  var z = []; for (var i = 0; i < v.length; i++) z.push([0,0]);
  addPath(g, v, z, z); addFill(g, PAPER);
  var pos = l.property("Transform").property("Position"); var off = left ? -260 : 260;
  eoKeys(pos, 0.1, [off,0], 0.8, [0,0]);
  var op = l.property("Transform").property("Opacity"); op.setValueAtTime(0.05, 0); op.setValueAtTime(0.4, 100);
  return l; }
corchete("corchete izq", true); corchete("corchete der", false);
// punto
var pl = forma("punto"); var pg = grupo(pl, "punto");
var el = pg.property("Contents").addProperty("ADBE Vector Shape - Ellipse"); el.property("Size").setValue([D.LD, D.LD]);
addFill(pg, READ);
var cx = D.X0 + D.LW/2, cy = D.TOP + D.LH/2;
pl.property("Transform").property("Anchor Point").setValue([0,0]); pl.property("Transform").property("Position").setValue([cx, cy]);
var sc = pl.property("Transform").property("Scale");
sc.setValueAtTime(0.7, [0,0]); sc.setValueAtTime(0.92, [118,118]); sc.setValueAtTime(1.05, [96,96]); sc.setValueAtTime(1.15, [100,100]);
// wordmark
var wl = forma("wordmark tare"); var wg = grupo(wl, "tare");
var ox = D.X0 + D.LW + D.GAP, oy = D.BASE;
for (var c = 0; c < D.paths.length; c++){
  var P = D.paths[c]; var vv = [];
  for (var j = 0; j < P.v.length; j++) vv.push([P.v[j][0] + ox, P.v[j][1] + oy]);
  addPath(wg, vv, P.i, P.o); }
addFill(wg, PAPER);
// revelado con máscara
var m = wl.property("Masks").addProperty("Mask"); var ms = new Shape();
function rect(w){ var x1 = ox - 6, x2 = ox - 6 + w, y1 = oy - 200, y2 = oy + 60; var r = new Shape(); r.vertices = [[x1,y1],[x2,y1],[x2,y2],[x1,y2]]; r.closed = true; return r; }
var mp = m.property("Mask Path"); mp.setValueAtTime(0.95, rect(1)); mp.setValueAtTime(1.6, rect(D.WW + 30));
var wp = wl.property("Transform").property("Position"); eoKeys(wp, 0.95, [0,8], 1.6, [0,0]);
// bajada
var tl = comp.layers.addText("ONLY WHAT'S YOURS."); tl.name = "bajada";
var td = tl.property("Source Text").value; td.resetCharStyle(); td.font = "Consolas"; td.fontSize = 24; td.fillColor = GRAPH; td.tracking = 180; td.justification = ParagraphJustification.CENTER_JUSTIFY;
tl.property("Source Text").setValue(td); tl.property("Transform").property("Position").setValue([960, D.BASE + 120]);
var to = tl.property("Transform").property("Opacity"); to.setValueAtTime(1.55, 0); to.setValueAtTime(2.0, 100);
// fundido de salida
var fo = comp.layers.addSolid(INK, "fundido salida", 1920, 1080, 1); var fop = fo.property("Transform").property("Opacity"); fop.setValueAtTime(6.2, 0); fop.setValueAtTime(7, 100);
comp.openInViewer();
app.project.save(new File(OUT + "tare-logo-2d.aep"));
// cola de render (para aerender)
var rq = app.project.renderQueue.items.add(comp);
try { rq.outputModule(1).applyTemplate("H.264 - Match Render Settings - 15 Mbps"); } catch(e) {}
rq.outputModule(1).file = new File(OUT + "tare-logo-2d-ae.mp4");
app.project.save();
"ok " + comp.numLayers;
'''
open(OUT, 'w', encoding='utf-8').write(JSX.replace('__DATA__', json.dumps(data)))
print(OUT, len(paths), round(WW, 1))
