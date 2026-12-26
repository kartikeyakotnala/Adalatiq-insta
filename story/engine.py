"""AdalatIQ story-reel engine (chibi style). See STORY.md for the script.json format.

  python3 story/engine.py tighten <ep>            # voice.mp3 + timings.json -> voice_tight.wav + timeline.json
  python3 story/engine.py stills  <ep> [beat:t ...]  # contact sheet of key frames -> <ep>/check/sheet.jpg
  python3 story/engine.py render  <ep>            # reel.mp4 (+ sound) in <ep>/
  python3 story/engine.py cover   <ep>            # cover.jpg
  python3 story/engine.py check   <ep>            # automated QA -> check.json, exits 1 on failure
  python3 story/engine.py all     <ep>            # tighten + render + cover + check
"""
import json, math, os, subprocess, sys
from pathlib import Path
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import chibi as C                     # noqa: E402
from draw import shape, setsrc, E, RR, PL, PA, LINE, ARC   # noqa: E402

W, H, FPS = 1080, 1920, 30
PB, PM = str(ROOT / "fonts/Poppins-Bold.ttf"), str(ROOT / "fonts/Poppins-Medium.ttf")
INK = C.INK; NAVY = (24, 34, 78); GOLD = (255, 186, 52); RED = (232, 70, 70); WHITE = (255, 255, 255); GREEN = (52, 168, 96)
STYLES = {"gold": (NAVY, GOLD), "red": (WHITE, RED), "navy": (WHITE, NAVY), "white": (NAVY, WHITE),
          "plain": (WHITE, None), "plain_gold": (GOLD, None), "plain_navy": (NAVY, None), "small": ((190, 196, 222), None)}
SAFE_Y = (200, 1700)

# ====================================================================== maths
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, s, d): return clamp((t - s) / d) if d > 0 else float(t >= s)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x): x = clamp(x); c1 = 2.0; return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2
def pop(t, s, d=0.32): return back(prog(t, s, d)) if t >= s else 0.0
def wave(t, f=1.0, a=1.0): return math.sin(t * f * 2 * math.pi) * a
def talkv(t): return 0.5 + 0.5 * math.sin(t * 24)
def blinking(t, seed=0.0): return ((t + seed) % 3.1) < 0.12

# ====================================================================== episode + timeline
STING_GAP = 1.3   # seconds of source audio (≈1.08s at 1.2x) held after the hook for the series card

class Episode:
    def __init__(self, d):
        self.dir = Path(d)
        self.script = json.loads((self.dir / "script.json").read_text())
        self.lines = {l["id"]: l for l in self.script["lines"]}
        tl = self.dir / "timeline.json"
        self.tl = json.loads(tl.read_text()) if tl.exists() else None
        if self.tl:
            self.lt = {l["id"]: l for l in self.tl["lines"]}
            self.total = self.tl["total"]
            self._beats()

    def _beats(self):
        bs = self.script["beats"]; self.bstart = []
        for k, b in enumerate(bs):
            self.bstart.append(0.0 if k == 0 else self.lt[b["lines"][0]]["start"] - b.get("lead", 0.0))
        self.bend = self.bstart[1:] + [self.total]
        self.sting = None
        sr = self.script.get("series")
        if sr and sr.get("after") in self.lt:
            ids = [l["id"] for l in self.tl["lines"]]; i = ids.index(sr["after"])
            t0 = self.lt[sr["after"]]["end"] + 0.03
            t1 = self.tl["lines"][i + 1]["start"] - 0.03 if i + 1 < len(ids) else t0 + 1.0
            self.sting = (t0, t1, sr.get("name", "AdalatIQ Awareness Series"), int(sr["ep"]))

    def speaking(self, who, t_abs):
        return self.mouth(who, t_abs) > 0.05

    def mouth(self, who, t_abs):
        """0..1 mouth opening for `who`: only while one of their lines plays AND the voice is audible."""
        if not any(l["speaker"] == who and l["start"] - 0.02 <= t_abs <= l["end"] + 0.02 for l in self.tl["lines"]): return 0.0
        if not hasattr(self, "_env"):
            p = self.dir / "voice_tight.wav"
            if not p.exists(): self._env = None
            else:
                a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                                                 capture_output=True, check=True).stdout, np.float32)
                n = len(a) // 80; e = np.sqrt(np.mean(a[: n * 80].reshape(n, 80) ** 2, axis=1))   # 100 Hz envelope
                self._env = e / (np.percentile(e[e > 0], 95) + 1e-9) if (e > 0).any() else e
        if self._env is None: return 0.6
        i = int(t_abs * 100)
        if i < 0 or i >= len(self._env): return 0.0
        v = float(self._env[i])
        return 0.0 if v < 0.12 else min(1.0, v * 1.3)

    def cue(self, c, k, missing=None):
        """Resolve a cue to seconds relative to beat k's start."""
        b0, d = self.bstart[k], self.bend[k] - self.bstart[k]
        if c is None: return 0.0
        if isinstance(c, (int, float)): return float(c)
        if isinstance(c, str):
            if c.startswith("end"): return d + float(c[3:] or 0)
            raise ValueError(f"bad cue {c}")
        l = self.lt[c["line"]]
        if c.get("end"): t = l["end"]
        elif "word" in c:
            idx = l["text"].find(c["word"])
            if idx < 0 or idx >= len(l["char_times"]):
                if missing is not None: missing.append(f'{c["line"]}: "{c["word"]}" not found')
                t = l["start"]
            else:
                t = l["char_times"][idx]
        else: t = l["start"]
        return t - b0 + c.get("offset", 0.0)

def squeeze_pauses(x, SR, min_gap=0.2, keep=0.09, rel_db=-38.0):
    """Shrink silences longer than min_gap inside a line to `keep` seconds. Returns (audio, time_map)."""
    hop = int(0.01 * SR); n = len(x) // hop
    if n < 10: return x, (lambda t: t)
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    thr = rms.max() * 10 ** (rel_db / 20)
    quiet = rms < thr
    cuts = []; i = 0                                   # (start_sample, end_sample) to remove
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if (j - i) * 0.01 > min_gap and i > 0 and j < n:
                keep_h = keep / 2
                cuts.append((int((i * 0.01 + keep_h) * SR), int((j * 0.01 - keep_h) * SR)))
            i = j
        else: i += 1
    if not cuts: return x, (lambda t: t)
    parts, last = [], 0
    for a, b in cuts: parts.append(x[last:a]); last = b
    parts.append(x[last:])
    removed = [(a / SR, (b - a) / SR) for a, b in cuts]
    def tmap(t):
        d = 0.0
        for a, r in removed:
            if t >= a + r: d += r
            elif t > a: d += t - a
        return t - d
    return np.concatenate(parts), tmap

def tighten(ep):
    """Cut the ElevenLabs audio into lines, shrink gaps, and write timeline.json + voice_tight.wav."""
    tm = json.loads((ep.dir / "timings.json").read_text())
    SR = 44100
    raw = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(ep.dir / "voice.mp3"), "-ac", "1", "-ar", str(SR),
                                        "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    out = [np.zeros(int(0.2 * SR), np.float32)]; cur = 0.2; lines = []; prev = None; prev_id = None; pad = 0.04
    for l in tm["lines"]:
        a, b = max(0, l["start"] - pad), min(len(raw) / SR, l["end"] + pad)
        if prev is not None:
            g = 0.16 if l["speaker"] != prev else 0.06
            if prev_id == ep.script.get("series", {}).get("after"): g = STING_GAP   # room for the series title card
            out.append(np.zeros(int(g * SR), np.float32)); cur += g
        x = raw[int(a * SR): int(b * SR)].copy()
        x, tmap = squeeze_pauses(x, SR)
        f = int(0.01 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        conv = lambda t_orig, a=a, cur=cur, tmap=tmap: cur + tmap(t_orig - a)
        lines.append({"id": l["id"], "speaker": l["speaker"], "text": l["text"], "start": conv(l["start"]), "end": conv(l["end"]),
                      "char_times": [conv(ct) for ct in l["char_times"]]})
        out.append(x); cur += len(x) / SR; prev = l["speaker"]; prev_id = l["id"]
    tail = 1.4; out.append(np.zeros(int(tail * SR), np.float32))
    v = np.concatenate(out)
    speed = float(ep.script.get("speed", 1.2))      # default 1.2x (pitch unchanged); reels feel slow at 1.0
    af = ["-af", f"atempo={speed}"] if abs(speed - 1) > 1e-3 else []
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *af, str(ep.dir / "voice_tight.wav")],
                   input=v.tobytes(), check=True)
    if af:
        tail_s = tail
        for l in lines:
            l["start"] /= speed; l["end"] /= speed; l["char_times"] = [t / speed for t in l["char_times"]]
        total = (cur) / speed + tail_s
    else:
        total = cur + tail
    (ep.dir / "timeline.json").write_text(json.dumps({"total": total, "lines": lines}, ensure_ascii=False, indent=1))
    return total

# ====================================================================== text sprites
_spr = {}
def sprite(txt, size, col, path=PB, stroke=0, scol=INK, lh=1.15):
    key = (txt, int(size), tuple(col), path, stroke, scol)
    if key in _spr: return _spr[key]
    f = ImageFont.truetype(path, int(size)); lines = txt.split("\n")
    ws = [f.getlength(l) for l in lines]; asc, desc = f.getmetrics(); lhp = int((asc + desc) * lh)
    w = int(max(ws) + 2 * stroke + 20); h = int(lhp * len(lines) + 2 * stroke + 20)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text(((w - ws[i]) / 2, 10 + stroke + i * lhp), l, font=f, fill=tuple(col) + (255,), stroke_width=stroke, stroke_fill=tuple(scol) + (255,))
    a = np.asarray(im).astype(np.uint16)
    pm = (a[..., :3] * a[..., 3:4] // 255).astype(np.uint8)
    bgra = np.dstack([pm[..., 2], pm[..., 1], pm[..., 0], a[..., 3].astype(np.uint8)])
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = bytearray(stride * h); np.frombuffer(buf, np.uint8).reshape(h, stride)[:, : w * 4] = bgra.reshape(h, w * 4)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, w, h, stride)
    _spr[key] = (s, w, h, buf); return _spr[key]

def draw_spr(c, spr, x, y, k=1.0, alpha=1.0, rot=0.0):
    if k <= 0.01 or alpha <= 0.01: return
    s, w, h, _ = spr
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.set_source_surface(s, -w / 2, -h / 2); c.paint_with_alpha(alpha); c.restore()

def say(c, txt, x, y, size, k, style="plain", rot=0.0, path=PB, pad=(36, 18), maxw=980):
    if k <= 0.01: return
    col, box = STYLES.get(style, (WHITE, None))
    stroke = 0 if box else max(6, int(size * 0.09))
    if style == "small": stroke = 0
    spr = sprite(txt, size, col, path, stroke)
    fit = min(1.0, maxw / (spr[1] + (2 * pad[0] if box else 0)))
    k = k * fit
    if box:
        _, w, h, _ = spr
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
        shape(c, C.wP([(-w / 2 - pad[0] + 10, -h / 2 - pad[1] + 14), (w / 2 + pad[0] - 6, -h / 2 - pad[1] + 8), (w / 2 + pad[0], h / 2 + pad[1] - 8),
                       (-w / 2 - pad[0], h / 2 + pad[1] - 4)], s=3, amp=2.5), box, INK, 7)
        c.restore()
    draw_spr(c, spr, x, y, k, rot=rot)

def caption_width(txt, size, style):
    col, box = STYLES.get(style, (WHITE, None)); stroke = 0 if box else max(6, int(size * 0.09))
    return sprite(txt, size, col, PB, stroke)[1] + (72 if box else 0)

# ====================================================================== backgrounds
def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s, c

def grain(s):
    s.flush(); a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data())
    g = np.random.default_rng(1).integers(-6, 7, (H, W, 1), dtype=np.int16)
    a[..., :3] = np.clip(a[..., :3].astype(np.int16) + g, 0, 255).astype(np.uint8); s.mark_dirty()

def bg_colony(night=False):
    s, c = surface()
    top, bot = ((44, 52, 108), (98, 86, 150)) if night else ((255, 228, 210), (255, 244, 230))
    shape(c, RR(0, 0, W, H, 0), ("lin", 0, 0, 0, 1500, [(0, top), (1, bot)]))
    houses = [(-30, 760, 290, (255, 196, 214)), (250, 690, 300, (255, 232, 160)), (560, 790, 250, (196, 236, 196)), (820, 720, 290, (255, 210, 170))]
    for i, (x0, t0, w, col) in enumerate(houses):
        if night: col = tuple(int(v * 0.55) for v in col)
        shape(c, C.wP([(x0, t0), (x0 + w, t0), (x0 + w, 1500), (x0, 1500)], s=i, amp=2.5), col, INK, 5)
        shape(c, C.wP([(x0 - 14, t0 + 4), (x0 + w / 2, t0 - 80), (x0 + w + 14, t0 + 4)], s=i + 3), (236, 140, 130) if not night else (120, 70, 70), INK, 5)
        for row in range(2):
            for wx in (x0 + 40, x0 + w - 110):
                shape(c, C.wP([(wx, t0 + 80 + row * 230), (wx + 70, t0 + 80 + row * 230), (wx + 70, t0 + 165 + row * 230), (wx, t0 + 165 + row * 230)],
                              s=wx * 0.01 + row), (255, 236, 160) if night else (214, 240, 255), INK, 4)
        shape(c, C.wP([(x0 + w * 0.36, 1330), (x0 + w * 0.64, 1330), (x0 + w * 0.64, 1500), (x0 + w * 0.36, 1500)], s=i + 7), tuple(int(v * 0.7) for v in col), INK, 5)
    shape(c, C.wP([(0, 1500), (W, 1500), (W, H), (0, H)], s=8), (236, 214, 186) if not night else (104, 94, 120), INK, 5)
    if night:
        shape(c, C.wE(880, 300, 76, 76, s=1), (255, 246, 200), INK, 5); shape(c, E(848, 278, 66), top)
        rng = np.random.default_rng(3)
        for i in range(18): C.sparkle(c, rng.uniform(40, 1040), rng.uniform(60, 600), rng.uniform(6, 12), (255, 246, 200))
    else:
        for (cx, cy) in ((190, 300), (830, 380)):
            for dx, r in ((-56, 46), (0, 62), (60, 44)): shape(c, C.wE(cx + dx, cy, r, r * 0.8, s=dx), WHITE, INK, 4)
    grain(s); return s

def bg_room():
    s, c = surface()
    shape(c, RR(0, 0, W, H, 0), ("lin", 0, 0, 0, H, [(0, (70, 66, 128)), (1, (108, 96, 156))]))
    shape(c, C.wP([(120, 300), (520, 300), (520, 720), (120, 720)], s=2), (34, 40, 92), INK, 8)
    shape(c, C.wE(400, 420, 54, 54, s=1), (255, 246, 200), INK, 5); shape(c, E(378, 402, 48), (34, 40, 92))
    for (x, y) in ((190, 380), (250, 600), (460, 640), (300, 470)): C.sparkle(c, x, y, 10, (255, 246, 200))
    shape(c, LINE([(320, 300), (320, 720)]), None, INK, 7); shape(c, LINE([(120, 510), (520, 510)]), None, INK, 7)
    shape(c, C.wP([(0, 1500), (W, 1500), (W, H), (0, H)], s=4), (150, 120, 160), INK, 5)
    shape(c, C.wP([(-20, 1270), (380, 1270), (380, 1520), (-20, 1520)], s=5), (255, 190, 200), INK, 6)
    shape(c, C.wE(90, 1260, 90, 46, s=2), WHITE, INK, 6)
    shape(c, C.wP([(820, 1180), (960, 1180), (940, 1500), (840, 1500)], s=6), (180, 140, 110), INK, 6)
    shape(c, C.wE(890, 1100, 70, 80, s=3), (255, 236, 160, 230), INK, 5)
    shape(c, E(890, 1100, 220), ("rad", 890, 1100, 260, [(0, (255, 236, 160, 70)), (1, (255, 236, 160, 0))]))
    grain(s); return s

def bg_office():
    s, c = surface()
    shape(c, RR(0, 0, W, H, 0), ("lin", 0, 0, 0, H, [(0, (214, 232, 240)), (1, (236, 244, 248))]))
    for i, x0 in enumerate((80, 600)):
        shape(c, C.wP([(x0, 280), (x0 + 400, 280), (x0 + 400, 760), (x0, 760)], s=i), (190, 222, 240), INK, 7)
        for k in range(3): shape(c, LINE([(x0 + 40 + k * 120, 420 + k * 60), (x0 + 120 + k * 120, 340 + k * 60)]), None, (255, 255, 255, 160), 10)
    shape(c, C.wP([(0, 1500), (W, 1500), (W, H), (0, H)], s=4), (176, 168, 160), INK, 5)
    shape(c, C.wP([(560, 1180), (1060, 1180), (1060, 1240), (560, 1240)], s=2), (170, 120, 80), INK, 6)
    for x in (600, 1020): shape(c, C.wP([(x - 14, 1240), (x + 14, 1240), (x + 14, 1500), (x - 14, 1500)], s=x), (150, 100, 66), INK, 5)
    shape(c, C.wP([(760, 1020), (940, 1020), (940, 1150), (760, 1150)], s=3), (60, 60, 76), INK, 6)
    shape(c, C.wP([(830, 1150), (870, 1150), (880, 1180), (820, 1180)], s=5), (60, 60, 76), INK, 4)
    shape(c, C.wE(140, 1380, 60, 120, s=1), (110, 180, 120), INK, 5); shape(c, C.wP([(100, 1440), (180, 1440), (170, 1500), (110, 1500)], s=2), (200, 120, 90), INK, 5)
    grain(s); return s

def bg_shop():
    s, c = surface()
    shape(c, RR(0, 0, W, H, 0), ("lin", 0, 0, 0, H, [(0, (255, 226, 180)), (1, (255, 240, 214))]))
    shape(c, C.wP([(-20, 160), (W + 20, 160), (W + 20, 250), (-20, 250)], s=1), (232, 82, 58), INK, 7)
    for i in range(9): shape(c, C.wP([(i * 130 - 10, 250), (i * 130 + 55, 250), (i * 130 + 22, 310)], s=i), (232, 82, 58) if i % 2 else (255, 255, 255), INK, 4)
    rng = np.random.default_rng(4)
    for row, y0 in enumerate((420, 640, 860)):
        shape(c, C.wP([(40, y0 + 150), (1040, y0 + 150), (1040, y0 + 172), (40, y0 + 172)], s=row), (170, 120, 80), INK, 5)
        x = 70
        while x < 1000:
            w = rng.uniform(60, 110); h = rng.uniform(80, 140); col = tuple(int(v) for v in rng.choice([(255, 196, 214), (190, 230, 255), (255, 232, 160), (196, 236, 196), (255, 210, 170)]))
            if rng.random() < 0.5:
                shape(c, C.wP([(x, y0 + 150 - h), (x + w, y0 + 150 - h), (x + w, y0 + 150), (x, y0 + 150)], s=x), col, INK, 4)
                shape(c, RR(x + 10, y0 + 150 - h * 0.6, x + w - 10, y0 + 150 - h * 0.35, 4), (255, 255, 255, 200))
            else:
                shape(c, C.wE(x + w / 2, y0 + 150 - h / 2, w / 2, h / 2, s=x), (255, 255, 255, 170), INK, 4)
                shape(c, C.wE(x + w / 2, y0 + 150 - h / 3, w / 2.6, h / 4, s=x + 1), col)
                shape(c, RR(x + w * 0.25, y0 + 150 - h - 14, x + w * 0.75, y0 + 150 - h + 6, 6), (232, 82, 58), INK, 3)
            x += w + 18
    shape(c, C.wP([(0, 1500), (W, 1500), (W, H), (0, H)], s=4), (196, 170, 140), INK, 5)
    grain(s); return s

def bg_flat(c1, c2, doodle, seed):
    s, c = surface()
    shape(c, RR(0, 0, W, H, 0), ("lin", 0, 0, 0, H, [(0, c1), (1, c2)]))
    rng = np.random.default_rng(seed)
    for i in range(22):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(14, 34)
        if i % 3 == 0: shape(c, C.wE(x, y, r, r, s=i), None, doodle, 5)
        elif i % 3 == 1: C.sparkle(c, x, y, r, doodle)
        else: shape(c, LINE([(x - r, y), (x + r, y)]), None, doodle, 6); shape(c, LINE([(x, y - r), (x, y + r)]), None, doodle, 6)
    grain(s); return s

_BG = {}
BG_MAKERS = {"day": lambda: bg_colony(False), "night": lambda: bg_colony(True), "room": bg_room, "office": bg_office, "shop": bg_shop,
             "peach": lambda: bg_flat((255, 214, 196), (255, 236, 222), (255, 255, 255, 90), 1),
             "mint": lambda: bg_flat((196, 238, 222), (226, 248, 238), (255, 255, 255, 110), 2),
             "pink": lambda: bg_flat((255, 206, 222), (255, 232, 240), (255, 255, 255, 110), 3),
             "lemon": lambda: bg_flat((255, 236, 170), (255, 248, 214), (255, 255, 255, 120), 4),
             "alert": lambda: bg_flat((255, 150, 140), (255, 206, 190), (255, 255, 255, 90), 5),
             "dusk": lambda: bg_flat((58, 50, 100), (96, 80, 140), (255, 255, 255, 40), 6),
             "navy": lambda: bg_flat((30, 40, 92), (56, 66, 130), (255, 255, 255, 40), 7),
             "sky": lambda: bg_flat((190, 224, 255), (226, 240, 255), (255, 255, 255, 120), 8)}
def BG(key):
    if key not in _BG: _BG[key] = BG_MAKERS[key]()
    return _BG[key]

def cam_clamp(cx, cy, z):
    hw, hh = W / 2 / z, H / 2 / z
    return clamp(cx, hw, W - hw), clamp(cy, hh, H - hh), z

def world_begin(c, bgkey, cam, shake=(0, 0)):
    cx, cy, z = cam_clamp(*cam); cx += shake[0] / z; cy += shake[1] / z
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    c.set_source_surface(BG(bgkey), 0, 0); c.paint()

# ====================================================================== props
def phone_frame(c, x, y, s, t, shake=0.0):
    c.save(); c.translate(x + wave(t, 13, shake * 10), y); c.rotate(wave(t, 11, shake * 0.03)); c.scale(s, s)
    shape(c, C.wP([(-210, -420), (210, -420), (210, 420), (-210, 420)], s=1, amp=1.5), (70, 66, 88), INK, 9)
    shape(c, RR(-190, -395, 190, 395, 30), (250, 248, 252)); shape(c, RR(-50, -385, 50, -365, 10), (70, 66, 88))

def bank_header(c, title):
    shape(c, RR(-190, -360, 190, -230, 0), NAVY); draw_spr(c, sprite(title, 40, WHITE), 0, -295)

def screen_draw(c, sc, t, cue):
    kind = sc.get("kind", "text")
    if kind == "balance":
        bank_header(c, sc.get("title", "My Bank"))
        draw_spr(c, sprite(sc.get("label", "Available balance"), 32, (120, 120, 135), PM), 0, -150)
        t0, dur = cue(sc.get("change", 1.3)), sc.get("change_dur", 1.0)
        a, b = sc["from"], sc["to"]
        if t < t0:
            draw_spr(c, sprite(f"₹{a:,}", 96, GREEN), 0, -40, 1 + 0.06 * wave(t, 2))
            if sc.get("sub"): draw_spr(c, sprite(sc["sub"], 34, GREEN, PM), 0, 60, pop(t, 0.3))
        elif t < t0 + dur:
            v = int(a + (b - a) * eio(prog(t, t0, dur))); draw_spr(c, sprite(f"₹{v:,}", 96, (200, 120, 60)), 0, -40)
        else:
            draw_spr(c, sprite(f"₹{b:,}", 120, RED if b < a else GREEN), 0, -40, pop(t, t0 + dur, 0.3))
    elif kind == "lock":
        shape(c, RR(-190, -395, 190, 395, 30), (40, 46, 90))
        draw_spr(c, sprite(sc.get("time", "10:02"), 110, WHITE), 0, -262)
        draw_spr(c, sprite(sc.get("day", "Tuesday"), 32, (200, 205, 230), PM), 0, -182)
        n = sc.get("notif")
        if n:
            k = eo(prog(t, cue(n.get("at", 0.5)) - 0.15, 0.4))
            if k > 0:
                yy = -20 + 40 * (1 - k)
                shape(c, RR(-172, yy - 70, 172, yy + 120, 26), (255, 255, 255, int(245 * k)))
                draw_spr(c, sprite(n.get("sender", "") + "  •  now", 26, (110, 110, 125), PM), -10, yy - 32, 1, k)
                draw_spr(c, sprite(n["text"], 32, INK, PB), 0, yy + 52, min(1, 330 / sprite(n["text"], 32, INK, PB)[1]), k)
    elif kind == "pin":
        bank_header(c, sc.get("title", "My Bank"))
        draw_spr(c, sprite(sc.get("label", "Enter UPI PIN"), 40, INK), 0, -160)
        for r in range(4):
            for col in range(3):
                shape(c, C.wE(-110 + col * 110, -40 + r * 100, 38, 38, s=r * 3 + col), (232, 234, 242), (190, 190, 205), 3)
        kx = pop(t, cue(sc["x_at"]), 0.3) if "x_at" in sc else 0
        if kx > 0:
            shape(c, LINE([(-150 * kx, -150 * kx), (150 * kx, 150 * kx)]), None, RED, 30)
            shape(c, LINE([(150 * kx, -150 * kx), (-150 * kx, 150 * kx)]), None, RED, 30)
    elif kind == "app":
        bank_header(c, sc.get("title", "My Bank"))
        y = -150
        for lab, val in sc.get("rows", []):
            draw_spr(c, sprite(lab, 34, (120, 120, 135), PM), 0, y); draw_spr(c, sprite(val, 86, INK), 0, y + 90); y += 200
        if sc.get("note"): draw_spr(c, sprite(sc["note"], 34, (120, 120, 135), PM), 0, y - 60)
        kc = pop(t, cue(sc["check_at"])) if "check_at" in sc else 0
        if kc > 0:
            shape(c, C.wE(0, 200, 74 * kc, 74 * kc, s=2), GREEN, INK, 6)
            shape(c, LINE([(-30, 200), (-8, 226), (36, 172)]), None, WHITE, 16 * kc)
    else:  # generic chat / text screen
        bank_header(c, sc.get("title", ""))
        y = -170
        for i, ln in enumerate(sc.get("lines", [])):
            k = pop(t, cue(ln.get("at", 0)))
            if k <= 0: continue
            sp = sprite(ln["text"], 30, INK if not ln.get("me") else WHITE, PM)
            bw = min(340, sp[1] + 30) * k; bh = (sp[2] + 10) * k
            x0 = 170 - bw if ln.get("me") else -170
            shape(c, RR(x0, y, x0 + bw, y + bh, 22), (255, 186, 52) if ln.get("me") else (236, 238, 245))
            draw_spr(c, sp, x0 + bw / 2, y + bh / 2, k * min(1, 310 / sp[1]))
            y += bh + 24

ICONS = {}
time_now = [0.0]   # absolute reel time, for blinking bits
def icon(c, kind, x, y, k, label=None):
    if k <= 0.01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    if kind in ("bank", "court", "police"):
        roof = {"bank": (255, 226, 150), "court": (230, 214, 190), "police": (170, 196, 255)}[kind]
        shape(c, C.wP([(-130, -40), (0, -120), (130, -40)], s=1), roof, INK, 6)
        for i in range(4): shape(c, C.wP([(-100 + i * 60, -30), (-76 + i * 60, -30), (-76 + i * 60, 90), (-100 + i * 60, 90)], s=i), WHITE, INK, 5)
        shape(c, C.wP([(-140, 90), (140, 90), (140, 120), (-140, 120)], s=5), roof, INK, 6)
        if kind == "police":   # siren light + star badge so it never reads as a court
            on = (math.floor(time_now[0] * 4) % 2) == 0
            shape(c, RR(-34, -168, 34, -118, 14), (255, 255, 255), INK, 5)
            shape(c, RR(-30, -164, 0, -122, 10), (232, 60, 60) if on else (150, 60, 60))
            shape(c, RR(0, -164, 30, -122, 10), (60, 110, 240) if not on else (50, 70, 140))
            if on: shape(c, E(-15, -143, 46), (255, 80, 80, 50))
            else: shape(c, E(15, -143, 46), (80, 130, 255, 50))
            pts = [(0 + (30 if i % 2 == 0 else 13) * math.sin(i * math.pi / 5), -62 - (30 if i % 2 == 0 else 13) * math.cos(i * math.pi / 5)) for i in range(10)]
            shape(c, PL(pts), GOLD, INK, 4)
    elif kind == "shop":
        shape(c, C.wP([(-130, -20), (130, -20), (130, 120), (-130, 120)], s=1), (255, 236, 200), INK, 6)
        for i in range(5): shape(c, C.wP([(-130 + i * 52, -80), (-78 + i * 52, -80), (-78 + i * 52, -20), (-130 + i * 52, -20)], s=i), (232, 82, 58) if i % 2 else WHITE, INK, 5)
    elif kind == "hospital":
        shape(c, C.wP([(-120, -100), (120, -100), (120, 120), (-120, 120)], s=1), WHITE, INK, 6)
        shape(c, RR(-20, -70, 20, 30, 6), RED); shape(c, RR(-50, -40, 50, 0, 6), RED)
    elif kind == "house":
        shape(c, C.wP([(-120, -20), (120, -20), (120, 120), (-120, 120)], s=1), (255, 214, 190), INK, 6)
        shape(c, C.wP([(-140, -10), (0, -120), (140, -10)], s=2), (236, 140, 130), INK, 6)
        shape(c, C.wP([(-26, 40), (26, 40), (26, 120), (-26, 120)], s=3), (150, 100, 70), INK, 5)
    elif kind == "office":
        shape(c, C.wP([(-110, -140), (110, -140), (110, 120), (-110, 120)], s=1), (200, 220, 240), INK, 6)
        for r in range(3):
            for col in range(3): shape(c, RR(-80 + col * 60, -110 + r * 70, -40 + col * 60, -70 + r * 70, 4), (255, 255, 255))
    elif kind == "document":
        shape(c, C.wP([(-100, -130), (100, -130), (100, 130), (-100, 130)], s=1), WHITE, INK, 6)
        for i in range(5): shape(c, LINE([(-70, -80 + i * 44), (70, -80 + i * 44)]), None, (170, 170, 185), 7)
    c.restore()
    if label: draw_spr(c, sprite(label, 34, NAVY), x, y - (40 if kind in ("bank", "court", "police") else -170) * k, k)

def bubble(c, x, y, txt, size, k, tail):
    if k <= 0.01: return
    spr = sprite(txt, size, INK, PB, 0); _, w, h, _ = spr
    bw, bh = w + 60, h + 34
    c.save(); c.translate(x, y); c.scale(k, k)
    tx, ty = tail
    shape(c, C.wP([(-30, bh / 2 - 8), (30, bh / 2 - 8), (tx, ty)], s=2), WHITE, INK, 6)
    shape(c, C.wP([(-bw / 2, -bh / 2), (bw / 2, -bh / 2), (bw / 2, bh / 2), (-bw / 2, bh / 2)], s=5, amp=2), WHITE, INK, 6)
    shape(c, PL([(-24, bh / 2 - 12), (24, bh / 2 - 12), (tx * 0.85, ty * 0.85)]), WHITE)
    c.restore(); draw_spr(c, spr, x, y, k)

# ====================================================================== elements
WORLD_ELS = {"counter", "coin", "char", "phone", "doc", "icon", "bubble", "fx", "clock", "cash", "bignum", "browser"}

def tl_value(v, t, cue, default):
    """A value or a timeline [[cue, value], ...] -> value at local time t."""
    if isinstance(v, list) and v and isinstance(v[0], list):
        cur = v[0][1]
        for c_, val in v:
            if t >= cue(c_): cur = val
        return cur
    return default if v is None else v

CHARS = {"rahul": C.c_rahul, "nyaya": C.c_nyaya, "scammer": C.c_scammer, "sharma": C.c_sharma, "priya": C.c_priya, "shadow": C.c_shadow}

def el_char(c, e, t, ctx):
    cue = ctx["cue"]; fn = CHARS[e["who"]]
    x, y, s = e.get("x", 540), e.get("y", 1500), e.get("s", 1.15)
    ent = e.get("enter")
    if ent:
        k = eo(prog(t, cue(ent.get("at", 0)), ent.get("dur", 0.4)))
        if k <= 0: return
        dx, dy = {"bottom": (0, 700), "left": (-700, 0), "right": (700, 0), "top": (0, -900)}[ent.get("from", "bottom")]
        x += dx * (1 - k); y += dy * (1 - k)
    if "until" in e and t > cue(e["until"]): return
    talk = 0.0 if e.get("mute") else ctx["ep"].mouth(e["who"], ctx["b0"] + t) * (0.75 + 0.25 * math.sin(t * 30))
    kw = {}
    mood = tl_value(e.get("mood"), t, cue, "neutral"); pose = tl_value(e.get("pose"), t, cue, "idle")
    hop = abs(wave(t, 1.6, e["hop"])) if e.get("hop") else 0
    if e["who"] == "rahul":
        props = e.get("props", {})
        kw = dict(mood=mood, pose=pose, hop=hop, blink=blinking(t, e.get("seed", 0)), talk=talk,
                  halo=("halo" in props and t >= cue(props["halo"])), look=e.get("look", 0.0),
                  ring=("ring" in props and t >= cue(props["ring"])))
    elif e["who"] == "nyaya":
        kw = dict(mood=mood, pose=pose, talk=talk, blink=blinking(t, e.get("seed", 1.3)), look=e.get("look", 0.0), hop=hop)
    elif e["who"] == "scammer":
        kw = dict(talk=talk, t=t)
    elif e["who"] == "priya":
        kw = dict(mood=mood, pose=pose, talk=talk, blink=blinking(t, e.get("seed", 0.7)), look=e.get("look", 0.0), hop=hop)
    elif e["who"] == "shadow":
        kw = dict(t=t, phone=e.get("phone", False))
    elif e["who"] == "sharma":
        kw = dict(mood=mood, talk=talk, chai=e.get("chai", True), blink=blinking(t, e.get("seed", 2.2)))
    c.save(); c.translate(x, y); c.scale(-s if e.get("flip") else s, s); fn(c, 0, 0, **kw); c.restore()

def el_phone(c, e, t, ctx):
    cue = ctx["cue"]
    sh = 0.0
    if "shake" in e:
        a = cue(e["shake"][0]); sh = 1.0 if a <= t <= a + e["shake"][1] else 0.0
    phone_frame(c, e.get("x", 540), e.get("y", 900), e.get("s", 1.1), t, sh)
    screen_draw(c, e.get("screen", {}), t, cue)
    c.restore()

def el_doc(c, e, t, ctx):
    cue = ctx["cue"]; x, y, w, h = e.get("x", 540), e.get("y", 820), e.get("w", 800), e.get("h", 400)
    c.save(); c.translate(x, y); c.rotate(e.get("rot", -0.04))
    shape(c, C.wP([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], s=1), WHITE, INK, 8)
    c.restore()
    if e.get("header"): draw_spr(c, sprite(e["header"], 34, (110, 110, 125), PM), x, y - h / 2 + 70)
    if e.get("body"):
        sp = sprite(e["body"], 44, INK); draw_spr(c, sp, x, y + 20, min(1, (w - 80) / sp[1]))
    st = e.get("stamp")
    if st:
        ta = cue(st["at"])
        if t >= ta:
            if st.get("crack", True):
                for (a, b) in (((-310, -180), (-20, 40)), ((-20, 40), (-100, 190)), ((-20, 40), (220, 180)), ((-20, 40), (290, -170)), ((-20, 40), (-240, 140))):
                    shape(c, LINE([(x + a[0], y + a[1]), (x + b[0], y + b[1])]), None, INK, 10)
            ks = pop(t, ta, 0.25)
            say(c, st["text"], x + 20, y + 10, st.get("size", 200), ks * (1.6 - 0.6 * clamp(ks)), st.get("style", "red"), rot=-0.12, pad=(50, 24))

def el_icon(c, e, t, ctx):
    icon(c, e["kind"], e.get("x", 800), e.get("y", 1180) + 8 * math.sin(t * 2.0), pop(t, ctx["cue"](e.get("at", 0))) * e.get("s", 1.0), e.get("label"))

def el_bubble(c, e, t, ctx):
    cue = ctx["cue"]; k = pop(t, cue(e.get("at", 0)))
    if "until" in e: k *= 1 - prog(t, cue(e["until"]), 0.15)
    bubble(c, e.get("x", 540), e.get("y", 600), e["text"], e.get("size", 46), k, tuple(e.get("tail", (0, 150))))

def el_fx(c, e, t, ctx):
    cue = ctx["cue"]; t0 = cue(e.get("at", 0)); kind = e["kind"]
    if t < t0: return
    x, y = e.get("x", 540), e.get("y", 900)
    if kind == "qmarks":
        for i, (dx, dy) in enumerate(((-260, -100), (250, -160), (300, 60))):
            say(c, "?", x + dx, y + dy + wave(t + i, 1.4, 14), 120, pop(t, t0 + i * 0.18), "plain_navy")
    elif kind == "sparkles":
        for i, (dx, dy, r) in enumerate(((-300, -200, 30), (310, -260, 26), (-340, 140, 18), (340, 100, 22))):
            C.sparkle(c, x + dx, y + dy + wave(t + i, 1.2, 10), r * (0.8 + 0.3 * abs(wave(t + i, 1.5))))
    elif kind == "hearts":
        for i, (dx, dy, r) in enumerate(((-210, -340, 24), (220, -380, 20))): C.heart(c, x + dx, y + dy - ((t - t0) * 60 % 120), r)
    elif kind == "rain":
        for i in range(7):
            f = ((t - t0) * 2.2 + i * 0.37) % 1
            shape(c, LINE([(x + (i - 3) * 22, y + 30 + f * 150), (x + (i - 3) * 22 - 6, y + 55 + f * 150)]), None, (120, 170, 255, int(220 * (1 - f))), 5)
        for dx, dy, r in ((-70, 0, 55), (0, -25, 70), (70, 0, 55), (-30, 20, 50), (35, 20, 50)): shape(c, C.wE(x + dx, y + dy, r, r * 0.8, s=dx), (110, 115, 135), INK, 4)
    elif kind == "drops":
        for (dx, dy, r) in ((-240, -80, 14), (240, -100, 12), (-280, 200, 10)): C.drop(c, x + dx, y + dy, r)

def el_clock(c, e, t, ctx):
    cue = ctx["cue"]; x, y, r = e.get("x", 540), e.get("y", 880), e.get("r", 300); t0 = cue(e.get("at", 0))
    shape(c, C.wE(x, y, r, r, s=1), WHITE, INK, 12)
    if e.get("style", "sweep") == "sweep":
        sweep = min(1.0, max(0, t - t0) / 1.5) * 2 * math.pi
        if sweep > 0:
            c.move_to(x, y); c.arc(x, y, r * 0.9, -math.pi / 2, -math.pi / 2 + sweep); c.close_path(); setsrc(c, (255, 186, 52, 150)); c.fill()
        a = -math.pi / 2 + sweep
        shape(c, LINE([(x, y), (x + r * 0.66 * math.cos(a), y + r * 0.66 * math.sin(a))]), None, INK, 14)
    else:
        for i in range(12):
            a = i / 12 * 2 * math.pi; shape(c, LINE([(x + r * .8 * math.cos(a), y + r * .8 * math.sin(a)), (x + r * .9 * math.cos(a), y + r * .9 * math.sin(a))]), None, INK, 5)
        hh, mm = [int(v) for v in e.get("time", "10:00").split(":")]
        ah = (hh % 12 + mm / 60) / 12 * 2 * math.pi - math.pi / 2; am = mm / 60 * 2 * math.pi - math.pi / 2 + 0.03 * math.sin(t * 6)
        shape(c, LINE([(x, y), (x + r * .45 * math.cos(ah), y + r * .45 * math.sin(ah))]), None, INK, 10)
        shape(c, LINE([(x, y), (x + r * .72 * math.cos(am), y + r * .72 * math.sin(am))]), None, INK, 7)
    shape(c, E(x, y, 18), INK)

def el_cash(c, e, t, ctx):
    t0 = ctx["cue"](e.get("at", 0))
    if t < t0: return
    rng = np.random.default_rng(11); tt = t - t0
    for i in range(26):
        a = rng.uniform(-math.pi, 0); sp = rng.uniform(500, 1100); spin = rng.uniform(-6, 6)
        x = e.get("x", 560) + math.cos(a) * sp * tt; y = e.get("y", 1050) + math.sin(a) * sp * tt + 900 * tt * tt
        ang = spin * tt + i; cs, sn = math.cos(ang), math.sin(ang)
        pts = [(x + dx * cs - dy * sn, y + dx * sn + dy * cs) for dx, dy in ((-60, -30), (60, -30), (60, 30), (-60, 30))]
        shape(c, PL(pts), (120, 190, 120), INK, 3)

def el_bignum(c, e, t, ctx):
    cue = ctx["cue"]; t0 = cue(e.get("at", 0)); x, y = e.get("x", 540), e.get("y", 820)
    if t < t0: return
    for i in range(3):
        r = 200 + (((t - t0) * 260 + i * 140) % 420)
        shape(c, E(x, y, r, r), None, (255, 186, 52, int(160 * (1 - (r - 200) / 420))), 10)
    say(c, e["text"], x, y, e.get("size", 280), pop(t, t0, 0.4), e.get("style", "plain_gold"))

def el_browser(c, e, t, ctx):
    cue = ctx["cue"]; t0 = cue(e.get("at", 0)); x, y = e.get("x", 540), e.get("y", 840)
    c.save(); c.translate(x, y)
    shape(c, C.wP([(-440, -300), (440, -300), (440, 300), (-440, 300)], s=2), WHITE, INK, 8)
    shape(c, C.wP([(-440, -300), (440, -300), (440, -200), (-440, -200)], s=3), (232, 234, 242), INK, 6)
    for i, col in enumerate(((255, 110, 110), (255, 200, 80), (110, 210, 120))): shape(c, E(-390 + i * 40, -250, 12), col)
    shape(c, RR(-380, -100, 380, 0, 40), (244, 246, 250), (190, 190, 205), 4)
    c.restore()
    url = e["url"]; n = int(len(url) * prog(t, t0 + 0.2, 1.6))
    draw_spr(c, sprite(url[:n] if n else " ", 54, NAVY), x, y - 50)
    if e.get("sub"):
        ss = sprite(e["sub"], 46, (110, 110, 125), PM); draw_spr(c, ss, x, y + 120, pop(t, t0 + 2.0) * min(1, 800 / ss[1]))

def el_counter(c, e, t, ctx):
    """Shop counter in front of a shopkeeper: {x, y (top), w}."""
    x, y, w = e.get("x", 760), e.get("y", 1230), e.get("w", 640)
    shape(c, C.wP([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 420), (x - w / 2, y + 420)], s=2), (196, 132, 86), INK, 8)
    shape(c, C.wP([(x - w / 2 - 20, y - 24), (x + w / 2 + 20, y - 24), (x + w / 2 + 20, y + 10), (x - w / 2 - 20, y + 10)], s=3), (150, 96, 60), INK, 7)
    for i in range(3): shape(c, LINE([(x - w / 2 + 40, y + 110 + i * 100), (x + w / 2 - 40, y + 110 + i * 100)]), None, (170, 112, 72), 6)
    if e.get("sign"):
        draw_spr(c, sprite(e["sign"], 46, WHITE, PB, 6), x, y + 80)

def el_coin(c, e, t, ctx):
    """₹10 bimetal coin: {x, y, r, at, label, symbol, spin_at: [cues], stamp {text, at}}.
    Spins (3D flip) and glints at 'at' and at every spin_at cue (e.g. when the narration mentions the coin)."""
    cue = ctx["cue"]; t0 = cue(e.get("at", 0)); k = pop(t, t0)
    if k <= 0.01: return
    spins = [t0] + [cue(x) for x in e.get("spin_at", [])]
    sx, glint = 1.0, -1.0
    for ts in spins:
        dt = t - ts
        if 0 <= dt < 0.9: sx = math.cos(eio(dt / 0.9) * 2 * math.pi)          # one full flip
        if 0.5 <= dt < 1.3: glint = (dt - 0.5) / 0.8                             # light sweep after the flip
    if glint < 0:                                                               # occasional idle glint
        ph = (t + e.get("x", 0) * 0.001) % 3.2
        if ph < 0.8: glint = ph / 0.8
    x = e.get("x", 540); y = e.get("y", 880) + 10 * math.sin(t * 2.2 + x * 0.01); r = e.get("r", 220) * k
    face = abs(sx) > 0.35; sxa = max(0.08, abs(sx))
    c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 1.7)); c.scale(sxa, 1.0)
    shape(c, C.wE(0, 0, r, r, s=1), (236, 196, 90) if face else (200, 160, 70), INK, 8)
    shape(c, C.wE(0, 0, r * 0.68, r * 0.68, s=2), (214, 214, 222) if face else (190, 150, 66), INK, 6)
    for i in range(24):
        a = i / 24 * 2 * math.pi; shape(c, LINE([(r * 0.82 * math.cos(a), r * 0.82 * math.sin(a)), (r * 0.92 * math.cos(a), r * 0.92 * math.sin(a))]), None, (190, 150, 60), 4)
    if 0 <= glint <= 1:                                                         # diagonal shine band, clipped to the coin
        c.save(); c.arc(0, 0, r * 0.97, 0, 2 * math.pi); c.clip()
        gx = -r * 1.6 + glint * r * 3.2
        shape(c, PL([(gx - r * 0.18, -r * 1.2), (gx + r * 0.18, -r * 1.2), (gx + r * 0.18 - r * 0.7, r * 1.2), (gx - r * 0.18 - r * 0.7, r * 1.2)]), (255, 255, 255, 150))
        c.restore()
    c.restore()
    if face:
        draw_spr(c, sprite(e.get("label", "10"), max(1, int(r * 0.55)), (90, 90, 100)), x, y + r * 0.06, sxa)
        if e.get("symbol", True): draw_spr(c, sprite("₹", max(1, int(r * 0.3)), (90, 90, 100)), x, y - r * 0.42, sxa)
    for i in range(3):                                                          # twinkles
        ph = (t * 0.9 + i * 0.37) % 1.0
        if ph < 0.5:
            a = i * 2.1 + 0.6; C.sparkle(c, x + math.cos(a) * r * 1.15, y + math.sin(a) * r * 1.15, 14 * math.sin(ph / 0.5 * math.pi) + 2)
    st = e.get("stamp")
    if st and t >= cue(st["at"]):
        ks = pop(t, cue(st["at"]), 0.25)
        say(c, st["text"], x, y, st.get("size", 110), ks * (1.6 - 0.6 * clamp(ks)), st.get("style", "red"), rot=-0.14, pad=(40, 18))

def el_caption(c, e, t, ctx):
    cue = ctx["cue"]; k = pop(t, cue(e.get("at", 0)))
    if "until" in e: k *= 1 - prog(t, cue(e["until"]), 0.15)
    say(c, e["text"], e.get("x", 540), e.get("y", 300), e.get("size", 80), k, e.get("style", "plain"), rot=e.get("rot", 0.0),
        path=PM if e.get("style") == "small" else PB)

def el_rule(c, e, t, ctx):
    cue = ctx["cue"]; y = e.get("y", 330); num = e["num"]
    k = pop(t, cue(e.get("at", 0)), 0.35)
    if k <= 0.01: return
    c.save(); c.translate(540, y); c.scale(k, k)
    shape(c, C.wP([(-470, -170), (470, -170), (470, 170), (-470, 170)], s=num, amp=2.2), NAVY, INK, 8)
    shape(c, C.wE(-370, 0, 78, 78, s=num), GOLD, INK, 6)
    c.restore()
    draw_spr(c, sprite(str(num), 92, NAVY), 540 - 370 * k, y + 6 * k, k)
    k1 = pop(t, cue(e.get("at1", e.get("at", 0))), 0.3); k2 = pop(t, cue(e.get("at2", e.get("at1", e.get("at", 0)))), 0.3)
    s1, s2 = sprite(e["line1"], 50, WHITE), sprite(e["line2"], 56, GOLD)
    draw_spr(c, s1, 625, y - 48, k1 * min(1, 740 / s1[1])); draw_spr(c, s2, 625, y + 52, k2 * min(1, 740 / s2[1]))

def el_endcard(c, e, t, ctx):
    cue = ctx["cue"]; cs = [cue(x) for x in e.get("cues", [0, 1.5, 2.5])]
    k = pop(t, cs[0])
    if k > 0:
        aw = sprite("Adalat", 140, WHITE)[1]; iw = sprite("IQ", 140, GOLD)[1]; x0 = 540 - (aw + iw - 40) / 2
        draw_spr(c, sprite("Adalat", 140, WHITE), x0 + aw / 2, 560, k); draw_spr(c, sprite("IQ", 140, GOLD), x0 + aw - 40 + iw / 2, 560, k)
    kk = pop(t, cs[1])
    if kk > 0:
        c.save(); c.translate(540, 760); c.scale(kk, kk)
        shape(c, C.wP([(-380, -80), (380, -80), (380, 80), (-380, 80)], s=4), GOLD, INK, 7); c.restore()
        draw_spr(c, sprite("adalatiq.com", 84, NAVY), 540, 760, kk)
    say(c, e.get("tagline", "Free  •  Kisi bhi bhasha mein"), 540, 920, 50, pop(t, cs[1] + 0.4), "plain")
    say(c, e.get("ask", "Aapke saath hua?"), 540, 1130, 68, pop(t, cs[2]), "plain")
    say(c, e.get("cta", "COMMENT KARO!"), 540, 1240, 84, pop(t, cs[2] + 0.4), "gold", rot=-0.03)
    say(c, e.get("share", "& dost ko SHARE karo"), 540, 1370, 56, pop(t, cs[2] + 1.4), "plain")
    say(c, "Legal awareness, not legal advice.", 540, 1465, 30, pop(t, cs[0] + 0.5), "small")

def el_flash(c, e, t, ctx):
    t0 = ctx["cue"](e.get("at", 0))
    if t0 <= t < t0 + 0.08: shape(c, RR(0, 0, W, H, 0), (255, 255, 255, 160))

def el_rewind(c, e, t, ctx):
    rw = prog(t, ctx["d"] - e.get("dur", 0.45), e.get("dur", 0.45))
    if rw <= 0: return
    shape(c, RR(0, 0, W, H, 0), (20, 20, 40, int(120 * rw)))
    for i in range(10):
        yy = (i * 211 + t * 4000) % H; shape(c, RR(0, yy, W, yy + 10, 0), (255, 255, 255, int(90 * rw)))
    for i in range(2): shape(c, PL([(150 + i * 70, 200), (150 + i * 70, 280), (90 + i * 70, 240)]), (255, 255, 255, int(255 * rw)))

def el_tint(c, e, t, ctx):
    shape(c, RR(-600, -600, W + 600, H + 600, 0), tuple(e.get("color", (10, 20, 60, 120))))

ELS = {"counter": el_counter, "coin": el_coin, "char": el_char, "phone": el_phone, "doc": el_doc, "icon": el_icon, "bubble": el_bubble, "fx": el_fx, "clock": el_clock,
       "cash": el_cash, "bignum": el_bignum, "browser": el_browser, "caption": el_caption, "rule": el_rule, "endcard": el_endcard,
       "flash": el_flash, "rewind": el_rewind, "tint": el_tint}

# ====================================================================== beats
def shake_off(t, t0, dur=0.35, amp=16):
    if t0 <= t < t0 + dur:
        f = 1 - (t - t0) / dur; return wave(t, 17, amp * f), wave(t + 0.3, 13, amp * f)
    return 0.0, 0.0

def cam_at(spec, t, d, cue):
    if not spec: return (540, 960, 1.0 + 0.06 * eio(t / d if d else 1))   # slow push when a beat sets no camera
    if "keys" in spec:
        keys = [(cue(k), tuple(v)) for k, v in spec["keys"]]
        if t <= keys[0][0]: return keys[0][1]
        for (t0, a), (t1, b) in zip(keys, keys[1:]):
            if t <= t1:
                x = eio((t - t0) / (t1 - t0)) if t1 > t0 else 1
                return tuple(a[i] + (b[i] - a[i]) * x for i in range(3))
        return keys[-1][1]
    a = spec.get("from", (540, 960, 1.0)); b = spec.get("to", a); x = eio(t / d if d else 1)
    return tuple(a[i] + (b[i] - a[i]) * x for i in range(3))

def punch(layer, t, cue):
    """Small zoom bump each time a key caption/card/number/stamp lands (keeps the eye busy)."""
    b = 0.0
    for e in layer.get("elements", []):
        if e["el"] in ("caption", "rule", "bignum"): tc = e.get("at1", e.get("at", 0))
        elif e["el"] in ("doc", "coin") and e.get("stamp"): tc = e["stamp"]["at"]
        else: continue
        try: dt = t - cue(tc)
        except Exception: continue
        if 0 <= dt < 0.6: b = max(b, math.sin(dt / 0.6 * math.pi) ** 2)
    return 1 + 0.025 * b

def draw_layer(c, layer, t, ctx, clip=None):
    cue = ctx["cue"]
    if clip: c.save(); c.rectangle(*clip); c.clip()
    bg = tl_value(layer.get("bg", "peach"), t, cue, "peach")
    sh = (0.0, 0.0)
    for s_ in layer.get("shake", []):
        dx, dy = shake_off(t, cue(s_), 0.4, 18); sh = (sh[0] + dx, sh[1] + dy)
    cx, cy, z = cam_at(layer.get("cam"), t, ctx["d"], cue)
    world_begin(c, bg, (cx, cy, z * punch(layer, t, cue)), sh)
    screen = []
    for e in layer.get("elements", []):
        if "until" in e and e["el"] not in ("caption", "bubble") and t > cue(e["until"]): continue
        if "from" in e and t < cue(e["from"]): continue
        space = e.get("space", "world" if e["el"] in WORLD_ELS else "screen")
        if space == "world": ELS[e["el"]](c, e, t, ctx)
        else: screen.append(e)
    c.restore()
    for e in screen: ELS[e["el"]](c, e, t, ctx)
    if clip: c.restore()

def render_beat_frame(c, ep, k, t):
    b = ep.script["beats"][k]; d = ep.bend[k] - ep.bstart[k]
    ctx = {"ep": ep, "k": k, "b0": ep.bstart[k], "d": d, "cue": lambda x, k=k: ep.cue(x, k)}
    C.BOIL[0] = math.floor((ep.bstart[k] + t) * 8) * 1.7; time_now[0] = ep.bstart[k] + t
    if k > 0 and t < 0.4:           # gentle eased zoom-in on every cut
        sc = 1 + 0.06 * (1 - eio(t / 0.4))
        c.translate(W / 2, H / 2); c.scale(sc, sc); c.translate(-W / 2, -H / 2)
    if "split" in b:
        draw_layer(c, b["split"]["top"], t, ctx, clip=(0, 0, W, 960))
        draw_layer(c, b["split"]["bottom"], t, ctx, clip=(0, 960, W, 960))
        shape(c, C.wP([(0, 950), (W, 930), (W, 980), (0, 1000)], s=3), WHITE, INK, 6)
        for e in b.get("elements", []):
            if "until" in e and e["el"] not in ("caption", "bubble") and t > ctx["cue"](e["until"]): continue
            ELS[e["el"]](c, e, t, ctx)
    else:
        draw_layer(c, b, t, ctx)
    if ep.sting: draw_sting(c, ep.sting, ep.bstart[k] + t)
    if k == 0: f = eio(prog(t, 0, 0.25))
    elif k == len(ep.script["beats"]) - 1: f = 1 - eio(prog(t, d - 0.6, 0.6))
    else: f = 1.0
    if f < 0.999: shape(c, RR(0, 0, W, H, 0), (0, 0, 0, int(255 * (1 - f))))

def draw_sting(c, st, T):
    """Series title card: navy panel wipes in from the right, badge pops, wipes out to the left."""
    t0, t1, name, n = st
    if not (t0 <= T <= t1): return
    d = t1 - t0; u = T - t0; tin, tout = 0.16, 0.16
    if u < tin: off = W * (1 - eio(u / tin))
    elif u > d - tout: off = -W * eio((u - (d - tout)) / tout)
    else: off = 0.0
    c.save(); c.translate(off, 0)
    shape(c, RR(-40, 0, W + 40, H, 0), NAVY)
    for i in range(14):   # light rays
        a0 = i * math.pi / 7 + u * 0.4
        shape(c, PL([(540, 900), (540 + 1800 * math.cos(a0), 900 + 1800 * math.sin(a0)), (540 + 1800 * math.cos(a0 + 0.16), 900 + 1800 * math.sin(a0 + 0.16))]), (255, 255, 255, 14))
    k1 = pop(T, t0 + 0.08); k2 = pop(T, t0 + 0.22)
    lg = sprite("Adalat", 120, WHITE); iq = sprite("IQ", 120, GOLD)
    gap = -34; wl = lg[1] + iq[1] + gap
    draw_spr(c, lg, 540 - wl / 2 + lg[1] / 2, 620, k1); draw_spr(c, iq, 540 + wl / 2 - iq[1] / 2, 620, k1)
    say(c, name.upper(), 540, 780, 56, k1, "plain_gold")
    c.save(); c.translate(540, 1000); c.rotate(-0.04); c.scale(max(k2, 0.001), max(k2, 0.001))
    shape(c, C.wP([(-300, -110), (300, -110), (300, 110), (-300, 110)], s=4), GOLD, INK, 8); c.restore()
    draw_spr(c, sprite(f"EPISODE {n}", 110, NAVY), 540, 1000, k2, rot=-0.04)
    for i, (sx, sy) in enumerate([(200, 1180), (880, 840), (860, 1180), (220, 840)]):
        C.sparkle(c, sx, sy, 26 * pop(T, t0 + 0.3 + i * 0.05))
    c.restore()

def frame_to_img(s):
    s.flush(); a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()); return Image.fromarray(a[..., [2, 1, 0]].copy())

def render_video(ep, jobs=2):
    import concurrent.futures as cf
    n = len(ep.script["beats"]); (ep.dir / "beats").mkdir(exist_ok=True)
    order = sorted(range(n), key=lambda k: -(ep.bend[k] - ep.bstart[k]))
    groups = [order[i::jobs] for i in range(jobs)]
    with cf.ProcessPoolExecutor(jobs) as ex:
        list(ex.map(_render_group, [str(ep.dir)] * jobs, groups))
    lst = ep.dir / "beats" / "list.txt"
    lst.write_text("".join(f"file 'b{k:02d}.mp4'\n" for k in range(n)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(ep.dir / "video.mp4")], check=True)

def _render_group(d, ks):
    ep = Episode(d)
    for k in ks:
        f0, f1 = int(round(ep.bstart[k] * FPS)), int(round(ep.bend[k] * FPS))
        s, c = surface(); tmp = ep.dir / "beats" / f"b{k:02d}.tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                              "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
        for i in range(f1 - f0):
            t = (f0 + i) / FPS - ep.bstart[k]
            c.set_operator(cairo.OPERATOR_SOURCE); c.set_source_rgb(0, 0, 0); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
            c.save(); render_beat_frame(c, ep, k, t); c.restore()
            s.flush(); p.stdin.write(bytes(s.get_data()))
        p.stdin.close()
        if p.wait() != 0: raise SystemExit(f"ffmpeg failed on beat {k}")
        os.replace(tmp, ep.dir / "beats" / f"b{k:02d}.mp4")

def stills(ep, specs=None):
    out = ep.dir / "check"; out.mkdir(exist_ok=True)
    if not specs:
        specs = []
        for k in range(len(ep.script["beats"])):
            d = ep.bend[k] - ep.bstart[k]; specs.append((k, min(d - 0.05, max(0.6 * d, d - 0.8))))
    ims = []
    for k, t in specs:
        s, c = surface(); c.set_source_rgb(0, 0, 0); c.paint(); c.save(); render_beat_frame(c, ep, k, t); c.restore()
        im = frame_to_img(s); im.save(out / f"b{k:02d}_{t:.1f}.jpg", quality=85); ims.append(im.resize((216, 384)))
    cols = 8; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 222, rows * 390), "white")
    for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * 222, (i // cols) * 390))
    sheet.save(out / "sheet.jpg", quality=85); return out / "sheet.jpg"

# ====================================================================== cover
def cover(ep):
    cv = ep.script["cover"]
    s, c = surface(); c.set_source_surface(BG(cv.get("bg", "peach")), 0, 0); c.paint()
    cx, cy = 540, 1080
    for i in range(20):
        a0 = i / 20 * 2 * math.pi; a1 = a0 + math.pi / 20
        shape(c, PL([(cx, cy), (cx + 1600 * math.cos(a0), cy + 1600 * math.sin(a0)), (cx + 1600 * math.cos(a1), cy + 1600 * math.sin(a1))]), (255, 255, 255, 70))
    shape(c, E(cx, cy, 430), ("rad", cx, cy, 460, [(0, (255, 240, 225, 200)), (1, (255, 240, 225, 0))]))
    C.BOIL[0] = 0.0
    fake_ep = type("X", (), {})(); fake_ep.speaking = lambda who, t: False; fake_ep.mouth = lambda who, t: 0.0
    ctx = {"ep": fake_ep, "k": 0, "b0": 0, "d": 99, "cue": lambda x: 0.0}
    for e in cv.get("elements", []): ELS[e["el"]](c, e, 50.0, ctx)
    say(c, cv["tag"], 540, 330, 58, 1.0, "red", rot=-0.02)
    say(c, cv["title1"], 540, 470, 112, 1.0, "plain")
    say(c, cv["title2"], 540, 610, 150, 1.0, "plain_gold", rot=-0.02)
    badge = f'EP {ep.script["series"]["ep"]}' if ep.script.get("series") else cv.get("ep")
    if badge: say(c, badge, 200, 1640, 50, 1.0, "gold", rot=-0.04, pad=(26, 10))
    aw = sprite("Adalat", 64, WHITE, PB, 7)[1]; iw = sprite("IQ", 64, GOLD, PB, 7)[1]; x0 = 720 - (aw + iw - 34) / 2
    draw_spr(c, sprite("Adalat", 64, WHITE, PB, 7), x0 + aw / 2, 1640); draw_spr(c, sprite("IQ", 64, GOLD, PB, 7), x0 + aw - 34 + iw / 2, 1640)
    im = frame_to_img(s); im.save(ep.dir / "cover.jpg", quality=92)
    im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(ep.dir / "check" / "cover_gridcrop.jpg", quality=85)

# ====================================================================== sound
def sound(ep):
    from audio import build_bed
    build_bed(ep, str(ep.dir / "bed.wav"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ep.dir / "video.mp4"), "-i", str(ep.dir / "bed.wav"), "-i", str(ep.dir / "voice_tight.wav"),
                    "-filter_complex", "[1:a]aresample=48000,volume=0.55[b];[2:a]aresample=48000,pan=stereo|c0=c0|c1=c0,"
                    "acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80[v];[b][v]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", str(ep.dir / "reel.mp4")], check=True)

# ====================================================================== QA
def check(ep):
    probs, warns = [], []
    missing = []
    for k, b in enumerate(ep.script["beats"]):
        d = ep.bend[k] - ep.bstart[k]
        if d < 0.6: probs.append(f"beat {k} is only {d:.2f}s")
        layers = [b] + ([b["split"]["top"], b["split"]["bottom"]] if "split" in b else [])
        for L in layers:
            for e in L.get("elements", []):
                for key in ("at", "at1", "at2", "until"):
                    if isinstance(e.get(key), dict): ep.cue(e[key], k, missing)
                if e["el"] == "caption":
                    y = e.get("y", 300)
                    if not (SAFE_Y[0] <= y <= SAFE_Y[1]): probs.append(f'beat {k}: caption "{e["text"]}" at y={y} is outside the safe area')
                    if caption_width(e["text"], e.get("size", 80), e.get("style", "plain")) > 1000: warns.append(f'beat {k}: caption "{e["text"]}" shrunk to fit')
    used = [l for b in ep.script["beats"] for l in b["lines"]]
    for l in ep.script["lines"]:
        if l["id"] not in used: probs.append(f'line {l["id"]} is not placed in any beat')
    probs += [f"cue: {m}" for m in missing]
    total = ep.total
    if not 20 <= total <= 90: probs.append(f"duration {total:.1f}s outside 20–90s")
    if total > 70: warns.append(f"duration {total:.1f}s is long for a reel (aim ≤ 65s)")
    r = ep.dir / "reel.mp4"
    if r.exists():
        out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(r), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        try:
            I = float(out.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
            peak = float(out.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
            if abs(I + 14) > 1.5: probs.append(f"loudness {I} LUFS (want -14)")
            if peak > -0.8: probs.append(f"true peak {peak} dBFS too hot")
        except Exception: probs.append("could not measure loudness")
        fr = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets",
                                 "-of", "csv=p=0", str(r)], capture_output=True, text=True).stdout.strip() or 0)
        want = sum(int(round(ep.bend[k] * FPS)) - int(round(ep.bstart[k] * FPS)) for k in range(len(ep.script["beats"])))
        if abs(fr - want) > 2: probs.append(f"frame count {fr} != {want}")
        try:
            import audio
            ratio = audio.voice_over_bed(ep)
            if ratio < 8.5: probs.append(f"voice only {ratio:.1f} dB over music (want ≥ 9)")
        except Exception as ex: warns.append(f"voice/bed check skipped: {ex}")
    else: probs.append("reel.mp4 missing")
    if not (ep.dir / "cover.jpg").exists(): probs.append("cover.jpg missing")
    res = {"ok": not probs, "problems": probs, "warnings": warns, "duration": round(total, 2)}
    (ep.dir / "check.json").write_text(json.dumps(res, ensure_ascii=False, indent=2))
    return res

# ====================================================================== cli
if __name__ == "__main__":
    cmd, d = sys.argv[1], sys.argv[2]
    ep = Episode(d)
    if cmd in ("tighten", "all"):
        tighten(ep); ep = Episode(d)
    if cmd == "stills":
        specs = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[3:]]
        print(stills(ep, specs or None))
    if cmd in ("render", "all"):
        render_video(ep); sound(ep)
    if cmd in ("cover", "all"):
        (ep.dir / "check").mkdir(exist_ok=True); cover(ep)
    if cmd in ("check", "all"):
        res = check(ep); print(json.dumps(res, ensure_ascii=False, indent=2))
        if cmd == "check" and not res["ok"]: sys.exit(1)
        if cmd == "all": stills(ep)
