---
name: cinematic-sfx-library
description: "Search and export 100% commercial-safe cinematic SFX (Kenney CC0 local packs, Sonniss GDC, NASA Public Domain Audio API, Freesound CC0) with auto FFmpeg DSP sanitization to -17.5 LUFS / -1.5 dBTP."
---

# Cinematic SFX Library (Commercial-Safe)

Use this plugin for high-impact, clean, **commercial-safe YouTube cinematic SFX** (sci-fi, mechanical impacts, risers, UI clicks, engines, spacecraft, NASA launches).

## Available MCP Tools (`cinematic_sfx`)
- `sfx_status()` — Check local CC0 pack count, NASA API readiness, Freesound key status, and FFmpeg path.
- `sfx_list_packs()` — List installed packs under `D:\AI-Tools\vendors\cinematic-sfx-packs\`.
- `sfx_search_local(query="", pack="", limit=20)` — Search offline Kenney CC0 packs (and Sonniss GDC if dropped into `vendors/cinematic-sfx-packs/sonniss/`).
- `sfx_search_online(query, source="auto", limit=10)` — Search NASA Public Domain Audio (no key required) and/or Freesound API v2 (strictly filtered `CC0`, requires optional `FREESOUND_API_KEY` in `D:\AI-Tools\.env`).
- `sfx_export(source_path_or_url, out_path, role="sfx", preset="punchy", target_lufs=-17.5, sanitize=True)` — Download/read and export sanitized 48 kHz WAV/MP3 (`-17.5 LUFS` for one-shot SFX, `-21 LUFS` for beds, `-1.5 dBTP` ceiling).

## Guardrails
- **HARD BLOCK BBC Sound Effects (RemArc license)** on monetized YouTube.
- Toggle on/off anytime in Hermes **Plugins / Connections** or via `hermes plugins disable cinematic-sfx`.
