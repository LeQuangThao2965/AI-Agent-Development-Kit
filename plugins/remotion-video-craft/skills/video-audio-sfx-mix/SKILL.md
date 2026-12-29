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

## 3. Safe Generation Protocol (Free-First: VieNeu-TTS / ElevenLabs / edge_tts)
- **Recommended free local TTS & voice cloning:** Prefer `vieneu-tts` (`vieneu_speak` / `generate_manta_audio.py --engine vieneu` — free local 48 kHz Vietnamese/bilingual ONNX CPU, 3–8s cloning) or `edge_tts` so paid credits are preserved.
- **Commercial-safe SFX:** Prefer `cinematic-sfx` (Kenney CC0, NASA Public Domain Audio, Sonniss GDC, Freesound CC0 — **hard-block BBC RemArc**). Use `meme-sounds` only for brief (`0.5–1.5s`) comedic stingers.
- **Mandatory Audio QA Gate:** Run `audio_qa_sanitizer.py --audit` before mixing (`VO -14 LUFS`, one-shot `SFX -17.5 LUFS` [2–4 dB below VO], `beds -21 LUFS` ducked, `-1.5 dBTP` ceiling).
- **ElevenLabs fallback:** Read `ELEVENLABS_API_KEY` from `.env` only—never print, hardcode, or commit keys. Use `eleven_v4`, `eleven_v3`, or `eleven_flash_v2_5` for `vi` — **never** `eleven_multilingual_v2`. Always run `--dry-run` first and use `--force --only <id1,id2>` for targeted fixes.
- Validate every MP3 with `ffprobe` (`codec_name == mp3`, positive finite duration) and report `FIT / OVERFLOW`.
