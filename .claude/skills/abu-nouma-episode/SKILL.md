---
name: abu-nouma-episode
description: |
  Produce, publish and schedule an episode of the Arabic comedic western series «صالون أبو نومة» (Abu Nouma's Saloon),
  or upgrade an existing episode's audio to the series' hype style. Use when the user mentions صالون أبو نومة, أبو نومة,
  the next episode (الحلقة 11 / 12 …), the series kit in series/abu-nouma/, or asks to continue/schedule the series on Metricool.
---

# صالون أبو نومة — إنتاج حلقة

This series already has an established, user-approved pipeline. It is documented in `series/abu-nouma/HANDOFF.md`, which serves as the pipeline manifest and stage guide for this series. Do not restart discovery or pick a different pipeline.

## Before anything

1. Read `series/abu-nouma/HANDOFF.md` in full. It holds the state, the standing rules, the IDs and the step-by-step pipeline.
2. Read `series/abu-nouma/docs/PUBLISHING_LOG.md` to see what is already scheduled. Read `series/abu-nouma/docs/SERIES_PLAN.md` for the episode list.
3. Run `bash series/abu-nouma/setup.sh` once per machine. If something is missing, install it before producing.
4. Check that the Claude connectors work. **Do not report a capability missing without searching for it first.**
   - **ElevenLabs:** must be the full connector, the one with video and music. Speech, SFX, music and `kling-3-pro` video all go through it.
   - **Higgsfield:** only `media_upload` and `media_confirm` are used, to get public URLs. The account has no credits.
   - **Metricool:** for scheduling.

## Non-negotiable rules (from the user)

- **All Arabic text lives inside the scene:** chalk on boards, paint on signs, ink on paper. Never use captions or overlays.
- **Voiceover:** ElevenLabs `eleven_v4`, voice «جداوي» `yXEnnEln9armDCyhkXcA`, Saudi dialect, one take per line, generated one at a time.
- **Hype audio in the «مكتب ذيب» style:** 143 BPM western-trap bed ducked under the VO, whoosh on every cut, impact on reveals, scratch + riser before the freeze. Use `series/abu-nouma/tools/hype_mix.py`.
- **Final mix check:** transcribe it with faster-whisper and confirm every VO line is intelligible.
- **Video structure:** cover intro (0.6 s) + master + credits end card (`series/abu-nouma/assets/endcard.mp4`, 2.5 s). `loud.py` must PASS (−14 LUFS).
- **Metricool:** brand `7431750`, tz `Asia/Riyadh`.
  - Slots: LinkedIn 09:00, YouTube 17:00, TikTok 19:00, X 19:30, Facebook Reel 20:00. Cover in `videoThumbnailUrl`, except on X.
  - AI disclosure flags on, and a disclosure line in every caption. For X, the disclosure line goes in the first comment.
  - Check the day for conflicts before scheduling. Create posts one at a time, then re-check for duplicates.
- **Privacy:** never send the user's email or personal data to external services.
- **When done:** update `series/abu-nouma/docs/PUBLISHING_LOG.md`. Commit the kit changes (not `projects/`) and push. Give the user the final MP4, cover and captions paths.

## Ask the user only when

- A spend is far above the per-episode norm. The norm is about 17,000 ElevenLabs credits: 3 × `kling-3-pro` clips at about 5,430 each, plus VO and SFX.
- A creative decision isn't covered by HANDOFF.md or SERIES_PLAN.md.
- The pending decision in HANDOFF.md §1 comes up: upgrading eps 8–9 audio.
