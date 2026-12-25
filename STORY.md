# Story reels (chibi style)

A story reel is a 55–70 s vertical cartoon that tells one everyday legal problem as a story:
**Rahul** (the everyman hero) gets into trouble, a **male narrator** (voice-over) explains three rules,
and it ends on the AdalatIQ card. Built by `story/engine.py` from a `script.json`; voiced by ElevenLabs through the
`Story reel voice` GitHub Action; posted together with the carousel by `Publish to Instagram`.

## Setup (once per machine)
```
pip install cairocffi scipy numpy pillow --break-system-packages   # ffmpeg must be installed
```

## Files
```
story/engine.py        renderer: tighten audio, render frames, music+SFX, cover, automated QA
story/audio.py         music bed (moods) + sound effects generated from the script's elements
story/chibi.py         characters: rahul, nyaya, scammer, sharma (draw your own for new roles)
story/voices.json      cast voices (name + design prompt); voices.lock.json = IDs in the ElevenLabs account
scripts/eleven_voice.py  run by .github/workflows/story-voice.yml (needs secret ELEVENLABS_API_KEY)
story/examples/        a complete script to copy from (Ep 2, UPI "galti se paise" scam)
story/episodes/<id>/   one folder per reel: script.json, voice.mp3, timings.json, timeline.json, check.json
```

## Voice gate (audio only for a finalised, verified script)
`eleven_voice.py` refuses to make audio unless `script.json` has `"status": "verified"` and
`"verification": {"report": "story/episodes/<id>/factcheck.md", "checked": "<date>"}` pointing to the independent
fact-check report committed in the repo. Write the report first, fix everything it flags, then set the status.
Changing any line after verification means re-checking it.

## Voices
`story/voices.json` lists the recurring cast with the kind of Hindi voice each needs (gender, age, use case).
The first time a character speaks, the job picks the best-matching Hindi voice from the ElevenLabs Voice Library,
adds it to the account under the character's name and records it in `story/voices.lock.json`; after that the same
voice is always reused. To re-cast someone, delete their entry from voices.lock.json (and optionally the voice in
ElevenLabs) and run the job with `--cast`, which also saves a sample of every character to `story/cast/<who>.mp3`.

## Writing script.json
Copy `story/examples/ep02-galti-se-paise.json`. Keys:
- `lines`: `{id, speaker, text}` in speaking order. Speakers: `narrator` (male voice-over), `rahul`, `scammer`, `sharma`,
  or a new one defined under `"voices": {"<who>": {"name": "...", "design": "<voice prompt>"}}`.
  Text is **Hindi in Devanagari** (ElevenLabs pronounces it far better than Roman Hinglish), emotion tags in
  `[brackets]`, numbers spelled out digit by digit (वन-नाइन-थ्री-ज़ीरो). One sentence or phrase per line, so cues are precise.
  **The narrator is male** (speaker `narrator`, voice-over, not drawn): masculine Hindi ("आइए समझाता हूँ"). Nyaya appears only in carousels.
- `beats`: one per scene (hard cut between beats, 1.2–7 s each). Each beat lists the `lines` it covers (in order,
  every line exactly once), a background `bg` (day, night, room, office, peach, mint, pink, lemon, alert, dusk, navy, sky;
  or a timeline `[[cue, "bg"], ...]`), optional `cam` (`{"from": [cx, cy, zoom], "to": [...]}` or `{"keys": [[cue, [cx,cy,z]], ...]}`),
  `shake` (list of cues), `music` mood when it changes (playful, tense, bright, urgent, happy, calm), `alarm: true`,
  and `elements`. A beat may instead be a `split` screen: `{"split": {"top": {bg, cam, elements}, "bottom": {...}}, "elements": [captions]}`.
- **Cues** (when something appears): seconds from the beat start (`1.2`), `{"line": "l05"}` (line start),
  `{"line": "l05", "word": "गायब", "offset": 0.1}` (the moment that word is spoken), `{"line": "l05", "end": true}`, or `"end-0.5"`.
- **Elements** (world space unless noted; `until`/`from` cues hide/show any element):
  - `char`: `who, x, y (feet), s, flip, mood, pose` (mood/pose may be timelines `[[cue, value], ...]`), `enter {from, at}`,
    `hop` (px), `look`, `props {halo: cue, ring: cue}`. Mouths move automatically while that speaker's line plays.
    Rahul moods: neutral worried shock cry happy confident · poses: idle phone cheer thumbs.
    Nyaya moods: smile happy serious think wink · poses: idle point wave hips think.
  - `phone`: `x, y, s, screen` — `balance {from, to, sub, change(cue), change_dur}`, `lock {time, day, notif {sender, text, at}}`,
    `pin {x_at}`, `app {rows: [[label, value]], note, check_at}`, `text {title, lines: [{text, me, at}]}` (chat).
  - `doc`: card with `header, body, stamp {text, at, style, size, crack}`.  `icon`: bank court police shop hospital house office document.
  - `bubble`: speech bubble `{x, y, text, at, until, tail}`.  `fx`: qmarks sparkles hearts rain drops.  `clock` (`style`: sweep | wall).
  - `cash` (notes burst), `bignum` (helpline number with ripples), `browser` (URL typing) — screen-ish props.
  - Screen space: `caption {text, at, until, x, y, size, style, rot}` with styles gold red navy white plain plain_gold plain_navy small;
    `rule {num, line1, line2, at, at1, at2}` (navy rule card); `endcard {cues: [logo, url, comment]}`; `flash`, `rewind`, `tint`.
  - Keep captions between y 200 and 1700 (Instagram covers the rest) and under ~22 characters per line; `check` enforces it.
- `cover`: `{bg, tag, title1, title2, ep, elements}` — Rahul in the episode's key emotion with its props (screen space).

## Story rules
- Hook format: 0–4 s shock result with a ₹/number → "...aaiye samjhati hoon" → rewind the story → 3 numbered rules
  (Nyaya on screen, rule cards) → Rahul's one-line lesson → AdalatIQ end card + comment prompt.
- ~140 spoken words; audio is played at 1.2x (script "speed", default 1.2) so reels land at 55–65 s. Mostly the narrator; other characters get 1–2 short lines.
- Every legal claim must come from the carousel's fact-checked `post.json` (government sources). Nothing new.
- Captions are Hinglish in Roman letters; the end card carries "Legal awareness, not legal advice."

## Series card
`"series": {"name", "ep", "after": "l01"}` inserts a ~1 s title card ("AdalatIQ Awareness Series · EPISODE N") right after the hook line, with a silent gap held for it in `tighten`, and sets the cover badge to EP N. See POSTING.md.
