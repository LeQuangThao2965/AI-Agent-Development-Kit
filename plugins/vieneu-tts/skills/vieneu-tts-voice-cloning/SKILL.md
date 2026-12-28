---
name: vieneu-tts-voice-cloning
description: "Free local Vietnamese & bilingual (vi/en) TTS and instant 3-8s voice cloning using VieNeu-TTS v3 Turbo (48kHz ONNX CPU, torch-free) with emotion cues and -14 LUFS mastering."
---

# VieNeu-TTS Voice Cloning & Free VO

Use this plugin to generate natural **Vietnamese & English bilingual** narration and instant cloned voices locally with **zero API credits** (drop-in alternative to ElevenLabs).

## Available MCP Tools (`vieneu_tts`)
- `vieneu_status()` — Check repo path, `.venv`, `vieneu` import health, and FFmpeg availability.
- `vieneu_list_voices(mode="turbo")` — List built-in preset voices and saved cloned voices (`turbo` = 48 kHz, `v3nano` = 24 kHz fast CPU fallback).
- `vieneu_speak(text, out_path, voice="", ref_audio="", denoise=True, speed=1.0, math_mode=False, mode="turbo", normalize_lufs=True)` — Synthesize WAV/MP3 (auto two-pass `-14 LUFS` / `-1.5 dBTP` normalization via FFmpeg).
- `vieneu_clone_voice(voice_name, ref_audio, denoise=True)` — Enroll and save a reusable cloned voice from a **3–8 second** clip.
- `vieneu_remove_voice(voice_name)` — Delete a saved cloned voice.
- `vieneu_denoise(in_path, out_path)` — Clean noisy reference audio before cloning.

## Expressive Tips
- Inline emotion cues supported natively: `[cười]`, `[thở dài]`, `[hắng giọng]`.
- Set `math_mode=True` to read LaTeX math spans (`$x = \frac{-b}{2a}$`) naturally in Vietnamese.
- Toggle this plugin on/off anytime in Hermes **Plugins / Connections** or via `hermes plugins disable vieneu-tts`.
