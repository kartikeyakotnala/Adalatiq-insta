"""Generate a story reel's voice track with ElevenLabs (run by GitHub Actions: story-voice.yml).

  python3 scripts/eleven_voice.py story/episodes/<id>

Reads <ep>/script.json (lines: id, speaker, text). Finds each speaker's voice by name in the account
(story/voices.json + script.json "voices"); designs and saves any voice that is missing.
Writes <ep>/voice.mp3 and <ep>/timings.json (per line: start, end, char_times), and records voice IDs in
story/voices.lock.json so every episode uses the same voices.
Needs env ELEVENLABS_API_KEY. Standard library only.
"""
import base64, json, os, subprocess, sys, urllib.error, urllib.request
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


def voice_ids(cast):
    lock_p = ROOT / "story/voices.lock.json"
    lock = json.loads(lock_p.read_text()) if lock_p.exists() else {}
    have = {v["name"].strip().lower(): v["voice_id"] for v in call("GET", "/v1/voices").get("voices", [])}
    out = {}
    for who, spec in cast.items():
        name = spec["name"]
        if lock.get(who) and lock[who] in have.values():
            out[who] = lock[who]; continue
        if name.lower() in have:
            out[who] = have[name.lower()]
        else:
            print(f"Designing a new voice for {who} ({name})")
            prev = call("POST", "/v1/text-to-voice/design", {"voice_description": spec["design"], "model_id": "eleven_multilingual_ttv_v2",
                                                             "auto_generate_text": True})["previews"]
            made = call("POST", "/v1/text-to-voice", {"voice_name": name, "voice_description": spec["design"][:1000],
                                                      "generated_voice_id": prev[0]["generated_voice_id"]})
            out[who] = made["voice_id"]
        lock[who] = out[who]
    lock_p.write_text(json.dumps(lock, indent=2))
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


def main(ep_dir):
    if not KEY: sys.exit("ELEVENLABS_API_KEY secret is missing (Settings -> Secrets and variables -> Actions).")
    ep = ROOT / ep_dir
    script = json.loads((ep / "script.json").read_text())
    cast = json.loads((ROOT / "story/voices.json").read_text()); cast.pop("_note", None)
    cast.update(script.get("voices", {}))
    speakers = {l["speaker"] for l in script["lines"]}
    ids = voice_ids({w: cast[w] for w in speakers})
    model = script.get("tts_model", "eleven_v3")
    timings, parts, offset = [], [], 0.0
    for n, group in enumerate(chunks(script["lines"])):
        inputs = [{"text": l["text"], "voice_id": ids[l["speaker"]]} for l in group]
        try:
            r = dialogue(inputs, model)
        except RuntimeError as e:
            if model != "eleven_v3" and ("model" in str(e).lower() or "422" in str(e)):
                print(f"{model} refused ({e}); retrying with eleven_v3"); model = "eleven_v3"; r = dialogue(inputs, model)
            else: raise
        part = ep / f"voice_part{n}.mp3"; part.write_bytes(base64.b64decode(r["audio_base64"])); parts.append(part)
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
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(part)],
                                   capture_output=True, text=True).stdout.strip())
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
