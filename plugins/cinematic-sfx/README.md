# Cinematic SFX Plugin (`cinematic-sfx`)

Toggleable Hermes / Antigravity plugin for **100% commercial-safe YouTube cinematic SFX**:
- **Local packs (`D:\AI-Tools\vendors\cinematic-sfx-packs\`):** Kenney.nl CC0 packs (`sci-fi-sounds`, `impact-sounds`, `interface-sounds`, `digital-audio`) — plus drop any Sonniss GDC packs into `sonniss/`.
- **NASA Public Domain Audio API:** Works out of the box with **zero API key** (`images-api.nasa.gov`).
- **Freesound API v2 (optional):** Set `FREESOUND_API_KEY` in `D:\AI-Tools\.env` to unlock Freesound strictly filtered to `CC0`.
- **Auto DSP sanitization:** Exports 48 kHz WAV/MP3 at `-17.5 LUFS` (one-shot SFX) or `-21 LUFS` (beds), `-1.5 dBTP` ceiling (`alimiter` `level=false`), with `qsin` micro-fades.

**Toggle on/off:** Toggle `cinematic-sfx` in Hermes **Plugins / Connections** or run `hermes plugins disable cinematic-sfx` / `hermes plugins enable cinematic-sfx`.
