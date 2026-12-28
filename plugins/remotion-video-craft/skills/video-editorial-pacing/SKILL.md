---
name: video-editorial-pacing
description: Design 16:9 Remotion editorial pacing with information-driven cuts, independent BridgeCard interludes, Vietnamese-safe typography, and strict artifact-bound visual QA.
---

# Video Editorial Pacing (`video-editorial-pacing`)

## 1. Information-Driven Cuts
- Avoid dead static holds longer than `4s` and never end an opening hook on pitch-black silence or idle hover.
- Trim opening hooks cleanly (`~10–13s`) while motion and energy are still high.
- Every cut must reveal new information (new angle, moving joint, interior detail, or next build stage).

## 2. Independent Bridge Cards (`<Sequence>`)
- Place chapter-transition questions in **dedicated `<Sequence>` interludes** between 3D chapters—never dump heavy text walls over active 3D footage.
- Match the show's technical palette (dark slate `#0b0f14`, subtle blueprint grid, restrained accent bar, bottom progress bar).
- Use a Vietnamese-safe sans-serif font stack (`"Segoe UI", "Inter", system-ui, sans-serif`) so all diacritics (`ă, â, đ, ê, ô, ơ, ư`, tone marks) render cleanly with zero missing glyphs.
- Keep motion restrained: `~12f` fade-in, subtle settle, `~12f` fade-out. No bouncy gimmicks.

## 3. Artifact-Bound Visual QA
- Never trust code intent or cached frames after an edit.
- Run `python scripts/qa_stills.py <CompId> <boundary+midpoint frames> --fresh` in one batch.
- Inspect both the contact sheet and zoomed full-resolution frames for:
  1. Cut boundaries (last frame of outgoing shot, midpoint of Bridge, first frame of incoming shot).
  2. Typography readability and diacritics (zero clipping or overlap).
  3. Downstream chapter integrity and total `durationInFrames`.
- Report a crisp `PASS / FAIL` table based on rendered pixels only.
