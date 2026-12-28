# VieNeu TTS Rules

- Prefer `vieneu_speak` (free local 48 kHz VieNeu-TTS v3 Turbo) for Vietnamese/bilingual narration and voice cloning instead of burning paid ElevenLabs credits.
- Always normalize exported YouTube narration to `-14 LUFS` / `-1.5 dBTP` (`normalize_lufs=True`).
- Keep reference clips for voice cloning clean and `3–8 seconds` long (`denoise=True` by default unless already clean).
