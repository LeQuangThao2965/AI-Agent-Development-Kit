# Remotion Video Craft Rules (`remotion-video-craft`)

Consolidated post-production and director guardrails for **16:9 Remotion + Three.js** videos.

## 1. Ecosystem Boundaries
- **Video production:** `D:\Notebook\ProjectYoutube\monatize-youtube-channel` (Remotion Studio, episodes, audio, cloud render).
- **Shared post-production skills:** `D:\AI-Tools\plugins\remotion-video-craft` (this plugin).
- **Commercial 3D export & QA:** `D:\AI-Tools\3D-Assets-Generator` (extract finished models as `.glb`/`.fbx` after the video is done).
- **Do NOT shadow `rea-video`:** Keep video reverse-engineering in `rea-video`. Do not install duplicate video-probe skills into `.agents/skills/`.

## 2. Effort Tier Guidance (GPT-6.3-Astra)
- **`Medium` (default):** Editorial cuts, `BridgeCard` interludes, camera angles, narration scripts, and audio/SFX wiring.
- **`High`:** Complex volumetric VFX shaders, multi-layer lighting/glass readability, or any visual defect that fails twice under `Medium`.
- **Avoid `Low` for visual QA / 3D editing:** `Low` skips pixel-level defect checks and silently passes visible flaws.

## 3. Anti-Silent-Pass Visual QA Contract
- Technical pass (`tsc --noEmit`, bundler exit `0`) **never** equals visual pass.
- After any visual/camera/VFX/Bridge edit, render fresh stills (`python scripts/qa_stills.py <CompId> <frames> --fresh`).
- Inspect the contact sheet AND zoom critical frames at full resolution.
- Return a concise `PASS / FAIL` pixel-observation table describing what is **actually visible** (not what the code intended).
- Forbidden to claim completion while any row is `FAIL`.

## 4. Potato-Laptop Protection
- **NEVER** run full local MP4 renders (`npx remotion render` / `npm run render:local`).
- Allowed locally: `remotion studio`, `remotion still` / `qa_stills.py`, `remotion compositions`, and `npm run typecheck`.
- Offload full MP4 rendering to GitHub Actions SSR or cloud render workflows.

## 5. Audio & API Safety
- Never hardcode, print, or commit API keys (load from `.env` only).
- Always run `--dry-run` before any paid/quota TTS or SFX generation; never overwrite valid MP3s without `--force`; use `--only <ids>` for targeted cue fixes.
