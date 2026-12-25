"""Music bed + automatic sound effects for a story reel, ducked under the voice."""
import subprocess, wave
import numpy as np
from scipy.signal import butter, lfilter

SR = 44100

def _load(path):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32)

class Mixer:
    def __init__(self, total):
        self.N = int(total * SR) + SR
        self.mus = np.zeros((self.N, 2)); self.sfx = np.zeros((self.N, 2)); self.rng = np.random.default_rng(7)
    def add(self, buf, sig, at, g=1.0, pan=0.0):
        i = int(at * SR)
        if i >= self.N or i < 0: return
        j = min(self.N, i + len(sig)); s = sig[: j - i] * g
        buf[i:j, 0] += s * (1 - pan) * 0.7; buf[i:j, 1] += s * (1 + pan) * 0.7

def hz(m): return 440 * 2 ** ((m - 69) / 12)
def T(d): return np.arange(int(d * SR)) / SR
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return lfilter(b, a, x)

# ---------------- instruments ----------------
def kalimba(M, buf, m, at, g=0.16, pan=0.0):
    t = T(1.4); f = hz(m)
    s = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4.1 * t) * np.exp(-t * 30)) * np.exp(-t * 4.2)
    s[:80] *= np.linspace(0, 1, 80); M.add(buf, s, at, g, pan)
def bass(M, m, at, d=0.4, g=0.22):
    t = T(d); s = np.sin(2 * np.pi * hz(m) * t) * np.minimum(1, t / 0.01) * np.exp(-t * 4); s[-300:] *= np.linspace(1, 0, 300); M.add(M.mus, s, at, g)
def shaker(M, at, g=0.03):
    t = T(0.06); M.add(M.mus, bp(M.rng.normal(0, 1, len(t)), 5000, 12000) * np.exp(-t * 70), at, g, 0.3)
def kick(M, at, g=0.25):
    t = T(0.3); f = 50 + 90 * np.exp(-t * 30); M.add(M.mus, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 10), at, g)
def pad(M, notes, at, d, g=0.06):
    t = T(d); s = sum(np.sin(2 * np.pi * hz(m) * t + i) + 0.3 * np.sin(4 * np.pi * hz(m) * t) for i, m in enumerate(notes)) / len(notes)
    e = np.minimum(1, t / 0.4) * np.minimum(1, np.maximum(0, d - t) / 0.5); M.add(M.mus, lp(s * e, 2500), at, g)

C_, F_, G_, Am, Dm, Em = [60, 64, 67], [53, 57, 60], [55, 59, 62], [57, 60, 64], [50, 53, 57], [52, 55, 59]
MOODS = {"playful": ([Am, F_, C_, G_], 104, True, True, False, 0.9),
         "tense": ([[57, 60, 64], [53, 57, 60], [52, 56, 59], [57, 60, 64]], 80, True, False, True, 0.8),
         "bright": ([C_, G_, Am, F_], 104, True, True, False, 1.0),
         "urgent": ([Dm, [52, 56, 59], Am, Em], 120, False, True, True, 0.85),
         "happy": ([F_, G_, C_, C_], 104, True, True, False, 1.0),
         "calm": ([F_, C_, Dm, G_], 88, True, False, False, 0.8)}

def section(M, t0, t1, mood):
    chords, bpm, melody, drums, dark, g = MOODS[mood]
    beat = 60 / bpm; t = t0; i = 0
    while t < t1 - 0.05:
        ch = chords[(i // 4) % len(chords)]
        if i % 4 == 0: pad(M, ch, t, min(beat * 4 + 0.3, t1 - t + 0.3), 0.07 * g)
        bass(M, ch[0] - 12, t, beat * 0.9, 0.2 * g)
        if drums:
            if i % 2 == 0: kick(M, t, 0.2 * g)
            shaker(M, t + beat / 2, 0.03 * g)
        if melody:
            kalimba(M, M.mus, ch[[0, 2, 1, 2][i % 4]] + (12 if not dark else 0), t, 0.12 * g, pan=0.25 if i % 2 else -0.25)
            if i % 2 == 1: kalimba(M, M.mus, ch[2] + (12 if not dark else 0), t + beat / 2, 0.07 * g, pan=0.4)
        t += beat; i += 1

# ---------------- sound effects ----------------
def ding(M, at, m=88, g=0.25): kalimba(M, M.sfx, m, at, g); kalimba(M, M.sfx, m + 7, at + 0.07, g * 0.8)
def popfx(M, at, g=0.28, f0=480):
    t = T(0.11); f = f0 + 1500 * t / 0.11; M.add(M.sfx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 32), at, g)
def boing(M, at, g=0.2, f0=300):
    t = T(0.45); f = f0 * (1 + 0.6 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4)); M.add(M.sfx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6), at, g)
def slide_down(M, at, d=1.0, g=0.18):
    t = T(d); f = 1400 * (1 - 0.8 * t / d)
    M.add(M.sfx, np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.15 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, (d - t) / 0.1), at, g)
def impact(M, at, g=0.5):
    t = T(1.0); s = np.sin(2 * np.pi * (45 + 60 * np.exp(-t * 12)) * t) * np.exp(-t * 4) + lp(M.rng.normal(0, 1, len(t)), 1800) * np.exp(-t * 18) * 0.6
    M.add(M.sfx, s, at, g)
def glass(M, at, g=0.25):
    for k in range(14): kalimba(M, M.sfx, int(M.rng.integers(92, 104)), at + M.rng.uniform(0, 0.25), 0.05, M.rng.uniform(-.6, .6))
    t = T(0.3); M.add(M.sfx, bp(M.rng.normal(0, 1, len(t)), 3000, 9000) * np.exp(-t * 14), at, g)
def whoosh(M, at, d=0.35, g=0.16):
    t = T(d); M.add(M.sfx, bp(M.rng.normal(0, 1, len(t)), 500, 4000) * np.sin(np.linspace(0, np.pi, len(t))) ** 2, at, g)
def tick(M, at, g=0.12):
    t = T(0.03); M.add(M.sfx, bp(M.rng.normal(0, 1, len(t)), 2500, 9000) * np.exp(-t * 200), at, g)
def ring(M, at, d=1.4, g=0.15):
    x = 0.0
    while x < d:
        t = T(0.4); s = (np.sin(2 * np.pi * 1320 * t) + np.sin(2 * np.pi * 1660 * t)) * (np.sin(2 * np.pi * 22 * t) > 0) * 0.5
        M.add(M.sfx, s * np.minimum(1, (0.4 - t) / 0.02), at + x, g); x += 0.6
def buzzer(M, at, g=0.22):
    t = T(0.55); s = np.sign(np.sin(2 * np.pi * 140 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 147 * t)) * 0.5
    M.add(M.sfx, lp(s, 1400) * np.minimum(1, (0.55 - t) / 0.05), at, g)
def alarm(M, at, d=1.6, g=0.14):
    x = 0.0; k = 0
    while x < d:
        t = T(0.25); M.add(M.sfx, np.sin(2 * np.pi * (880 if k % 2 == 0 else 660) * t) * np.minimum(1, (0.25 - t) / 0.02), at + x, g); x += 0.27; k += 1
def chime_up(M, at, g=0.16):
    for i, m in enumerate((84, 88, 91, 96)): kalimba(M, M.sfx, m, at + i * 0.07, g, (i - 1.5) * 0.3)
def rewind(M, at, d=0.45, g=0.12):
    t = T(d); f = 600 + 1800 * t / d; M.add(M.sfx, lp(np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.sin(2 * np.pi * 40 * t) > 0), 4000), at, g)
def clicks(M, at, d, g=0.08):
    x = 0.0
    while x < d: tick(M, at + x + M.rng.uniform(0, 0.04), g); x += 0.12

def element_sfx(M, ep, k, e):
    b0 = ep.bstart[k]; cue = lambda x: b0 + ep.cue(x, k)
    el = e["el"]
    if el == "caption": popfx(M, cue(e.get("at", 0)))
    elif el == "rule":
        whoosh(M, cue(e.get("at", 0)) - 0.1); popfx(M, cue(e.get("at1", e.get("at", 0))), 0.25, 520); popfx(M, cue(e.get("at2", e.get("at1", e.get("at", 0)))), 0.25, 560)
    elif el == "bubble": popfx(M, cue(e.get("at", 0)), 0.25, 400)
    elif el == "char":
        if e.get("enter"): whoosh(M, cue(e["enter"].get("at", 0)))
        p = e.get("props", {})
        if "halo" in p: chime_up(M, cue(p["halo"]), 0.14)
        if "ring" in p: ring(M, cue(p["ring"]), 1.4)
        if e.get("hop"):
            for i in range(3): boing(M, b0 + i * 0.62, 0.1, 380)
    elif el == "phone":
        sc = e.get("screen", {}); kind = sc.get("kind")
        if kind == "balance":
            if sc.get("sub"): ding(M, b0 + 0.3, 91, 0.22)
            t0 = cue(sc.get("change", 1.3)); d = sc.get("change_dur", 1.0); slide_down(M, t0, d); impact(M, t0 + d, 0.45)
        elif kind == "lock" and sc.get("notif"): ding(M, cue(sc["notif"].get("at", 0.5)), 84, 0.25)
        elif kind == "pin" and "x_at" in sc: buzzer(M, cue(sc["x_at"]))
        elif kind == "app" and "check_at" in sc: ding(M, cue(sc["check_at"]), 88, 0.22)
        elif kind == "text":
            for ln in sc.get("lines", []): popfx(M, cue(ln.get("at", 0)), 0.2, 700)
    elif el == "coin":
        for t0 in [cue(e.get("at", 0))] + [cue(x) for x in e.get("spin_at", [])]:
            whoosh(M, t0, 0.5, 0.08); kalimba(M, M.sfx, 96, t0 + 0.55, 0.16); kalimba(M, M.sfx, 103, t0 + 0.62, 0.12)
        if e.get("stamp"): impact(M, cue(e["stamp"]["at"]), 0.5)
    elif el == "doc" and e.get("stamp"):
        t0 = cue(e["stamp"]["at"]); impact(M, t0, 0.6); glass(M, t0)
    elif el == "fx":
        t0 = cue(e.get("at", 0))
        if e["kind"] == "qmarks":
            for i in range(3): boing(M, t0 + i * 0.18, 0.16, 300 + i * 60)
        elif e["kind"] == "sparkles": chime_up(M, t0, 0.12)
        elif e["kind"] == "hearts": kalimba(M, M.sfx, 96, t0, 0.1)
    elif el == "clock":
        t0 = cue(e.get("at", 0))
        if e.get("style", "sweep") == "sweep":
            impact(M, t0, 0.3); ding(M, t0 + 0.4, 79, 0.18)
            for i in range(12): tick(M, t0 + i * 0.25, 0.13)
        else:
            for i in range(4): tick(M, t0 + i * 0.33)
    elif el == "bignum":
        t0 = cue(e.get("at", 0)); impact(M, t0, 0.45); ring(M, t0 + 0.6, 1.2, 0.1)
    elif el == "browser":
        t0 = cue(e.get("at", 0)); clicks(M, t0 + 0.2, 1.6); popfx(M, t0 + 2.0, 0.25)
    elif el == "cash":
        t0 = cue(e.get("at", 0)); ding(M, t0, 100, 0.3); ding(M, t0 + 0.08, 103, 0.25)
        for i in range(18): kalimba(M, M.sfx, int(M.rng.integers(96, 108)), t0 + M.rng.uniform(0, 0.6), 0.05, M.rng.uniform(-.6, .6))
    elif el == "endcard":
        cs = [cue(x) for x in e.get("cues", [0, 1.5, 2.5])]
        chime_up(M, cs[0], 0.2); popfx(M, cs[1], 0.3); popfx(M, cs[2]); popfx(M, cs[2] + 0.4); popfx(M, cs[2] + 1.4, 0.22)
    elif el == "rewind": rewind(M, ep.bend[k] - e.get("dur", 0.45))

def build_bed(ep, out):
    M = Mixer(ep.total)
    beats = ep.script["beats"]; mood = "playful"; sec = []
    for k, b in enumerate(beats):
        m = b.get("music", mood)
        if not sec or m != sec[-1][2]: sec.append([ep.bstart[k], ep.bend[k], m])
        else: sec[-1][1] = ep.bend[k]
        mood = m
    for t0, t1, m in sec: section(M, t0, t1, m)
    for k, b in enumerate(beats):
        if k: whoosh(M, ep.bstart[k] - 0.12, 0.3, 0.1)
        if b.get("alarm"): alarm(M, ep.bstart[k])
        for s_ in b.get("shake", []): impact(M, ep.bstart[k] + ep.cue(s_, k), 0.4)
        layers = [b] + ([b["split"]["top"], b["split"]["bottom"]] if "split" in b else [])
        for L in layers:
            for e in L.get("elements", []): element_sfx(M, ep, k, e)
    if getattr(ep, "sting", None):   # series card: whoosh in, chime, whoosh out
        t0, t1 = ep.sting[0], ep.sting[1]
        whoosh(M, t0 - 0.05, 0.3, 0.2); chime_up(M, t0 + 0.2, 0.2); ding(M, t0 + 0.24, 91, 0.22); whoosh(M, t1 - 0.2, 0.3, 0.16)
    v = _load(ep.dir / "voice_tight.wav")
    env = np.convolve(np.abs(v), np.ones(int(0.03 * SR)) / int(0.03 * SR), "same"); act = (env > 0.01).astype(np.float64)
    a1, a2 = 1 - np.exp(-1 / (0.05 * SR)), 1 - np.exp(-1 / (0.4 * SR))
    g = np.maximum(lfilter([a1], [1, -(1 - a1)], act), lfilter([a2], [1, -(1 - a2)], act)).clip(0, 1)
    g = np.pad(g, (0, max(0, M.N - len(g))))[: M.N]
    mix = M.mus * (10 ** (-11 * g / 20))[:, None] * 0.55 + M.sfx * (10 ** (-4 * g / 20))[:, None] * 0.9
    mix = mix[: int(ep.total * SR)]
    fo = int(0.7 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.5
    with wave.open(out, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((mix * 32767).astype(np.int16).tobytes())

def voice_over_bed(ep):
    if getattr(ep, "sting", None):   # series card: whoosh in, chime, whoosh out
        t0, t1 = ep.sting[0], ep.sting[1]
        whoosh(M, t0 - 0.05, 0.3, 0.2); chime_up(M, t0 + 0.2, 0.2); ding(M, t0 + 0.24, 91, 0.22); whoosh(M, t1 - 0.2, 0.3, 0.16)
    v = _load(ep.dir / "voice_tight.wav"); b = _load(ep.dir / "bed.wav") * 0.55
    n = min(len(v), len(b)); v, b = v[:n], b[:n]
    act = np.convolve(np.abs(v), np.ones(2048) / 2048, "same") > 0.01
    if act.sum() < SR: return 99.0
    return float(20 * np.log10(np.sqrt((v[act] ** 2).mean()) / (np.sqrt((b[act] ** 2).mean()) + 1e-9)))
