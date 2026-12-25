"""Generate a story reel's voice track with ElevenLabs (run by GitHub Actions: story-voice.yml).

  python3 scripts/eleven_voice.py story/episodes/<id>

Reads <ep>/script.json (lines: id, speaker, text). Finds each speaker's voice by name in the account
(story/voices.json + script.json "voices"); designs and saves any voice that is missing.
Writes <ep>/voice.mp3 and <ep>/timings.json (per line: start, end, char_times), and records voice IDs in
story/voices.lock.json so every episode uses the same voices.
Needs env ELEVENLABS_API_KEY. Standard library only.
"""
import base64, json, os, subprocess, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.elevenlabs.io"
KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()


def call(method, path, body=None, timeout=300):
    req = urllib.request.Request(API + path, method=method, headers={"xi-api-key": KEY, "Content-Type": "application/json"},
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"ElevenLabs {method} {path}: HTTP {e.code} {e.read().decode(errors='replace')[:400]}")


_TIER = []
FORCE_DESIGN = []
def tier():
    if not _TIER:
        try: _TIER.append(call("GET", "/v1/user/subscription").get("tier", "unknown"))
        except RuntimeError: _TIER.append("unknown")
    return _TIER[0]


def pick_library_voice(who, spec, taken):
    """Best Hindi voice in the ElevenLabs Voice Library for this character (None if the library is unavailable)."""
    if FORCE_DESIGN or tier() == "free":
        print("ElevenLabs free plan: library voices can't be used through the API, so voices will be designed."); return None
    q = {"language": spec.get("language", "hi"), "gender": spec.get("gender", ""), "age": spec.get("age", ""), "page_size": 100}
    try:
        found = call("GET", "/v1/shared-voices?" + urllib.parse.urlencode({k: v for k, v in q.items() if v}))["voices"]
        if len(found) < 3:      # widen: drop the age filter
            q.pop("age"); found += call("GET", "/v1/shared-voices?" + urllib.parse.urlencode({k: v for k, v in q.items() if v}))["voices"]
    except RuntimeError as e:
        print(f"Voice Library not available ({e}); will design a voice instead."); return None
    want = spec.get("use_cases", [])
    def score(v):
        s = 0.0
        if spec.get("age") and v.get("age") == spec["age"]: s += 6          # right age matters most
        if spec.get("gender") and (v.get("gender") or "").lower() == spec["gender"]: s += 6
        if v.get("use_case") in want: s += 3 - want.index(v["use_case"]) * 0.5
        if v.get("category") in ("professional", "high_quality"): s += 1.5
        if (v.get("language") or "").lower() == "hi": s += 2
        acc = (v.get("accent") or "").lower()
        if acc and not any(a in acc for a in ("standard", "indian", "hindi", "north", "delhi", "mumbai", "neutral")): s -= 10   # e.g. a Peruvian "grandpa"
        if v.get("live_moderation_enabled"): s -= 5
        if v.get("notice_period"): s -= 0.5
        text = " ".join(str(v.get(k) or "") for k in ("name", "descriptive", "description", "use_case")).lower()
        s += 2.5 * sum(w in text for w in spec.get("prefer", []))
        s -= 8 * sum(w in text for w in spec.get("avoid", []))
        s += min(3.0, (v.get("usage_character_count_1y") or 0) / 2e7)
        s += min(1.0, (v.get("cloned_by_count") or 0) / 2e4)
        return s
    ok = [v for v in found if v.get("voice_id") not in taken and v.get("free_users_allowed", True) is not None]
    if not ok: return None
    best = max(ok, key=score)
    print(f"{who}: chose library voice '{best.get('name')}' ({best.get('gender')}, {best.get('age')}, {best.get('accent')}, "
          f"{best.get('use_case')}, {best.get('descriptive')})")
    made = call("POST", f"/v1/voices/add/{best['public_owner_id']}/{best['voice_id']}", {"new_name": spec["name"]})
    return made["voice_id"], best["voice_id"], best.get("name")


def voice_ids(cast):
    lock_p = ROOT / "story/voices.lock.json"
    lock = json.loads(lock_p.read_text()) if lock_p.exists() else {}
    mine = call("GET", "/v1/voices").get("voices", [])
    have = {v["voice_id"] for v in mine}
    own = {v["name"].strip().lower(): v["voice_id"] for v in mine if v.get("category") in ("generated", "cloned")}
    by_name = {v["name"].strip().lower(): v["voice_id"] for v in mine}
    taken = {x.get("library_id") for x in lock.values() if isinstance(x, dict)}
    out = {}
    for who, spec in cast.items():
        if spec.get("use"):                                   # pinned by the owner
            vid = by_name.get(spec["use"].strip().lower())
            if not vid: sys.exit(f"Pinned voice '{spec['use']}' for {who} is not in the ElevenLabs account (My Voices).")
            out[who] = vid; lock[who] = {"voice_id": vid, "source": "pinned", "name": spec["use"]}
            lock_p.write_text(json.dumps(lock, indent=2, ensure_ascii=False)); print(f"{who}: pinned voice '{spec['use']}'"); continue
        entry = lock.get(who)
        if isinstance(entry, dict) and entry.get("voice_id") in have and not (FORCE_DESIGN and entry.get("source") == "library"):
            out[who] = entry["voice_id"]; continue
        if FORCE_DESIGN and spec["name"].lower() in own:
            out[who] = own[spec["name"].lower()]; lock[who] = {"voice_id": out[who], "source": "account"}
            lock_p.write_text(json.dumps(lock, indent=2, ensure_ascii=False)); print(f"{who}: using your own voice '{spec['name']}'"); continue
        pick = pick_library_voice(who, spec, taken)
        if pick:
            vid, lib_id, lib_name = pick
            lock[who] = {"voice_id": vid, "library_id": lib_id, "library_name": lib_name, "source": "library"}
            taken.add(lib_id)
        else:
            if FORCE_DESIGN and tier() in ("free", "unknown"):
                sys.exit("This ElevenLabs plan can't use Voice Library voices or create voices through the API "
                         "(both need a paid plan). Upgrade to Starter, or generate the audio in the ElevenLabs website and upload it.")
            print(f"Designing a new voice for {who} ({spec['name']})")
            prev = call("POST", "/v1/text-to-voice/design", {"voice_description": spec["design"], "model_id": "eleven_multilingual_ttv_v2",
                                                             "auto_generate_text": True})["previews"]
            made = call("POST", "/v1/text-to-voice", {"voice_name": spec["name"], "voice_description": spec["design"][:1000],
                                                      "generated_voice_id": prev[0]["generated_voice_id"]})
            vid = made["voice_id"]; lock[who] = {"voice_id": vid, "source": "designed"}
        out[who] = vid
        lock_p.write_text(json.dumps(lock, indent=2, ensure_ascii=False))
    return out


def chunks(lines, limit=1800):
    cur, n = [], 0
    for l in lines:
        if cur and n + len(l["text"]) > limit:
            yield cur; cur, n = [], 0
        cur.append(l); n += len(l["text"])
    if cur: yield cur


def dialogue(inputs, model):
    body = {"inputs": inputs, "model_id": model, "settings": {"stability": 0.5, "similarity": 0.75}}
    return call("POST", "/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", body, timeout=600)


def char_times_for(text, seg_chars, seg_times, fallback):
    """Map each character of the line text to a start time, walking the returned alignment in order."""
    out, j, last = [], 0, fallback
    for ch in text:
        k = j
        while k < len(seg_chars) and k < j + 6 and seg_chars[k] != ch: k += 1
        if k < len(seg_chars) and seg_chars[k] == ch:
            last = seg_times[k]; j = k + 1
        out.append(last)
    return out


def load_cast():
    cast = json.loads((ROOT / "story/voices.json").read_text()); cast.pop("_note", None); return cast


def cast_samples():
    """Pick (or reuse) every recurring character's voice and save a short sample of each to story/cast/<who>.mp3."""
    cast = load_cast(); ids = voice_ids(cast); out = ROOT / "story/cast"; out.mkdir(exist_ok=True)
    for who, spec in cast.items():
        r = dialogue([{"text": spec["sample"], "voice_id": ids[who]}], "eleven_v3")
        (out / f"{who}.mp3").write_bytes(base64.b64decode(r["audio_base64"]))
        print(f"Sample saved: story/cast/{who}.mp3")


def main(ep_dir):
    if not KEY: sys.exit("ELEVENLABS_API_KEY secret is missing (Settings -> Secrets and variables -> Actions).")
    if ep_dir == "--cast":
        return cast_samples()
    if ep_dir == "--list":       # account overview, uses no credits
        try: sub = call("GET", "/v1/user/subscription")
        except RuntimeError as e: sub = {}; print(f"(plan details not readable: {str(e)[:120]})")
        print(f"Plan: {sub.get('tier')} | credits used {sub.get('character_count')} of {sub.get('character_limit')} | "
              f"custom voices {sub.get('voice_slots_used', '?')} of {sub.get('voice_limit')} | resets {sub.get('next_character_count_reset_unix')}")
        for v in call("GET", "/v1/voices").get("voices", []):
            lab = v.get("labels") or {}
            print(f"VOICE {v.get('name')!r} | {v.get('category')} | {lab.get('gender')} {lab.get('age')} {lab.get('accent')} | {v.get('voice_id')}")
        return
    ep = ROOT / ep_dir
    script = json.loads((ep / "script.json").read_text())
    # Gate: audio is only made for a finalised, fact-checked script.
    v = script.get("verification") or {}
    if script.get("status") != "verified" or not v.get("report") or not (ROOT / v["report"]).exists():
        sys.exit("Refusing to voice: script.json must have \"status\": \"verified\" and \"verification\": {\"report\": "
                 "\"<path to the independent fact-check report in the repo>\"} pointing to an existing file.")
    cast = load_cast(); cast.update(script.get("voices", {}))
    speakers = {l["speaker"] for l in script["lines"]}
    ids = voice_ids({w: cast[w] for w in speakers})
    model = script.get("tts_model", "eleven_v3")
    timings, parts, offset = [], [], 0.0
    for n, group in enumerate(chunks(script["lines"])):
        inputs = [{"text": l["text"], "voice_id": ids[l["speaker"]]} for l in group]
        try:
            r = dialogue(inputs, model)
        except RuntimeError as e:
            if "paid_plan_required" in str(e) and not FORCE_DESIGN:
                print("Library voices need a paid ElevenLabs plan; switching to designed voices.")
                FORCE_DESIGN.append(1); ids = voice_ids({w: cast[w] for w in speakers})
                inputs = [{"text": l["text"], "voice_id": ids[l["speaker"]]} for l in group]; r = dialogue(inputs, model)
            elif model != "eleven_v3" and ("model" in str(e).lower() or "422" in str(e)):
                print(f"{model} refused ({e}); retrying with eleven_v3"); model = "eleven_v3"; r = dialogue(inputs, model)
            else: raise
        part = ep / f"voice_part{n}.mp3"; part.write_bytes(base64.b64decode(r["audio_base64"])); parts.append(part)
        # keep the raw response (minus audio) so a later failure never wastes the credits just spent
        (ep / f"voice_part{n}.json").write_text(json.dumps({k: v for k, v in r.items() if k != "audio_base64"}, ensure_ascii=False))
        al = r.get("alignment") or r.get("normalized_alignment") or {}
        chars, starts = al.get("characters", []), al.get("character_start_times_seconds", [])
        for i, l in enumerate(group):
            segs = [s for s in r["voice_segments"] if s["dialogue_input_index"] == i]
            if not segs: sys.exit(f"No audio came back for line {l['id']}")
            a, b = min(s["start_time_seconds"] for s in segs), max(s["end_time_seconds"] for s in segs)
            cs, ce = min(s["character_start_index"] for s in segs), max(s["character_end_index"] for s in segs)
            ct = char_times_for(l["text"], chars[cs:ce], starts[cs:ce], a)
            timings.append({"id": l["id"], "speaker": l["speaker"], "text": l["text"], "start": a + offset, "end": b + offset,
                            "char_times": [t + offset for t in ct]})
        try:
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(part)],
                                       capture_output=True, text=True).stdout.strip())
        except (OSError, ValueError):
            ends = al.get("character_end_times_seconds") or [max(s["end_time_seconds"] for s in r["voice_segments"])]
            dur = max(ends) + 0.3
        offset += dur
    if len(parts) == 1: parts[0].rename(ep / "voice.mp3")
    else:
        lst = ep / "parts.txt"; lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(ep / "voice.mp3")], check=True)
        for p in parts: p.unlink()
        lst.unlink()
    (ep / "timings.json").write_text(json.dumps({"model": model, "lines": timings}, ensure_ascii=False, indent=1))
    print(f"Voice done: {len(timings)} lines, {offset:.1f}s, model {model}")


if __name__ == "__main__":
    main(sys.argv[1])
