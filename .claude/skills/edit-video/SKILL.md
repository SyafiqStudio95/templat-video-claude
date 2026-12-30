---
name: edit-video
description: Edit raw phone footage from a Google Drive folder into a vertical 9:16 product promo for TikTok - transcribe, cut pauses and repeats, add a voice-led hook, captions, cards and sound effects, colour grade, show a preview, then render. Also sets up the environment for it. Use when the user shares a Drive folder of clips or asks to edit, cut, caption, grade or promo a video, or to set up this repo (e.g. "edit video ni", "buang jeda", "letak hook", "cerahkan video", "sediakan environment").
---

# Edit a promo video

Reply in simple Bahasa Melayu. The user is usually on a phone and does not code: never ask them to run
commands or open files. Run every script from the repo root.

## The contract with the user

- **Preview before render.** Never run `toolkit/finish.sh` until the user has seen the preview and clearly says
  to render. "Ya" after a question with several options is ambiguous: ask which.
- **No invented claims.** Prices, specs and promises on cards and captions must come from the footage or the user.
- **Images:** use only what the user gives or shot. Never use a picture with another store's watermark.
- **No baked-in songs.** Affiliate videos are commercial: the user adds a track from TikTok's Commercial Music
  Library in the app (original sound ~100%, added sound ~15-20%), and turns on the content disclosure setting.
- If a child's face or a bystander is prominent, mention it once and offer another shot.

## Persediaan (once per repo)

1. Run `toolkit/semak.sh`. If everything is SEDIA, stop: nothing to set up.
2. Otherwise propose a **personal** environment for this repo with your environment tools (the user approves a card).
   Hosts: drive.google.com, drive.usercontent.google.com, docs.google.com, huggingface.co,
   cdn-lfs.huggingface.co, cdn-lfs.hf.co, us.aws.cdn.hf.co, eu.aws.cdn.hf.co, us.gcp.cdn.hf.co,
   transfer.xethub.hf.co, cas-server.xethub.hf.co, cas-bridge.xethub.hf.co, fonts.googleapis.com, fonts.gstatic.com.
   Keep package registries allowed. Setup script (try the commands first):
   ```
   npm install -g hyperframes@0.9.96
   pip install --quiet faster-whisper
   hyperframes telemetry disable || true
   ```
   Without environment tools, give the user the same values to enter in the environment's settings.
3. Tell the user to start a **new session** with that environment: tools are installed when a session starts.

## Pipeline

1. `toolkit/new_project.sh <nama>` (lowercase, digits, dashes), then
   `python3 -I toolkit/fetch_drive.py <folder url> <scratch dir>` (never into the repo), then
   `toolkit/prep.sh <scratch dir> <nama>` → `assets/video/c1.mp4…` and the average luma per clip.
   Read any Google Doc that came along: a script or product note is the best source for the hook and spelling.
2. `python3 -I toolkit/transcribe.py <nama> --lang ms --prompt "<product names, terms>"` in the background
   (about 15 min for 2.5 min of footage; the first run also downloads the ~3 GB model). Tell the user to expect a wait.
   Read `transcript/chunks.txt`. Cut on chunk times, never on Whisper word times.
3. Make a contact sheet of every clip (1 frame / 3 s) and look at it, so cards, b-roll and hook shots match the screen.
4. Write `<nama>/keep.txt` (format in `toolkit/make_edl.py`), dropping repeats, stumbles, "emm", handling noise
   and hallucinated lines. When a boundary is unclear, keep the words rather than cut mid-word. Fix spelling here.
   Clips with no speech are b-roll. Then `python3 toolkit/make_edl.py <nama>`.
5. Fill the rest of `<nama>/edit.json`; every field and card kind is shown in `toolkit/edit-contoh.json`:
   - `hook`: **the voice is heard from the first frame.** Start `keep.txt` with the strongest spoken question, problem
     or claim. 2-3 muted shots (about 0.7 s each, ~2-3 s total) play over it, and the hook lines echo that sentence
     (small `kicker`, `question`, then a big `slam`). End the hook where the second phrase starts.
   - `cards`: `title`, `feature` (product image + stat), `photo`, `chapter`, `trilogy`, `cta`. Always end with a `cta`.
   - `overlays`: b-roll over the voice: `pip`, `full` or `image`.
   - `tail`: required; a muted closing shot (~2.4 s) under the end of the `cta`.
   - `sfx`: whoosh on source changes, pop on cards, impact on the hook payoff and the button; keep hook sounds ≤ 0.3.
     `lead` puts the peak on the cue: whoosh 0.13, impact-bass-1 0.04, pop 0.1.
   - `grade.exposure` per clip from the luma readout (darker clip → +0.1…0.2). `theme.tokens` holds the colours.
6. In `<nama>/`: `python3 tools/make_lut.py && python3 tools/cut.py && python3 tools/build.py`, then
   `hyperframes check` until 0 errors, and `hyperframes snapshot --at <times>` at the hook and every card.
   Look at the images: no text over the product or outside the safe zone, spelling right.
   `make_lut.py` quiets a strong blue or teal backdrop. For other footage soften its numbers or set `bakedLut` to null.
7. `toolkit/preview.sh <nama>` builds a phone-friendly page in `<nama>/preview/`. Publish it as a **private** artifact with
   every file in `<nama>/preview-files.json` (paths relative to `preview/`; `film/index.html` must be there, or the
   player loads nothing). Check it plays in Playwright first. If you cannot publish, or it stutters on their
   phone, send a draft instead: `hyperframes render --quality draft`.
   Tell the user what was cut and ask for changes by time ("saat 0:12").
8. After changes repeat 6-7. When they say render: `toolkit/finish.sh <nama> <nama-fail>` (about 25 min for 105 s of film).
   Send `renders/<nama-fail>-social.mp4`. Offer a TikTok caption with 3-5 hashtags.
9. Offer to save the project to GitHub (footage is git-ignored). Remind the user to set the Drive folder back to Restricted.

## Gotchas

- HyperFrames secondaries and hue curves blotch dark and grey areas: use adjust, wheels and details only, and put
  hue work in the LUT, which `cut.py` bakes. A `.cube` through `lut` in the grade drops the whole grade: use `bakedLut`.
- Do not tween `letterSpacing`. Caption gaps are in px, not em.
- Safe zone 1080×1920: text between y 288-1248 and x 120-888 (780 below y 840).
- Whisper invents "Terima kasih kerana menonton" over silence, and news-like lines over mumbled repeats.
- Disk is limited: delete the downloaded originals after `prep.sh`.
