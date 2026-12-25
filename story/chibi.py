"""Chibi style: tiny round bodies, wobbly hand-drawn outline, pastel colours, big emotion FX."""
import math
import numpy as np
from draw import shape, E, RR, PL, PA, LINE, ARC, setsrc

INK = (74, 54, 50)
BOIL = [0.0]
def n(t, s):
    s = s + BOIL[0]
    return 0.6 * math.sin(3 * t + s) + 0.4 * math.sin(7 * t + 2.3 * s)

def wE(x, y, rx, ry=None, s=0.0, amp=2.2, N=90):
    ry = rx if ry is None else ry
    pts = [(x + (rx + amp * n(t, s)) * math.cos(t), y + (ry + amp * n(t, s)) * math.sin(t))
           for t in np.linspace(0, 2 * math.pi, N, endpoint=False)]
    return PL(pts)

def wP(pts, s=0.0, amp=1.8, k=10, close=True):
    out = []
    seq = pts + ([pts[0]] if close else [])
    for i in range(len(seq) - 1):
        (x0, y0), (x1, y1) = seq[i], seq[i + 1]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        for j in range(k):
            u = j / k; o = amp * n(u * 6 + i, s)
            out.append((x0 + dx * u + nx * o, y0 + dy * u + ny * o))
    if not close: out.append(seq[-1])
    return PL(out, close)

def blob(c, x, y, rx, ry, fill, s=0.0, lw=7):
    shape(c, wE(x, y, rx, ry, s), fill, INK, lw)

def sparkle(c, x, y, r, col=(255, 214, 90)):
    pts = []
    for i in range(8):
        a = i / 8 * 2 * math.pi - math.pi / 2; rr = r if i % 2 == 0 else r * 0.32
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    shape(c, PL(pts), col, INK, 3)

def heart(c, x, y, r, col=(255, 120, 150)):
    shape(c, PA([("M", x, y + r * 0.9), ("C", x - r * 1.4, y - r * 0.1, x - r * 0.6, y - r * 1.1, x, y - r * 0.35),
                 ("C", x + r * 0.6, y - r * 1.1, x + r * 1.4, y - r * 0.1, x, y + r * 0.9), ("Z",)]), col, INK, 3)

def drop(c, x, y, r, col=(150, 205, 255)):
    shape(c, PA([("M", x, y - r * 1.6), ("C", x - r, y - r * 0.2, x - r, y + r, x, y + r), ("C", x + r, y + r, x + r, y - r * 0.2, x, y - r * 1.6), ("Z",)]), col, INK, 3)

SK = (240, 190, 152); HAIR = (70, 52, 48); HOOD = (130, 214, 206); JEAN = (130, 150, 210)

def c_rahul(c, x, y, mood="cry", pose="idle", hop=0, blink=False, talk=0.0, halo=False, ring=True, look=0.0):
    y = y - hop
    # legs + shoes
    for sx in (-1, 1):
        shape(c, wP([(x + sx * 26 - 18, y - 110), (x + sx * 26 + 18, y - 110), (x + sx * 26 + 16, y - 26), (x + sx * 26 - 16, y - 26)], s=sx), JEAN, INK, 6)
        blob(c, x + sx * 32, y - 20, 34, 18, (255, 150, 140), s=sx * 2, lw=6)
    # body
    blob(c, x, y - 175, 98, 92, HOOD, s=1.3)
    shape(c, wP([(x - 44, y - 170), (x + 44, y - 170), (x + 38, y - 130), (x - 38, y - 130)], s=4), (110, 194, 186), INK, 4)
    # arms
    arms = {"idle": ((-92, -190, -118, -120), (92, -190, 118, -120)), "cry": ((-92, -190, -126, -128), (92, -190, 126, -128)),
            "phone": ((-80, -190, -40, -250), (80, -200, 112, -128)), "cheer": ((-86, -200, -150, -330), (86, -200, 150, -330)), "thumbs": ((-92, -190, -118, -120), (86, -200, 150, -290))}[pose]
    hands = []
    for (x0, y0, x1, y1), sx in zip(arms, (-1, 1)):
        shape(c, LINE([(x + x0, y + y0), (x + x1, y + y1)]), None, INK, 42)
        shape(c, LINE([(x + x0, y + y0), (x + x1, y + y1)]), None, HOOD, 30)
        hands.append((x + x1, y + y1))
    # head
    hx, hy = x, y - 420
    for sx in (-1, 1): blob(c, hx + sx * 168, hy + 20, 22, 30, SK, s=sx * 3, lw=6)
    blob(c, hx, hy, 172, 158, SK, s=0.7)
    hair = [(hx - 168, hy - 30), (hx - 168, hy - 92), (hx - 120, hy - 150), (hx - 30, hy - 168), (hx + 70, hy - 162), (hx + 146, hy - 116),
            (hx + 170, hy - 50), (hx + 164, hy - 22), (hx + 128, hy - 84), (hx + 70, hy - 98), (hx + 30, hy - 80), (hx - 20, hy - 108),
            (hx - 80, hy - 92), (hx - 132, hy - 70)]
    shape(c, wP(hair, s=2.2, amp=2.5), HAIR, INK, 7)
    shape(c, PA([("M", hx - 4, hy - 166), ("C", hx + 20, hy - 232, hx + 86, hy - 220, hx + 62, hy - 178)]), None, INK, 16)
    shape(c, PA([("M", hx - 4, hy - 166), ("C", hx + 20, hy - 232, hx + 86, hy - 220, hx + 62, hy - 178)]), None, HAIR, 8)
    ex = 64; ey = hy + 40
    for sx in (-1, 1):
        shape(c, wE(hx + sx * 110, ey + 52, 30, 16, s=sx), (255, 150, 160, 170))
    if mood == "cry":
        for sx in (-1, 1):
            shape(c, LINE([(hx + sx * ex - 30, ey - 6), (hx + sx * ex, ey + 6), (hx + sx * ex + 30, ey - 6)]), None, INK, 8)
            for k in range(3):
                shape(c, PA([("M", hx + sx * (ex + 8), ey + 6), ("C", hx + sx * (ex + 70 + k * 30), ey - 40 - k * 20, hx + sx * (ex + 140 + k * 40), ey + 10, hx + sx * (ex + 150 + k * 45), ey + 120 + k * 40)]), None, (120, 180, 245), 16 - k * 3)
                shape(c, PA([("M", hx + sx * (ex + 8), ey + 6), ("C", hx + sx * (ex + 70 + k * 30), ey - 40 - k * 20, hx + sx * (ex + 140 + k * 40), ey + 10, hx + sx * (ex + 150 + k * 45), ey + 120 + k * 40)]), None, (190, 226, 255), 7 - k * 1.5)
                drop(c, hx + sx * (ex + 150 + k * 45), ey + 140 + k * 40, 10)
        for i, (dx, dy) in enumerate(((-150, -40), (150, -60), (-200, 30), (190, 20))): drop(c, hx + dx, ey + dy, 14)
        shape(c, wP([(hx - 50, ey + 74), (hx - 25, ey + 60), (hx, ey + 74), (hx + 25, ey + 60), (hx + 50, ey + 74), (hx + 30, ey + 108), (hx - 30, ey + 108)], s=3), (190, 70, 80), INK, 6)
    else:
        lk = look * 8
        for sx in (-1, 1):
            X = hx + sx * ex
            if blink and mood != "happy":
                shape(c, LINE([(X - 26, ey + 4), (X + 26, ey + 4)]), None, INK, 8)
            elif mood == "happy":
                shape(c, ARC(X, ey + 10, 26, 200, 340), None, INK, 9)
            elif mood == "shock":
                shape(c, E(X, ey, 34, 38), (255, 255, 255)); shape(c, E(X, ey, 34, 38), None, INK, 6)
                shape(c, E(X + lk * 0.5, ey + 2, 7), INK)
            else:
                shape(c, E(X, ey, 26, 30), (255, 255, 255)); shape(c, E(X, ey, 26, 30), None, INK, 6)
                shape(c, E(X + 4 + lk, ey + 6, 10), INK); shape(c, E(X + lk, ey, 3.5), (255, 255, 255))
            if mood == "worried": shape(c, LINE([(hx + sx * 30, ey - 58), (hx + sx * 92, ey - 40)]), None, INK, 8)
            elif mood == "shock": shape(c, ARC(X, ey - 40, 34, 210, 330), None, INK, 8)
            elif mood == "neutral": shape(c, ARC(X, ey - 30, 30, 220, 320), None, INK, 7)
            elif mood == "confident": shape(c, LINE([(hx + sx * 28, ey - 48), (hx + sx * 90, ey - 56)]), None, INK, 8)
        if talk > 0:
            shape(c, wE(hx, ey + 86, 24, 8 + 22 * talk, s=1), (190, 70, 80), INK, 6)
        elif mood == "happy":
            shape(c, PA([("M", hx - 46, ey + 62), ("C", hx - 30, ey + 118, hx + 30, ey + 118, hx + 46, ey + 62), ("Z",)]), (190, 70, 80), INK, 6)
            shape(c, E(hx, ey + 96, 20, 9), (255, 140, 150))
        elif mood == "shock":
            shape(c, wE(hx, ey + 90, 22, 28, s=2), (190, 70, 80), INK, 6)
        elif mood == "worried":
            shape(c, wP([(hx - 40, ey + 80), (hx - 20, ey + 66), (hx, ey + 80), (hx + 20, ey + 66), (hx + 40, ey + 80)], s=2, close=False), None, INK, 7)
        elif mood == "confident":
            shape(c, PA([("M", hx - 34, ey + 74), ("C", hx - 10, ey + 96, hx + 30, ey + 92, hx + 44, ey + 66)]), None, INK, 8)
        else:
            shape(c, ARC(hx, ey + 60, 28, 30, 150), None, INK, 7)
        if mood == "worried":
            drop(c, hx + 150, hy - 80, 16); drop(c, hx - 160, hy - 40, 12)
            for i in range(3): shape(c, LINE([(hx - 70 + i * 34, hy - 150), (hx - 70 + i * 34, hy - 112)]), None, (120, 130, 220), 6)
    for hxp, hyp in hands: blob(c, hxp, hyp, 24, 24, SK, s=hxp * 0.01, lw=6)
    if pose == "phone":
        px, py = hands[0][0] + 24, hands[0][1] - 30
        shape(c, RR(px - 34, py - 58, px + 34, py + 58, 14), (90, 90, 110), INK, 6)
        shape(c, RR(px - 25, py - 46, px + 25, py + 46, 8), (200, 230, 255))
        blob(c, hands[0][0], hands[0][1], 24, 24, SK, s=1, lw=6)
        if ring:
            for i in (1, 2): shape(c, ARC(px, py, 64 + i * 22, 300, 60), None, (255, 190, 80), 7)
            for i, (dx, dy) in enumerate(((150, -10), (175, 30))): shape(c, LINE([(px + dx, py + dy - 30), (px + dx + 8, py + dy)]), None, (255, 120, 110), 8)
    if pose == "thumbs":
        tx, ty = hands[1]
        shape(c, wP([(tx - 10, ty - 10), (tx - 8, ty - 64), (tx + 10, ty - 64), (tx + 12, ty - 10)], s=3), SK, INK, 5)
    if halo:
        shape(c, E(hx, hy - 210, 90, 22), None, (255, 200, 60), 12); shape(c, E(hx, hy - 210, 90, 22), None, (255, 236, 150), 4)

KUR = (252, 246, 232); VEST = (255, 186, 110); SKS = (244, 196, 160)

def c_scammer(c, x, y, talk=0.0, t=0.0):
    PUR, PURD = (128, 104, 168), (92, 74, 128)
    for sx in (-1, 1):
        shape(c, wP([(x + sx * 28 - 18, y - 110), (x + sx * 28 + 18, y - 110), (x + sx * 28 + 16, y - 26), (x + sx * 28 - 16, y - 26)], s=sx), (70, 70, 90), INK, 6)
        blob(c, x + sx * 34, y - 20, 34, 18, (60, 60, 70), s=sx, lw=6)
    blob(c, x, y - 180, 104, 96, PUR, s=2.4)
    shape(c, LINE([(x + 90, y - 200), (x + 150, y - 300), (x + 120, y - 380)]), None, INK, 42)
    shape(c, LINE([(x + 90, y - 200), (x + 150, y - 300), (x + 120, y - 380)]), None, PUR, 30)
    shape(c, LINE([(x - 92, y - 190), (x - 118, y - 120)]), None, INK, 42); shape(c, LINE([(x - 92, y - 190), (x - 118, y - 120)]), None, PUR, 30)
    blob(c, x - 118, y - 110, 24, 24, (210, 170, 140), s=3, lw=6)
    hx, hy = x, y - 420
    blob(c, hx, hy - 6, 186, 176, PURD, s=1.1)          # hood
    blob(c, hx, hy + 20, 136, 124, (52, 42, 72), s=0.4)   # shadowed face
    for sx in (-1, 1):
        shape(c, PA([("M", hx + sx * 56 - 26, hy + 14), ("C", hx + sx * 56 - 10, hy - 8, hx + sx * 56 + 14, hy - 8, hx + sx * 56 + 28, hy + 8), ("C", hx + sx * 56 + 10, hy + 22, hx + sx * 56 - 12, hy + 24, hx + sx * 56 - 26, hy + 14), ("Z",)]), (255, 226, 90))
        shape(c, LINE([(hx + sx * 24, hy - 26), (hx + sx * 86, hy - 8)]), None, (255, 226, 90), 6)
    if talk > 0:
        shape(c, wE(hx, hy + 78, 34, 8 + 16 * talk, s=2), (255, 250, 240), INK, 4)
    else:
        shape(c, PA([("M", hx - 48, hy + 62), ("C", hx - 20, hy + 96, hx + 30, hy + 96, hx + 56, hy + 56), ("C", hx + 24, hy + 78, hx - 20, hy + 78, hx - 48, hy + 62), ("Z",)]), (255, 250, 240), INK, 4)
    px, py = x + 128, y - 410
    shape(c, RR(px - 30, py - 54, px + 30, py + 54, 12), (40, 40, 52), INK, 5)
    blob(c, x + 120, y - 380, 24, 24, (210, 170, 140), s=5, lw=6)


def c_sharma(c, x, y, mood="smug", talk=0.0, chai=True, blink=False):
    """Sharma ji (landlord / shopkeeper). moods: smug, shock, nervous, happy."""
    for sx in (-1, 1):
        shape(c, wP([(x + sx * 34 - 20, y - 90), (x + sx * 34 + 20, y - 90), (x + sx * 34 + 18, y - 24), (x + sx * 34 - 18, y - 24)], s=sx), KUR, INK, 6)
        blob(c, x + sx * 40, y - 18, 34, 16, (170, 120, 90), s=sx, lw=6)
    blob(c, x, y - 190, 150, 128, KUR, s=2.1)
    for sx in (-1, 1):
        shape(c, wP([(x + sx * 150, y - 210), (x + sx * 128, y - 120), (x + sx * 50, y - 70), (x + sx * 46, y - 300), (x + sx * 110, y - 290)], s=sx * 2), VEST, INK, 6)
    for i in range(3): blob(c, x, y - 270 + i * 55, 9, 9, (255, 214, 90), s=i, lw=3)
    if mood == "shock":       # both hands up
        for sx in (-1, 1):
            shape(c, LINE([(x + sx * 130, y - 250), (x + sx * 200, y - 380)]), None, INK, 40); shape(c, LINE([(x + sx * 130, y - 250), (x + sx * 200, y - 380)]), None, KUR, 28)
            blob(c, x + sx * 204, y - 392, 24, 24, SKS, s=sx + 3, lw=6)
    else:
        if chai:
            shape(c, LINE([(x - 130, y - 250), (x - 190, y - 210)]), None, INK, 40); shape(c, LINE([(x - 130, y - 250), (x - 190, y - 210)]), None, KUR, 28)
            shape(c, wP([(x - 236, y - 290), (x - 176, y - 290), (x - 184, y - 216), (x - 228, y - 216)], s=3), (215, 150, 100), INK, 5)
            blob(c, x - 200, y - 214, 24, 24, SKS, s=2, lw=6)
            for i in range(2): shape(c, PA([("M", x - 220 + i * 26, y - 304), ("C", x - 236 + i * 26, y - 334, x - 200 + i * 26, y - 352, x - 216 + i * 26, y - 382)]), None, (190, 190, 200), 6)
        else:
            shape(c, LINE([(x - 130, y - 250), (x - 120, y - 160)]), None, INK, 40); shape(c, LINE([(x - 130, y - 250), (x - 120, y - 160)]), None, KUR, 28)
            blob(c, x - 118, y - 150, 24, 24, SKS, s=5, lw=6)
        if mood == "nervous":   # scratching head
            shape(c, LINE([(x + 130, y - 250), (x + 190, y - 400), (x + 140, y - 560)]), None, INK, 40)
            shape(c, LINE([(x + 130, y - 250), (x + 190, y - 400), (x + 140, y - 560)]), None, KUR, 28)
        else:
            shape(c, LINE([(x + 130, y - 250), (x + 120, y - 160)]), None, INK, 40); shape(c, LINE([(x + 130, y - 250), (x + 120, y - 160)]), None, KUR, 28)
            blob(c, x + 118, y - 150, 24, 24, SKS, s=4, lw=6)
    hx, hy = x, y - 450
    for sx in (-1, 1): blob(c, hx + sx * 150, hy + 22, 20, 28, SKS, s=sx, lw=6)
    blob(c, hx, hy, 154, 142, SKS, s=1.7)
    shape(c, wE(hx - 56, hy - 96, 38, 14, s=1), (255, 236, 220))
    for dx in (-18, 0, 18): shape(c, PA([("M", hx + dx, hy - 140), ("C", hx + dx - 18, hy - 186, hx + dx + 28, hy - 196, hx + dx + 8, hy - 220)]), None, INK, 5)
    for sx in (-1, 1):
        blob(c, hx + sx * 134, hy - 18, 26, 40, (236, 236, 242), s=sx * 3, lw=5)
        ex, ey = hx + sx * 56, hy + 16
        shape(c, wE(ex, ey, 42, 40, s=sx), (255, 255, 255, 120), INK, 7)
        if blink or mood == "smug":
            shape(c, LINE([(ex - 24, ey), (ex + 24, ey)]), None, INK, 8)
            if mood == "smug": shape(c, ARC(ex, ey, 22, 10, 170), None, INK, 6)
        elif mood == "happy":
            shape(c, ARC(ex, ey + 8, 20, 200, 340), None, INK, 8)
        else:
            r = 7 if mood == "shock" else 10
            shape(c, E(ex, ey, 18, 20), (255, 255, 255)); shape(c, E(ex + (-3 if mood == "nervous" else 0), ey + 2, r), INK)
        lift = {"shock": 26, "nervous": 10}.get(mood, 0)
        shape(c, LINE([(hx + sx * 26, hy - 44 - lift - (12 if sx > 0 and mood == "smug" else 0)), (hx + sx * 86, hy - 54 - lift - (24 if sx > 0 and mood == "smug" else 0))]), None, (200, 200, 210), 12)
        shape(c, wE(hx + sx * 112, hy + 66, 24, 13, s=sx), (255, 150, 160, 150))
    shape(c, LINE([(hx - 12, hy + 16), (hx + 12, hy + 16)]), None, INK, 7)
    blob(c, hx, hy + 62, 22, 18, (226, 170, 132), s=2, lw=4)
    for sx in (-1, 1):
        shape(c, wP([(hx, hy + 82), (hx + sx * 50, hy + 70), (hx + sx * 100, hy + 86), (hx + sx * 118, hy + 62), (hx + sx * 116, hy + 104), (hx + sx * 60, hy + 116), (hx, hy + 104)], s=sx * 2), (246, 246, 250), INK, 5)
    if talk > 0:
        shape(c, wE(hx, hy + 128, 24, 6 + 16 * talk, s=2), (150, 50, 50), INK, 5)
    elif mood == "shock":
        shape(c, wE(hx, hy + 132, 20, 24, s=2), (150, 50, 50), INK, 5)
    elif mood == "nervous":
        shape(c, wP([(hx - 40, hy + 124), (hx + 40, hy + 124), (hx + 36, hy + 146), (hx - 36, hy + 146)], s=3), (255, 255, 255), INK, 5)
        shape(c, LINE([(hx - 38, hy + 135), (hx + 38, hy + 135)]), None, INK, 3)
        for i, (dx, dy) in enumerate(((-140, -90), (150, -60))): drop(c, hx + dx, hy + dy, 14)
    else:
        shape(c, PA([("M", hx - 18, hy + 124), ("C", hx + 8, hy + 134, hx + 36, hy + 126, hx + 46, hy + 108)]), None, INK, 7)
    if mood == "nervous":
        blob(c, x + 140, y - 574, 24, 24, SKS, s=6, lw=6)
    if mood in ("smug", "happy"):
        for (dx, dy, r) in ((-190, -150, 22), (196, -110, 18), (170, -210, 12)): sparkle(c, hx + dx, hy + dy, r)


# ---------------- Nyaya (AdalatIQ guide) — chibi version of mascot/nyaya.py v2 ----------------
NSK = (226, 174, 136); NHAIR = (28, 23, 23); NHAIR_HI = (70, 56, 56); BLAZER = (24, 24, 26); BLAZER2 = (40, 36, 36)
NCORAL = (232, 82, 58); NWHITE = (251, 247, 242); NSKIRT = (30, 27, 27)

def c_nyaya(c, x, y, mood="smile", pose="idle", talk=0.0, blink=False, look=0.0, hop=0):
    y = y - hop
    for sx in (-1, 1):  # legs + heels
        shape(c, wP([(x + sx * 24 - 14, y - 96), (x + sx * 24 + 14, y - 96), (x + sx * 24 + 12, y - 26), (x + sx * 24 - 12, y - 26)], s=sx), NSK, INK, 5)
        shape(c, wP([(x + sx * 28 - 26, y - 30), (x + sx * 28 + 26, y - 30), (x + sx * 28 + 22, y - 8), (x + sx * 28 - 30, y - 8)], s=sx + 2), BLAZER, INK, 5)
    shape(c, wP([(x - 70, y - 160), (x + 70, y - 160), (x + 60, y - 88), (x - 60, y - 88)], s=3), NSKIRT, INK, 6)
    # long hair behind (flows over her right shoulder = image left)
    shape(c, wP([(x - 150, y - 470), (x - 70, y - 470), (x - 60, y - 300), (x - 90, y - 200), (x - 150, y - 160), (x - 190, y - 240), (x - 170, y - 330)], s=5, amp=3), NHAIR, INK, 6)
    blob(c, x, y - 205, 104, 92, BLAZER, s=1.8)
    shape(c, wP([(x - 34, y - 296), (x + 34, y - 296), (x, y - 220)], s=2), NWHITE, INK, 4)
    shape(c, wP([(x - 26, y - 292), (x + 26, y - 292), (x + 10, y - 270), (x - 10, y - 270)], s=4), NCORAL, INK, 3)
    shape(c, wP([(x - 6, y - 272), (x + 6, y - 272), (x + 18, y - 228), (x + 4, y - 236)], s=6), NCORAL, INK, 3)
    shape(c, LINE([(x - 30, y - 290), (x - 6, y - 180)]), None, BLAZER2, 5); shape(c, LINE([(x + 30, y - 290), (x + 6, y - 180)]), None, BLAZER2, 5)
    shape(c, E(x, y - 176, 8), NCORAL)
    hx, hy = x, y - 440
    for sx in (-1, 1):
        blob(c, hx + sx * 160, hy + 26, 20, 28, NSK, s=sx * 3, lw=6)
        drop(c, hx + sx * 160, hy + 78, 9, NCORAL)
    blob(c, hx, hy, 164, 152, NSK, s=0.9)
    # side-swept fringe + crown
    fringe = [(hx - 168, hy + 30), (hx - 172, hy - 80), (hx - 120, hy - 146), (hx - 30, hy - 166), (hx + 70, hy - 160), (hx + 140, hy - 118),
              (hx + 168, hy - 40), (hx + 166, hy + 30), (hx + 140, hy - 20), (hx + 90, hy - 60), (hx + 20, hy - 92), (hx - 50, hy - 112),
              (hx - 110, hy - 108), (hx - 140, hy - 60)]
    shape(c, wP(fringe, s=4.2, amp=2.5), NHAIR, INK, 7)
    shape(c, PA([("M", hx - 60, hy - 140), ("C", hx - 10, hy - 158, hx + 60, hy - 150, hx + 110, hy - 110)]), None, NHAIR_HI, 9)
    ex, ey = 60, hy + 34
    for sx in (-1, 1): shape(c, wE(hx + sx * 104, ey + 50, 28, 14, s=sx), (255, 140, 140, 150))
    lk = look * 8
    for sx in (-1, 1):
        X = hx + sx * ex
        if blink or (mood == "wink" and sx > 0):
            shape(c, ARC(X, ey - 4, 22, 20, 160), None, INK, 8)
        elif mood == "happy":
            shape(c, ARC(X, ey + 10, 24, 200, 340), None, INK, 9)
        else:
            shape(c, E(X, ey, 25, 29), (255, 255, 255)); shape(c, E(X, ey, 25, 29), None, INK, 6)
            shape(c, E(X + 3 + lk, ey + 5, 11), (74, 42, 26)); shape(c, E(X + 3 + lk, ey + 5, 6), INK)
            shape(c, E(X + lk, ey - 1, 3.5), (255, 255, 255))
            shape(c, LINE([(X + sx * 22, ey - 12), (X + sx * 34, ey - 24)]), None, INK, 5)
        if mood == "serious": shape(c, LINE([(hx + sx * 30, ey - 44), (hx + sx * 86, ey - 54)]), None, NHAIR, 8)
        elif mood == "think": shape(c, ARC(X, ey - (22 if sx > 0 else 30), 30, 215, 325), None, NHAIR, 7)
        else: shape(c, ARC(X, ey - 28, 30, 215, 325), None, NHAIR, 7)
    if talk > 0:
        shape(c, wE(hx, ey + 82, 22, 8 + 20 * talk, s=1), (200, 66, 48), INK, 5)
    elif mood == "serious":
        shape(c, LINE([(hx - 22, ey + 80), (hx + 22, ey + 80)]), None, (184, 64, 44), 8)
    elif mood == "think":
        shape(c, PA([("M", hx - 20, ey + 84), ("C", hx - 4, ey + 76, hx + 12, ey + 76, hx + 26, ey + 88)]), None, (184, 64, 44), 7)
    else:
        shape(c, PA([("M", hx - 34, ey + 70), ("C", hx - 18, ey + 104, hx + 18, ey + 104, hx + 34, ey + 70), ("Z",)]), (200, 66, 48), INK, 5)
        shape(c, LINE([(hx - 26, ey + 76), (hx + 26, ey + 76)]), None, (255, 250, 245), 5)
    arms = {"idle": ((-96, -230, -118, -140), (96, -230, 118, -140)),
            "point": ((-96, -230, -118, -140), (96, -240, 214, -300)),
            "wave": ((-96, -230, -118, -140), (96, -240, 150, -380)),
            "hips": ((-96, -230, -134, -190), (96, -230, 134, -190)),
            "think": ((-96, -230, -118, -140), (80, -230, 34, -330))}[pose]
    hands = []
    for (x0, y0, x1, y1) in arms:
        shape(c, LINE([(x + x0, y + y0), (x + x1, y + y1)]), None, INK, 40)
        shape(c, LINE([(x + x0, y + y0), (x + x1, y + y1)]), None, BLAZER, 28)
        hands.append((x + x1, y + y1))
    for i, (hxp, hyp) in enumerate(hands):
        blob(c, hxp, hyp, 22, 22, NSK, s=i + 2, lw=6)
    if pose == "point":
        tx, ty = hands[1]
        shape(c, wP([(tx + 8, ty - 10), (tx + 62, ty - 22), (tx + 64, ty - 8), (tx + 10, ty + 6)], s=7), NSK, INK, 4)
    if pose == "wave":
        tx, ty = hands[1]
        for k in range(4): shape(c, LINE([(tx - 14 + k * 10, ty - 14), (tx - 18 + k * 12, ty - 44)]), None, NSK, 9)


# ---------------------------------------------------------------- Priya (Rahul's didi) + shadow figure
PSK = (238, 188, 150); PHAIR = (54, 38, 40); KURTA = (186, 160, 230); KURTA2 = (150, 124, 204); DUP = (255, 150, 170); SALW = (252, 240, 226)

def c_priya(c, x, y, mood="neutral", pose="idle", talk=0.0, blink=False, look=0.0, hop=0):
    y = y - hop
    for sx in (-1, 1):  # salwar legs + juttis
        shape(c, wP([(x + sx * 26 - 18, y - 100), (x + sx * 26 + 18, y - 100), (x + sx * 26 + 14, y - 26), (x + sx * 26 - 14, y - 26)], s=sx), SALW, INK, 5)
        blob(c, x + sx * 30, y - 18, 30, 15, (210, 90, 110), s=sx * 2, lw=5)
    # long braid behind, over image-left shoulder
    for i in range(5):
        blob(c, x - 128 + i * 2, y - 380 + i * 50, 30 - i * 2, 30, PHAIR, s=i + 1, lw=5)
    shape(c, wE(x - 120, y - 140, 14, 10, s=3), DUP, INK, 4)
    # kurta body (a-line)
    shape(c, wP([(x - 92, y - 270), (x + 92, y - 270), (x + 118, y - 96), (x - 118, y - 96)], s=1.6, amp=2.2), KURTA, INK, 7)
    shape(c, wP([(x - 30, y - 270), (x + 30, y - 270), (x, y - 220)], s=2), KURTA2, INK, 4)
    for i in range(3): shape(c, E(x, y - 200 + i * 30, 6), (255, 226, 120))
    # dupatta across the chest
    shape(c, wP([(x - 92, y - 262), (x - 60, y - 276), (x + 110, y - 150), (x + 96, y - 118)], s=4), DUP, INK, 5)
    arms = {"idle": ((-90, -250, -120, -150), (90, -250, 120, -150)),
            "phone": ((-80, -250, -10, -215), (90, -250, 120, -150)),
            "thumbs": ((-90, -250, -120, -150), (86, -255, 150, -330)),
            "hug": ((-90, -250, -40, -200), (90, -250, 40, -200)),
            "point": ((-90, -250, -120, -150), (92, -260, 210, -320))}[pose]
    hands = []
    for (x0, y0, x1, y1) in arms:
        shape(c, LINE([(x + x0, y + y0), (x + x1, y + y1)]), None, INK, 38)
        shape(c, LINE([(x + x0, y + y0), (x + x1, y + y1)]), None, KURTA, 26)
        hands.append((x + x1, y + y1))
    hx, hy = x, y - 440
    for sx in (-1, 1):
        blob(c, hx + sx * 158, hy + 26, 20, 28, PSK, s=sx * 3, lw=6)
        shape(c, E(hx + sx * 158, hy + 70, 9), (255, 210, 90), INK, 3)
    blob(c, hx, hy, 164, 152, PSK, s=0.8)
    hair = [(hx - 168, hy + 40), (hx - 172, hy - 70), (hx - 124, hy - 140), (hx - 30, hy - 168), (hx + 70, hy - 162), (hx + 142, hy - 116),
            (hx + 170, hy - 40), (hx + 166, hy + 40), (hx + 138, hy - 30), (hx + 70, hy - 96), (hx + 6, hy - 112), (hx - 4, hy - 100),
            (hx - 70, hy - 96), (hx - 138, hy - 30)]
    shape(c, wP(hair, s=5.1, amp=2.5), PHAIR, INK, 7)
    shape(c, LINE([(hx, hy - 166), (hx + 2, hy - 104)]), None, (120, 80, 80), 4)  # centre parting
    shape(c, E(hx, hy - 40, 9), (230, 70, 90))  # bindi
    ex, ey = 60, hy + 34
    for sx in (-1, 1): shape(c, wE(hx + sx * 104, ey + 50, 28, 14, s=sx), (255, 140, 150, 150))
    lk = look * 8
    for sx in (-1, 1):
        X = hx + sx * ex
        if blink and mood not in ("happy",):
            shape(c, ARC(X, ey - 4, 22, 20, 160), None, INK, 8)
        elif mood == "happy":
            shape(c, ARC(X, ey + 10, 24, 200, 340), None, INK, 9)
        elif mood == "scared":
            shape(c, E(X, ey, 32, 36), (255, 255, 255)); shape(c, E(X, ey, 32, 36), None, INK, 6)
            shape(c, E(X + lk * 0.6, ey + 2, 8), INK)
        else:
            shape(c, E(X, ey, 25, 29), (255, 255, 255)); shape(c, E(X, ey, 25, 29), None, INK, 6)
            shape(c, E(X + 3 + lk, ey + 5, 11), (74, 42, 26)); shape(c, E(X + 3 + lk, ey + 5, 6), INK)
            shape(c, E(X + lk, ey - 1, 3.5), (255, 255, 255))
        shape(c, LINE([(X + sx * 22, ey - 12), (X + sx * 34, ey - 24)]), None, INK, 5)  # lashes
        if mood in ("worried", "scared"): shape(c, LINE([(hx + sx * 30, ey - 60), (hx + sx * 88, ey - 42)]), None, PHAIR, 8)
        elif mood == "confident": shape(c, LINE([(hx + sx * 28, ey - 50), (hx + sx * 88, ey - 58)]), None, PHAIR, 8)
        else: shape(c, ARC(X, ey - 28, 30, 215, 325), None, PHAIR, 7)
    if talk > 0:
        shape(c, wE(hx, ey + 82, 22, 8 + 20 * talk, s=1), (200, 66, 70), INK, 5)
    elif mood == "happy":
        shape(c, PA([("M", hx - 34, ey + 70), ("C", hx - 18, ey + 108, hx + 18, ey + 108, hx + 34, ey + 70), ("Z",)]), (200, 66, 70), INK, 5)
    elif mood == "scared":
        shape(c, wE(hx, ey + 86, 18, 22, s=2), (200, 66, 70), INK, 5)
    elif mood == "worried":
        shape(c, wP([(hx - 34, ey + 84), (hx - 16, ey + 72), (hx, ey + 84), (hx + 16, ey + 72), (hx + 34, ey + 84)], s=2, close=False), None, INK, 6)
    elif mood == "confident":
        shape(c, PA([("M", hx - 30, ey + 74), ("C", hx - 8, ey + 94, hx + 26, ey + 90, hx + 38, ey + 68)]), None, INK, 7)
    else:
        shape(c, ARC(hx, ey + 58, 26, 30, 150), None, INK, 7)
    if mood == "worried": drop(c, hx + 150, hy - 80, 14)
    for i, (hxp, hyp) in enumerate(hands): blob(c, hxp, hyp, 22, 22, PSK, s=i + 2, lw=6)
    if pose == "phone":
        px, py = hands[0][0] + 24, hands[0][1] - 30
        shape(c, RR(px - 32, py - 56, px + 32, py + 56, 14), (90, 90, 110), INK, 6)
        shape(c, RR(px - 23, py - 44, px + 23, py + 44, 8), (200, 230, 255))
        blob(c, hands[0][0], hands[0][1], 22, 22, PSK, s=1, lw=6)
    if pose == "thumbs":
        tx, ty = hands[1]
        shape(c, wP([(tx - 10, ty - 10), (tx - 8, ty - 62), (tx + 10, ty - 62), (tx + 12, ty - 10)], s=3), PSK, INK, 5)


def c_shadow(c, x, y, t=0.0, phone=False):
    """A faceless, ominous silhouette (no comedy): dark hoodie and cap, two faint eyes."""
    D, D2 = (44, 40, 62), (62, 56, 86)
    sway = 6 * math.sin(t * 1.4)
    for sx in (-1, 1):
        shape(c, wP([(x + sx * 28 - 18, y - 110), (x + sx * 28 + 18, y - 110), (x + sx * 28 + 16, y - 26), (x + sx * 28 - 16, y - 26)], s=sx), D, INK, 6)
        blob(c, x + sx * 34, y - 20, 34, 18, (30, 28, 40), s=sx, lw=6)
    blob(c, x, y - 185, 108, 100, D2, s=2.1)
    for sx in (-1, 1):  # hands in pockets
        shape(c, LINE([(x + sx * 94, y - 200), (x + sx * 70, y - 140)]), None, INK, 42)
        shape(c, LINE([(x + sx * 94, y - 200), (x + sx * 70, y - 140)]), None, D2, 30)
    hx, hy = x + sway, y - 420
    blob(c, hx, hy, 170, 160, D, s=1.4)
    shape(c, wP([(hx - 176, hy - 40), (hx - 150, hy - 150), (hx, hy - 182), (hx + 150, hy - 150), (hx + 176, hy - 40)], s=3, close=True), (30, 28, 44), INK, 7)
    shape(c, wP([(hx + 60, hy - 60), (hx + 250, hy - 48), (hx + 240, hy - 20), (hx + 60, hy - 30)], s=4), (30, 28, 44), INK, 6)  # cap brim
    for sx in (-1, 1):
        shape(c, E(hx + sx * 54, hy + 30, 13, 9), (235, 235, 245, 220))
    if phone:
        px, py = x + 70, y - 160
        shape(c, RR(px - 30, py - 52, px + 30, py + 52, 12), (30, 30, 40), INK, 5)
        shape(c, RR(px - 22, py - 42, px + 22, py + 42, 6), (150, 220, 255, 200))
