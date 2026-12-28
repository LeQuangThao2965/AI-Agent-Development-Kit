---
name: video-audio-sfx-mix
description: Plan 3-tier Remotion audio mixing, contact-synced reusable SFX pools, and safe ElevenLabs (eleven_v4 for Vietnamese) or free edge_tts generation with --dry-run and --only cost gates.
---

# Video Audio & SFX Mix (`video-audio-sfx-mix`)

## 1. 3-Tier Mixing Ladder
- **Voiceover (Primary):** `1.00` (normalized around `-14 LUFS`).
- **Climax Impact SFX (e.g., Sonic Boom):** `0.80–0.85` — always leave a `0.8–1.2s` narration silence window around peak impact so the boom lands cleanly.
- **Bridge Transitions (`whoosh`, `click`):** `0.40–0.45`.
- **Mechanical / Ambient Beds (`engine`, `reactor`, `servo`, `clank`, `thruster`):** `0.22–0.42` so SFX supports motion without masking speech.

## 2. Reusable SFX Pool
- Design **8–12 distinct reusable SFX files** under `public/<project>/sfx/` and place cues by exact mechanical contact frame or transition frame derived from `chapters`.
- Only mount `<Audio>` tags for files verified present in the manifest so missing audio never causes 404 crashes in Studio or `qa_stills.py`.

## 3. Safe Generation Protocol (ElevenLabs / Free Stack)
- Read `ELEVENLABS_API_KEY` from `.env` only—never print, hardcode, or commit keys.
- **Vietnamese model rule:** Use `eleven_v4`, `eleven_v3`, or `eleven_flash_v2_5` for `vi` — **never** `eleven_multilingual_v2` (it lacks Vietnamese support). One voice ID (e.g., George `JBFqnCBsd6RMkjVDRZzb`) on `eleven_v4` can generate matching `vi` and `en` dubs.
- Always run `--dry-run` first to count characters and unique SFX files (0 credits).
- Skip existing MP3s by default; use `--force --only <id1,id2>` when regenerating specific edited cues so valid files are never wasted.
- Validate every MP3 with `ffprobe` (`codec_name == mp3`, positive finite duration) and report `FIT / OVERFLOW`.
