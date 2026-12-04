"""vecto — boîte à outils de dessin vectoriel (logos, glyphes, étiquettes, motifs).
Tout est un Path de courbes de Bézier cubiques, chaînable, transformable et combinable.
  from vecto import *
  a = leaf(300, 120, belly=.42, petiole=20).rotate(-22)
  m = union(text("Africa", MONT, 120, wght=800), a.translate(400, 0))
  d = Doc(1000, 1000, bg="#F8F1E5"); d.add(m, fill=lin("#2E8B57", "#0F3D2E")); d.save("x.svg"); d.png("x.png")
  sheet(lambda: m, "planche.png")   # couleur / mono / inversé à 512-128-48-16 px
Dépendances : numpy, fontTools, skia-pathops (pip install --user skia-pathops ; lancer SANS python -I).
"""
import math, random, os, subprocess, shutil, tempfile, html
import pathops
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen, DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
MONT, GLOOCK = os.path.join(FONTS, "Montserrat.ttf"), os.path.join(FONTS, "Gloock-Regular.ttf")
CHROME = shutil.which("chrome") or r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# ───────────── Path : M L C Q A Z, tout est converti en cubiques ─────────────
class Path:
    def __init__(s, cmds=None): s.c = list(cmds or []); s._p = (0, 0); s._s = (0, 0)
    def M(s, x, y): s.c.append(("M", (x, y))); s._p = s._s = (x, y); return s
    def L(s, x, y): s.c.append(("L", (x, y))); s._p = (x, y); return s
    def C(s, x1, y1, x2, y2, x, y): s.c.append(("C", (x1, y1), (x2, y2), (x, y))); s._p = (x, y); return s
    def Q(s, x1, y1, x, y):
        x0, y0 = s._p
        return s.C(x0 + 2/3*(x1-x0), y0 + 2/3*(y1-y0), x + 2/3*(x1-x), y + 2/3*(y1-y), x, y)
    def A(s, rx, ry, rot, large, sweep, x, y):
        for seg in _arc(s._p, rx, ry, rot, large, sweep, (x, y)): s.C(*seg)
        return s
    def Z(s): s.c.append(("Z",)); s._p = s._s; return s
    # transformations (renvoient un nouveau Path)
    def map(s, f):
        out = []
        for c in s.c: out.append((c[0],) + tuple(f(*p) for p in c[1:]))
        return Path(out)
    def matrix(s, a, b, c, d, e, f): return s.map(lambda x, y: (a*x + c*y + e, b*x + d*y + f))
    def translate(s, dx, dy=0): return s.matrix(1, 0, 0, 1, dx, dy)
    def scale(s, sx, sy=None, cx=0, cy=0):
        sy = sx if sy is None else sy; return s.matrix(sx, 0, 0, sy, cx - sx*cx, cy - sy*cy)
    def rotate(s, deg, cx=None, cy=None):
        if cx is None: cx, cy = s.center()
        t = math.radians(deg); co, si = math.cos(t), math.sin(t)
        return s.matrix(co, si, -si, co, cx - co*cx + si*cy, cy - si*cx - co*cy)
    def skew(s, ax=0, ay=0): return s.matrix(1, math.tan(math.radians(ay)), math.tan(math.radians(ax)), 1, 0, 0)
    def mirror(s, axis="x", at=None):
        x0, y0, x1, y1 = s.bbox(); m = at if at is not None else ((x0+x1)/2 if axis == "x" else (y0+y1)/2)
        return s.scale(-1, 1, m, 0) if axis == "x" else s.scale(1, -1, 0, m)
    def warp(s, f, steps=8):
        """Déformation libre f(x,y)->(x,y) : chaque segment est subdivisé pour suivre la courbure."""
        return Path(_subdivide(s.c, steps)).map(f)
    def __add__(s, o): return Path(s.c + o.c)
    def bbox(s):
        p = toskia(s); b = p.bounds; return b if b else (0, 0, 0, 0)
    def center(s): x0, y0, x1, y1 = s.bbox(); return ((x0+x1)/2, (y0+y1)/2)
    def fit(s, x, y, w, h, keep=True):
        x0, y0, x1, y1 = s.bbox(); sx, sy = w/max(x1-x0, 1e-9), h/max(y1-y0, 1e-9)
        if keep: sx = sy = min(sx, sy)
        p = s.translate(-x0, -y0).scale(sx, sy)
        bx, by, bx1, by1 = p.bbox(); return p.translate(x + (w-(bx1-bx))/2, y + (h-(by1-by))/2)
    def d(s, nd=2):
        f = lambda v: f"{round(v, nd):g}"; out = []
        for c in s.c:
            out.append(c[0] + (" ".join(f"{f(x)} {f(y)}" for x, y in c[1:]) if len(c) > 1 else ""))
        return " ".join(out)
    def points(s): return [p for c in s.c for p in c[1:]]

def _arc(p0, rx, ry, phi, fa, fs, p1):
    x1, y1 = p0; x2, y2 = p1
    if rx == 0 or ry == 0: return [(x1, y1, x2, y2, x2, y2)]
    phi = math.radians(phi); co, si = math.cos(phi), math.sin(phi)
    dx, dy = (x1-x2)/2, (y1-y2)/2; xp, yp = co*dx + si*dy, -si*dx + co*dy
    rx, ry = abs(rx), abs(ry); lam = xp**2/rx**2 + yp**2/ry**2
    if lam > 1: rx, ry = rx*math.sqrt(lam), ry*math.sqrt(lam)
    num = rx**2*ry**2 - rx**2*yp**2 - ry**2*xp**2; den = rx**2*yp**2 + ry**2*xp**2
    k = math.sqrt(max(0, num/den)) * (-1 if fa == fs else 1)
    cxp, cyp = k*rx*yp/ry, -k*ry*xp/rx
    cx, cy = co*cxp - si*cyp + (x1+x2)/2, si*cxp + co*cyp + (y1+y2)/2
    ang = lambda ux, uy, vx, vy: math.atan2(ux*vy - uy*vx, ux*vx + uy*vy)
    t1 = ang(1, 0, (xp-cxp)/rx, (yp-cyp)/ry); dt = ang((xp-cxp)/rx, (yp-cyp)/ry, (-xp-cxp)/rx, (-yp-cyp)/ry)
    if not fs and dt > 0: dt -= 2*math.pi
    if fs and dt < 0: dt += 2*math.pi
    n = max(1, math.ceil(abs(dt)/(math.pi/2))); d = dt/n; segs = []
    for i in range(n):
        a, b = t1 + i*d, t1 + (i+1)*d; t = 4/3*math.tan((b-a)/4)
        P = lambda th: (cx + rx*math.cos(th)*co - ry*math.sin(th)*si, cy + rx*math.cos(th)*si + ry*math.sin(th)*co)
        D = lambda th: (-rx*math.sin(th)*co - ry*math.cos(th)*si, -rx*math.sin(th)*si + ry*math.cos(th)*co)
        pa, pb, da, db = P(a), P(b), D(a), D(b)
        segs.append((pa[0]+t*da[0], pa[1]+t*da[1], pb[0]-t*db[0], pb[1]-t*db[1], pb[0], pb[1]))
    return segs

def _subdivide(cmds, n):
    out, cur = [], (0, 0)
    for c in cmds:
        if c[0] == "M": out.append(c); cur = c[1]; start = cur
        elif c[0] == "L":
            for i in range(1, n+1): t = i/n; out.append(("L", (cur[0]+(c[1][0]-cur[0])*t, cur[1]+(c[1][1]-cur[1])*t)))
            cur = c[1]
        elif c[0] == "C":
            p0, p1, p2, p3 = cur, *c[1:]
            for i in range(n):  # découpe de Casteljau en n morceaux
                t0, t1 = i/n, (i+1)/n; out.append(("C",) + _cubic_part(p0, p1, p2, p3, t0, t1)[1:])
            cur = p3
        else: out.append(c)
    return out

def _cubic_part(p0, p1, p2, p3, t0, t1):
    B = lambda t: tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))
    dB = lambda t: tuple(3*(1-t)**2*(b-a) + 6*(1-t)*t*(c-b) + 3*t**2*(d-c) for a, b, c, d in zip(p0, p1, p2, p3))
    h = (t1 - t0)/3; a, b = B(t0), B(t1); da, db = dB(t0), dB(t1)
    return (a, (a[0]+h*da[0], a[1]+h*da[1]), (b[0]-h*db[0], b[1]-h*db[1]), b)

# ───────────── Courbes libres ─────────────
def smooth(pts, closed=False, tension=1.0):
    """Courbe lisse qui PASSE par tous les points (Catmull-Rom → Bézier). tension 0 = droit, 1 = normal, >1 = plus rond."""
    P = Path().M(*pts[0]); n = len(pts); k = tension/6
    get = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n-1, i))])
    for i in range(n if closed else n-1):
        p0, p1, p2, p3 = get(i-1), get(i), get(i+1), get(i+2)
        P.C(p1[0] + (p2[0]-p0[0])*k, p1[1] + (p2[1]-p0[1])*k, p2[0] - (p3[0]-p1[0])*k, p2[1] - (p3[1]-p1[1])*k, *p2)
    return P.Z() if closed else P

def ribbon(spine, widths, tension=1.0, samples=80):
    """Trait calligraphique : épaisseur variable le long d'une colonne vertébrale.
    widths = nombre, liste (répartie sur la longueur) ou fonction t∈[0,1]→largeur. Bout pointu : largeur 0 à l'extrémité."""
    sp = smooth(spine, tension=tension); pts = _sample(sp, samples)
    W = widths if callable(widths) else (lambda t, w=widths: w) if isinstance(widths, (int, float)) else _interp(widths)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        t = i/(len(pts)-1); a, b = pts[max(0, i-1)], pts[min(len(pts)-1, i+1)]
        dx, dy = b[0]-a[0], b[1]-a[1]; m = math.hypot(dx, dy) or 1; nx, ny = -dy/m, dx/m; w = W(t)/2
        L.append((x + nx*w, y + ny*w)); R.append((x - nx*w, y - ny*w))
    return smooth(L + R[::-1], closed=True, tension=0.5)

def _interp(vals):
    def f(t):
        x = t*(len(vals)-1); i = min(int(x), len(vals)-2); u = x - i; u = u*u*(3-2*u)
        return vals[i]*(1-u) + vals[i+1]*u
    return f

def _sample(path, n):
    pts, cur = [], (0, 0)
    for c in path.c:
        if c[0] == "M": cur = c[1]; pts.append(cur)
        elif c[0] == "C":
            p0, p1, p2, p3 = cur, *c[1:]
            for i in range(1, 9):
                t = i/8; pts.append(tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*cc + t**3*d for a, b, cc, d in zip(p0, p1, p2, p3)))
            cur = p3
    # rééchantillonnage à pas constant
    acc = [0]
    for a, b in zip(pts, pts[1:]): acc.append(acc[-1] + math.dist(a, b))
    out, j = [], 0
    for k in range(n):
        s = acc[-1]*k/(n-1)
        while j < len(acc)-2 and acc[j+1] < s: j += 1
        u = (s - acc[j])/max(acc[j+1]-acc[j], 1e-9); a, b = pts[j], pts[j+1]
        out.append((a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u))
    return out

# ───────────── Formes ─────────────
def rect(x, y, w, h, r=0):
    if not r: return Path().M(x, y).L(x+w, y).L(x+w, y+h).L(x, y+h).Z()
    r = min(r, w/2, h/2)
    return (Path().M(x+r, y).L(x+w-r, y).A(r, r, 0, 0, 1, x+w, y+r).L(x+w, y+h-r).A(r, r, 0, 0, 1, x+w-r, y+h)
            .L(x+r, y+h).A(r, r, 0, 0, 1, x, y+h-r).L(x, y+r).A(r, r, 0, 0, 1, x+r, y).Z())
def ellipse(cx, cy, rx, ry): return Path().M(cx+rx, cy).A(rx, ry, 0, 0, 1, cx-rx, cy).A(rx, ry, 0, 0, 1, cx+rx, cy).Z()
def circle(cx, cy, r): return ellipse(cx, cy, r, r)
def polygon(cx, cy, r, n, rot=-90, round_=0):
    pts = [(cx + r*math.cos(math.radians(rot + 360*i/n)), cy + r*math.sin(math.radians(rot + 360*i/n))) for i in range(n)]
    return smooth(pts, True, round_) if round_ else _poly(pts)
def star(cx, cy, r1, r2, n=5, rot=-90, round_=0):
    pts = [(cx + (r1 if i % 2 == 0 else r2)*math.cos(math.radians(rot + 180*i/n)), cy + (r1 if i % 2 == 0 else r2)*math.sin(math.radians(rot + 180*i/n))) for i in range(2*n)]
    return smooth(pts, True, round_) if round_ else _poly(pts)
def _poly(pts):
    p = Path().M(*pts[0])
    for q in pts[1:]: p.L(*q)
    return p.Z()
def sparkle(cx, cy, r, pinch=.12):
    """Étincelle à 4 branches (pinch = finesse)."""
    k = r*pinch; return (Path().M(cx, cy-r).Q(cx+k, cy-k, cx+r, cy).Q(cx+k, cy+k, cx, cy+r).Q(cx-k, cy+k, cx-r, cy).Q(cx-k, cy-k, cx, cy-r).Z())

def leaf(length=300, width=110, belly=.45, tip=1.0, base=.35, asym=0.0, bend=0.0, petiole=0, petiole_w=6):
    """Feuille naturelle, base en (0,0), pointe vers le haut (y négatif).
    belly : position du ventre (0..1) · tip : étirement de la pointe · base : rondeur de la base
    asym : un côté plus large (-1..1) · bend : courbure de l'axe (en fraction de la longueur) · petiole : longueur de la tige."""
    L = length; wl, wr = width/2*(1+asym), width/2*(1-asym)
    y1 = -L*belly*(1 - .85*base); y2 = -L*(belly + (1-belly)*.5); k2 = min(1.0, 1/max(tip, .2))
    ax = lambda x, y: (x + bend*L*math.sin(math.pi*(-y)/L), y)   # axe courbé
    side = lambda w: [(w*1.33, y1), (w*1.33*k2, y2)]
    (a1, a2), (b1, b2) = side(wr), side(-wl)
    shape = Path().M(0, 0).C(*a1, *a2, 0, -L).C(*b2, *b1, 0, 0).Z().map(ax)
    if petiole: shape = union(shape, ribbon([(0, 0), (bend*L*.05, petiole*.5), (0, petiole)], [petiole_w*1.4, petiole_w]))
    return shape
def vein(length=300, width=8, bend=0.0):
    """Nervure centrale effilée (à soustraire d'une feuille pour un vrai trou)."""
    return ribbon([(bend*length*math.sin(math.pi*t), -length*t) for t in (.04, .25, .5, .75, .94)], lambda t: width*(1-t)**1.3*min(1, t*8) + .4)
def blob(cx, cy, r, n=9, wobble=.22, seed=1):
    """Forme organique douce (comme la forme verte El Rhema)."""
    rnd = random.Random(seed)
    pts = [(cx + r*(1+rnd.uniform(-wobble, wobble))*math.cos(2*math.pi*i/n), cy + r*(1+rnd.uniform(-wobble, wobble))*.78*math.sin(2*math.pi*i/n)) for i in range(n)]
    return smooth(pts, True, 1.0)
def wave(w, y, amp=40, phase=0, h=400, n=3):
    """Bande du bas en vague : courbe de largeur w à la hauteur y, remplie jusqu'à y+h."""
    pts = [(w*i/(n*2), y + amp*math.sin(phase + math.pi*i/n)) for i in range(n*2+1)]
    return smooth(pts).L(w, y+h).L(0, y+h).Z()
def wave_line(w, y, amp=40, phase=0, n=3, thick=12):
    pts = [(w*i/(n*2), y + amp*math.sin(phase + math.pi*i/n)) for i in range(n*2+1)]
    return ribbon(pts, thick, samples=120)
def arc_band(cx, cy, r, thick, a0, a1):
    """Bande en arc de cercle (pour sceaux, compteurs)."""
    ro, ri = r + thick/2, r - thick/2; pt = lambda rr, a: (cx + rr*math.cos(math.radians(a)), cy + rr*math.sin(math.radians(a)))
    large = 1 if abs(a1-a0) > 180 else 0
    return Path().M(*pt(ro, a0)).A(ro, ro, 0, large, 1, *pt(ro, a1)).L(*pt(ri, a1)).A(ri, ri, 0, large, 0, *pt(ri, a0)).Z()

# ───────────── Texte → tracés ─────────────
_fonts = {}
def _font(path, wght=None):
    k = (path, wght)
    if k not in _fonts:
        f = TTFont(path)
        if wght and "fvar" in f:
            from fontTools.varLib.instancer import instantiateVariableFont
            f = instantiateVariableFont(f, {"wght": wght})
        _fonts[k] = f
    return _fonts[k]
def text(s, font=GLOOCK, size=100, x=0, y=0, tracking=0, wght=None, anchor="start"):
    """Texte en tracés vectoriels (aucune police nécessaire à l'impression). tracking en 1/1000 em. anchor start|middle|end."""
    f = _font(font, wght); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm; k = size/upm
    out, adv = Path(), 0
    for ch in s:
        g = cmap.get(ord(ch))
        if not g: continue
        rp = DecomposingRecordingPen(gs); gs[g].draw(rp)   # décompose les accents et composites
        out += _from_rec(rp.value).matrix(k, 0, 0, -k, adv*k, 0)
        adv += f["hmtx"][g][0] + tracking*upm/1000
    w = (adv - tracking*upm/1000)*k; dx = {"start": 0, "middle": -w/2, "end": -w}[anchor]
    return out.translate(x + dx, y)
def text_on_circle(s, cx, cy, r, font=MONT, size=30, start=-90, tracking=100, wght=700, inside=False):
    """Texte qui suit un cercle (sceaux, tampons)."""
    f = _font(font, wght); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm; k = size/upm
    widths = [(f["hmtx"][cmap[ord(c)]][0] if ord(c) in cmap else 0)*k + tracking*size/1000 for c in s]
    a = math.radians(start); out = Path()
    for ch, w in zip(s, widths):
        g = text(ch, font, size, wght=wght, anchor="middle")
        ang = a + (w/2)/r; px, py = cx + r*math.cos(ang), cy + r*math.sin(ang)
        out += g.rotate(math.degrees(ang) + (90 if not inside else -90), 0, 0).translate(px, py); a += w/r
    return out
def _from_rec(rec):
    P = Path()
    for op, args in rec:
        if op == "moveTo": P.M(*args[0])
        elif op == "lineTo": P.L(*args[0])
        elif op == "curveTo": P.C(*args[0], *args[1], *args[2])
        elif op == "qCurveTo":
            for (c, e) in decomposeQuadraticSegment(args) if args[-1] is not None else []: P.Q(*c, *e)
        elif op in ("closePath", "endPath"): P.Z()
    return P

# ───────────── Booléens, contour, simplification (skia-pathops) ─────────────
def toskia(p):
    sp = pathops.Path(); pen = sp.getPen(); open_ = False
    for c in p.c:
        if c[0] == "M":
            if open_: pen.closePath()
            pen.moveTo(c[1]); open_ = True
        elif c[0] == "L": pen.lineTo(c[1])
        elif c[0] == "C": pen.curveTo(*c[1:])
        elif c[0] == "Z": pen.closePath(); open_ = False
    if open_: pen.endPath()
    return sp
def fromskia(sp):
    rp = RecordingPen(); sp.draw(rp); return _from_rec(rp.value)
def _op(op, paths):
    out = toskia(paths[0])
    for p in paths[1:]: out = pathops.op(out, toskia(p), op)
    return fromskia(out)
def union(*ps): return _op(pathops.PathOp.UNION, [p for p in ps if p.c])
def diff(a, *bs): return _op(pathops.PathOp.DIFFERENCE, [a, *bs])
def inter(a, *bs): return _op(pathops.PathOp.INTERSECTION, [a, *bs])
def xor(a, *bs): return _op(pathops.PathOp.XOR, [a, *bs])
def simplify(p): sp = toskia(p); sp.simplify(); return fromskia(sp)
def outline(p, width, cap="round", join="round", miter=4):
    """Transforme un trait en surface (contour → forme pleine)."""
    sp = toskia(p)
    C = {"butt": pathops.LineCap.BUTT_CAP, "round": pathops.LineCap.ROUND_CAP, "square": pathops.LineCap.SQUARE_CAP}[cap]
    J = {"miter": pathops.LineJoin.MITER_JOIN, "round": pathops.LineJoin.ROUND_JOIN, "bevel": pathops.LineJoin.BEVEL_JOIN}[join]
    sp.stroke(width, C, J, miter); sp.convertConicsToQuads(); sp.simplify(); return fromskia(sp)
def offset(p, d):
    """Grossit (d>0) ou amincit (d<0) une forme de d unités."""
    ring = outline(p, abs(d)*2)
    return union(p, ring) if d > 0 else diff(p, ring)

# ───────────── Répétitions ─────────────
def radial(p, n, cx, cy, start=0):
    out = Path()
    for i in range(n): out += p.rotate(start + 360*i/n, cx, cy)
    return out
def grid(p, nx, ny, dx, dy, stagger=0):
    out = Path()
    for j in range(ny):
        for i in range(nx): out += p.translate(i*dx + (stagger*dx if j % 2 else 0), j*dy)
    return out
def along(p, guide, n, rotate_=True, samples=200):
    """Répète p le long d'une courbe guide, orienté selon la tangente."""
    pts = _sample(guide, samples); out = Path()
    for i in range(n):
        k = round(i*(len(pts)-1)/max(n-1, 1)); a, b = pts[max(0, k-1)], pts[min(len(pts)-1, k+1)]
        ang = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])) if rotate_ else 0
        out += p.rotate(ang, 0, 0).translate(*pts[k])
    return out

# ───────────── Document SVG ─────────────
_gid = [0]
def _id(): _gid[0] += 1; return f"v{_gid[0]}"
def lin(*stops, angle=90):
    return ("lin", stops, angle)
def rad(*stops, cx=.5, cy=.5, r=.6):
    return ("rad", stops, (cx, cy, r))

class Doc:
    def __init__(s, w, h, bg=None):
        s.w, s.h, s.bg, s.defs, s.body = w, h, bg, [], []
    def _paint(s, p):
        if not isinstance(p, tuple): return p or "none"
        i = _id(); kind, stops, geo = p
        st = "".join(f'<stop offset="{k/(max(len(stops)-1,1))}" stop-color="{c}"/>' if isinstance(c, str) else f'<stop offset="{c[0]}" stop-color="{c[1]}" stop-opacity="{c[2] if len(c)>2 else 1}"/>' for k, c in enumerate(stops))
        if kind == "lin":
            a = math.radians(geo); x2, y2 = .5 + .5*math.cos(a), .5 + .5*math.sin(a)
            s.defs.append(f'<linearGradient id="{i}" x1="{1-x2}" y1="{1-y2}" x2="{x2}" y2="{y2}">{st}</linearGradient>')
        else:
            s.defs.append(f'<radialGradient id="{i}" cx="{geo[0]}" cy="{geo[1]}" r="{geo[2]}">{st}</radialGradient>')
        return f"url(#{i})"
    def add(s, p, fill="#0F3D2E", stroke=None, sw=1, opacity=1, blur=0, shadow=None, clip=None, rule="nonzero", extra=""):
        """shadow = (dx, dy, flou, couleur, opacité). clip = Path. blur = flou gaussien."""
        f, fl = s._paint(fill), []
        if blur or shadow:
            i = _id(); parts = f'<feGaussianBlur stdDeviation="{blur}"/>' if blur else ""
            if shadow: dx, dy, sd, col, op = shadow; parts += f'<feDropShadow dx="{dx}" dy="{dy}" stdDeviation="{sd}" flood-color="{col}" flood-opacity="{op}"/>'
            s.defs.append(f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%">{parts}</filter>'); fl.append(f'filter="url(#{i})"')
        if clip is not None:
            i = _id(); s.defs.append(f'<clipPath id="{i}"><path d="{clip.d()}"/></clipPath>'); fl.append(f'clip-path="url(#{i})"')
        st = f'stroke="{s._paint(stroke)}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
        s.body.append(f'<path d="{p.d()}" fill="{f}" fill-rule="{rule}" {st} opacity="{opacity}" {" ".join(fl)} {extra}/>'); return s
    def image(s, href, x, y, w, h, clip=None, opacity=1):
        c = ""
        if clip is not None: i = _id(); s.defs.append(f'<clipPath id="{i}"><path d="{clip.d()}"/></clipPath>'); c = f'clip-path="url(#{i})"'
        s.body.append(f'<image href="{html.escape(href)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" opacity="{opacity}" {c}/>'); return s
    def raw(s, svg): s.body.append(svg); return s
    def debug(s, p, color="#E33"):
        """Montre les points et poignées de Bézier (contrôle visuel)."""
        cur = (0, 0)
        for c in p.c:
            if c[0] == "C":
                s.body.append(f'<path d="M{cur[0]} {cur[1]} L{c[1][0]} {c[1][1]} M{c[3][0]} {c[3][1]} L{c[2][0]} {c[2][1]}" stroke="{color}" stroke-width="1" opacity=".6"/>')
                for q in c[1:3]: s.body.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="3" fill="none" stroke="{color}"/>')
            if len(c) > 1: cur = c[-1]; s.body.append(f'<circle cx="{cur[0]}" cy="{cur[1]}" r="4" fill="{color}"/>')
        return s
    def svg(s):
        bg = f'<rect width="{s.w}" height="{s.h}" fill="{s._paint(s.bg)}"/>' if s.bg else ""
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}"><defs>{"".join(s.defs)}</defs>{bg}{"".join(s.body)}</svg>'
    def save(s, path): open(path, "w", encoding="utf-8").write(s.svg()); return path
    def png(s, path, scale=1): return render(s.svg(), path, s.w, s.h, scale)

def render(svg, out, w, h, scale=1):
    tmp = os.path.join(tempfile.gettempdir(), f"vecto_{os.getpid()}.html")
    open(tmp, "w", encoding="utf-8").write(f'<!doctype html><html><body style="margin:0;background:transparent">{svg}</body></html>')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--default-background-color=00000000", f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                    f"--screenshot={os.path.abspath(out)}", "file:///" + tmp.replace("\\", "/")], capture_output=True)
    os.remove(tmp); return out

def sheet(mark, out, colors=("#0F3D2E", "#F28C28"), light="#F8F1E5", dark="#0F3D2E", sizes=(512, 128, 48, 16)):
    """Planche de test obligatoire : couleur sur clair / inversé sur foncé / mono noir, à 512-128-48-16 px."""
    p = mark() if callable(mark) else mark; x0, y0, x1, y1 = p.bbox(); W = sum(sizes) + 40*len(sizes) + 40
    d = Doc(W, 3*(sizes[0]+40) + 40, bg="#FFFFFF")
    for row, (bg, fill) in enumerate([(light, colors[0]), (dark, light), ("#FFFFFF", "#000000")]):
        x = 40; y = 40 + row*(sizes[0]+40); d.add(rect(20, y-20, W-40, sizes[0]+40-0, 0), fill=bg)
        for sz in sizes:
            d.add(p.fit(x, y + (sizes[0]-sz)/2, sz, sz), fill=fill); x += sz + 40
    return d.png(out)
