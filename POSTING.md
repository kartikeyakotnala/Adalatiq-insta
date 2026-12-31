# Posting to Instagram

For a one-off post made in a chat: research and fact-check it as in WEEKLY_BUILD.md, render it with
`scripts/render_explainer.py` (the default style), then post it as below.

Posting is on request. Nothing posts on a timer.

**Shorthand "MPU" (make, post, upload).** When the owner says **MPU**, make and publish, in one go and without
asking anything: the next fact-checked carousel from `queue/` **plus a story reel on the same topic**. The owner
does not approve anything; the fact-checks and `engine.py check` are the gates.

1. Attach the repo if needed, `git pull`. Take the first folder in `queue/` (if the queue is empty, research and
   fact-check one new topic as in WEEKLY_BUILD.md and render its carousel first). Check its row in the latest
   `reports/week-*.md`.
2. Write `story/episodes/<post-id>/script.json` from that post's `post.json` only (see STORY.md): Rahul's story,
   male narrator voice-over, 3 rules, end card, cover. Also write `reel_caption.txt`: a short curious/relatable
   hook line (e.g. "Har ghar mein ek Rahul hota hai 😭 … tag karo"), "Reel poori dekho 🙏", the key helpline/portal
   from the post, the AI/not-legal-advice disclaimer, "Like & follow @adalatiq…", the adalatiq.com line and the fixed
   hashtags from WEEKLY_BUILD.md.
3. Independent check: spawn an agent that has not seen your drafting; give it `post.json`, its sources and the new
   script lines + captions + reel caption. Every claim must match post.json/its sources; cut anything else.
   Save its report as `story/episodes/<post-id>/factcheck.md`, fix what it flags, then mark the script final:
   `"status": "verified", "verification": {"report": "story/episodes/<post-id>/factcheck.md", "checked": "<date>"}`.
   The voice job refuses any script without this, so no audio is ever made from an unchecked script.
4. Commit + push the script, then voice it:
   `gh api -X POST repos/kartikeyakotnala/Adalatiq-insta/actions/workflows/story-voice.yml/dispatches -f ref=main -f 'inputs[episode]=story/episodes/<post-id>'`
   Wait for the run to finish (about 1–2 min), then `git pull`.
5. Build: `python3 story/engine.py tighten <ep>`, then `stills <ep>` and look at `check/sheet.jpg`; fix layout in
   script.json and re-check; then `render <ep>`, `cover <ep>`, `check <ep>` (must print "ok": true).
6. Copy `reel.mp4`, `cover.jpg`, `reel_caption.txt` and `script.json` (renamed `story.json`) into the queue folder,
   commit, push, and publish that one folder (count=1). The job posts the carousel, then the story reel with its cover.
7. Report both Instagram links. If the run fails after the carousel went live (check mode now lists the latest
   posts), post only the reel: `-f 'inputs[mode]=reel' -f 'inputs[folder]=<queue folder>' -f 'inputs[carousel_link]=<link>'`.
   Never re-run batch for a folder whose carousel is already live. If the reel could not be made after two tries (e.g. the ElevenLabs secret is
   missing or out of credits), post the carousel alone and say why.

**For Claude (when the owner asks to post):**
1. Attach the repo `kartikeyakotnala/Adalatiq-insta` if needed (add_repo).
2. Start the job ("today's posts" = the next 2 in `queue/` by folder name; posts are English only).
   ```
   gh api -X POST repos/kartikeyakotnala/Adalatiq-insta/actions/workflows/publish.yml/dispatches \
     -f ref=main -f 'inputs[mode]=batch' -f 'inputs[count]=2'
   ```
3. Wait ~1–2 minutes per post, then read the run log
   (`gh api repos/kartikeyakotnala/Adalatiq-insta/actions/runs?per_page=1`, then its job logs).
   Lines starting `Published` hold the Instagram links. Report them, and how many remain in the queue.

**For the owner (without Claude):** GitHub → Adalatiq-insta → Actions → Publish to Instagram →
Run workflow → mode `batch`, count `2` → Run. Links appear in the run log and in `published/*/result.json`.

**Test the token without posting:** same, with mode `check`.

### Series title card (from EP 1, 2026-12-25 onward)
Every MPU reel is an episode of the **AdalatIQ Awareness Series**.
- Line `l01` is the hook: one punchy line of 2–4 seconds that grabs attention (story, not the law).
- Add to script.json: `"series": {"name": "AdalatIQ Awareness Series", "ep": <story/series.json next_ep>, "after": "l01"}`.
  `tighten` leaves a ~1 s silent gap after the hook; the renderer plays the series card there (wipe in, "EPISODE N" badge, wipe out) with its own whoosh + chime. The cover badge shows "EP N" automatically (leave `cover.ep` out).
- The card is on screen only: the narrator does not say the episode number.
- In the publish commit, bump `next_ep` in story/series.json by 1. Never reuse a number.

## Mass-appeal rule (from 2026-12-27, owner feedback)
Reels must feel like the coin episode: an everyday situation most people face, one simple answer.

**Picking the topic.** MPU does NOT take the next queue folder in date order. It takes the first topic in
`story/reel_priority.txt` that is still in queue/ and posts that topic's carousel + reel together (publish with mode=reel-folder
with `-f inputs[mode]=batch -f inputs[folder]=<queue folder name>`: batch mode with FOLDER posts just that topic). Technical topics (PIL, power of attorney, caveat, HUF, plea bargaining, certified copy,
summons, etc.) are not made into reels; they stay as carousel-only posts for later.

**Writing the script.**
- One relatable situation, told through Rahul (or Priya/Sharma ji) with a funny or emotional moment. Hook = the situation, not the law.
- At most 3 takeaways, in plain bol-chaal Hindi. No section numbers, case names or legal terms in the voice. If a term is unavoidable, say it once in simple words.
- End with one clear "ab kya karein" action (helpline number, app, portal, or who to complain to).
- Target 40–50 seconds. Sources go in the reel caption (and small on-screen refs at most), never in the voice.
- Accuracy rules don't change: everything still comes from post.json and passes the independent fact-check.

## Reels only (from 2026-12-30, owner instruction)
MPU now makes and posts **only the story reel**. No carousel is posted.
- Still pick the topic from story/reel_priority.txt and still base the script only on that topic's verified post.json (it stays the fact source and goes through the same independent fact-check).
- Publish with `-f inputs[mode]=reel -f inputs[folder]=<queue folder name>` (leave carousel_link empty). This posts the reel with reel_caption.txt + cover.jpg and moves the folder to published/.
- Never dispatch mode=batch for MPU any more.

## Hook rule (from 2026-12-31, owner feedback)
Line l01 must create urgency AND relatability in under 3 seconds (≈12 words max). It is not scene-setting narration.
- Speak to the viewer ("aap/tum"), or drop them into the painful moment as it happens. Use present tense.
- Put the stake or loss in the line: money gone, job at risk, exam tomorrow, police at the door, a family member hurt.
- One sharp question or a shocking statement. No "ek din…", no character introduction, no law in the hook.
- Pattern examples:
  - "Aapki salary se paise kat gaye, aur aapse poocha tak nahi?"
  - "Boss roz 12 ghante kaam karwata hai, overtime zero?"
  - "Kal exam hai, aur raat ke 1 baje padosi ka DJ?"
  - "Bike bechi thi… aur challan aapke ghar aa gaya?"
- The on-screen caption of beat 1 repeats the hook's punch in 2–4 words (big, red).
- The story then continues with Rahul/Priya/Sharma ji from line l02.
