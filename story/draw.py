"""Drawing helpers (cairo) shared by the story-reel engine."""
import math
import cairocffi as cairo

# ---------------- cairo helpers ----------------
def new(W=1080, H=1920):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    return s, c

def setsrc(c, f):
    if isinstance(f, cairo.Pattern):
        c.set_source(f); return
    if isinstance(f, tuple) and f and isinstance(f[0], str):
        if f[0] == "rad":
            _, cx, cy, r, stops = f; g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
        else:
            _, x0, y0, x1, y1, stops = f; g = cairo.LinearGradient(x0, y0, x1, y1)
        for o, col in stops:
            g.add_color_stop_rgba(o, *(v / 255 for v in col[:3]), col[3] / 255 if len(col) > 3 else 1)
        c.set_source(g); return
    c.set_source_rgba(*(v / 255 for v in f[:3]), f[3] / 255 if len(f) > 3 else 1)

def shape(c, build, fill=None, stroke=None, lw=0, double=None):
    build(c)
    if fill is not None:
        setsrc(c, fill); c.fill_preserve()
    if stroke is not None and lw:
        setsrc(c, stroke); c.set_line_width(lw)
        if double:
            c.stroke_preserve(); setsrc(c, double); c.set_line_width(lw * 0.38)
        c.stroke()
    c.new_path()

def E(x, y, rx, ry=None):
    ry = rx if ry is None else ry
    def b(c):
        c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    return b
def RR(x0, y0, x1, y1, r):
    def b(c):
        rr = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        c.new_sub_path()
        c.arc(x1 - rr, y0 + rr, rr, -math.pi / 2, 0); c.arc(x1 - rr, y1 - rr, rr, 0, math.pi / 2)
        c.arc(x0 + rr, y1 - rr, rr, math.pi / 2, math.pi); c.arc(x0 + rr, y0 + rr, rr, math.pi, 1.5 * math.pi); c.close_path()
    return b
def PL(pts, close=True):
    def b(c):
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        if close: c.close_path()
    return b
def PA(cmds):
    def b(c):
        for cm in cmds:
            if cm[0] == "M": c.move_to(*cm[1:])
            elif cm[0] == "L": c.line_to(*cm[1:])
            elif cm[0] == "C": c.curve_to(*cm[1:])
            elif cm[0] == "Z": c.close_path()
    return b
def LINE(pts): return PL(pts, close=False)
def ARC(x, y, r, a0, a1):
    def b(c): c.new_sub_path(); c.arc(x, y, r, math.radians(a0), math.radians(a1))
    return b
def capsule(c, p0, p1, w, fill, stroke=None, lw=0):
    shape(c, LINE([p0, p1]), None, fill, w)
    if stroke is not None and lw:
        pass

def dots_pattern(col=(0, 0, 0, 110), step=12, r=3.2):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, step, step); c = cairo.Context(s)
    setsrc(c, col); c.arc(step / 2, step / 2, r, 0, 2 * math.pi); c.fill()
    p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT); return p
def stripes_pattern(c1, c2, step=24, angle=0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, step, step); cc = cairo.Context(s)
    setsrc(cc, c1); cc.paint(); setsrc(cc, c2); cc.rectangle(0, 0, step / 2, step); cc.fill()
    p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT)
    m = cairo.Matrix(); m.rotate(angle); p.set_matrix(m); return p

