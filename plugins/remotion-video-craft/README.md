# Remotion Video Craft & Post-Production (`remotion-video-craft`)

Shared post-production plugin for **16:9 Remotion + Three.js** code-driven videos (editing, framing, color/VFX look, narration, and SFX mixing). Does **not** duplicate 3D modeling skills or `rea-video` reverse-engineering.

## Included Skills

| Skill | Focus |
| --- | --- |
| `video-story-narration` | High-retention Q&A storytelling (`vi`/`en`), natural viewer tone, clock-driven pacing, `ffprobe` FIT/OVERFLOW checks |
| `video-editorial-pacing` | 16:9 cut pacing, independent `BridgeCard` interludes, artifact-bound `qa_stills.py --fresh` visual QA |
| `video-framing-color` | 3/4 off-axis camera framing, FOV modes, 60-30-10 color lock, soft volumetric VFX, glass/interior fill lighting |
| `video-audio-sfx-mix` | 3-tier mixing ladder, reusable SFX contact mapping, safe ElevenLabs (`eleven_v4` for `vi`) & free `edge_tts` workflow |

## 3-Repo Ecosystem Map

1. **`D:\Notebook\ProjectYoutube\monatize-youtube-channel`** — Primary YouTube production studio (Remotion Studio, Three.js episodes, audio, cloud rendering).
2. **`D:\AI-Tools\plugins\remotion-video-craft`** — Shared video post-production plugin & skills (reusable across Antigravity, Codex/Astra, and Hermes).
3. **`D:\AI-Tools\3D-Assets-Generator`** — Post-video commercial asset lab (extract finished models as `.glb`/`.fbx`, run `qa.py`, `make_listing.py`, and `package_release.py` for Gumroad / itch.io).

## Install & Verify

- **Antigravity:**
  ```powershell
  powershell -ExecutionPolicy Bypass -File D:\AI-Tools\scripts\install_plugins.ps1 -Plugin remotion-video-craft
  ```
- **Validate plugin manifest & skills:**
  ```powershell
  python D:\AI-Tools\RADK\core\validate_plugin.py D:\AI-Tools\plugins\remotion-video-craft
  ```
- **Codex / GPT-6.3-Astra:** Copy the 4 skill folders from `D:\AI-Tools\plugins\remotion-video-craft\skills\*` into `%USERPROFILE%\.codex\skills\` (do **not** overwrite `rea-video` or `shorts-forge`).
