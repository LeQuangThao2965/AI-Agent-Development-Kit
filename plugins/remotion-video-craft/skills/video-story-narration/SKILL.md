---
name: video-story-narration
description: Write natural, high-retention 16:9 YouTube narration scripts (vi/en) with Q&A bridge beats, clock-driven pacing, ffprobe FIT/OVERFLOW validation, and YouTube multi-language audio readiness.
---

# Video Story & Narration (`video-story-narration`)

## 1. Narrative Structure
Use a tight **Hook -> Bridge Question -> Visual Answer -> Seamless Loop** spine:
- **Opening Hook (10–13s):** Frame the real experiment/challenge immediately. Leave a clean silence window (`0.8–1.2s`) around the primary visual/audio impact (e.g., sonic boom).
- **Bridge Questions:** Anticipate what a curious viewer would ask right after seeing a beat, then answer it directly with the next visual step.
- **No Silent Gaps:** Every build/story chapter must carry purposeful narration—never leave entire chapters mute.
- **Seamless Ending Loop:** Point the final line naturally back into the opening hook instead of generic channel-outro filler.

## 2. Natural Voice & Pronoun Rules
- Address YouTube viewers as **`bạn` / `chúng ta`** (never personal chat pronouns like `"anh"`).
- Write clear, step-by-step storytelling describing **what happens on screen and why**—avoid dry textbook geometry lectures.
- Keep sentences short and speakable at natural YouTube pace.

## 3. Clock-Driven Pacing & Multi-Language Schema
- Budget duration from **real spoken speed**, not guesses:
  - Vietnamese (`vi`): `~3.5–4.0` syllables/second.
  - English (`en`): `~2.5–2.8` words/second.
- Store every cue with a stable `id`, computed `globalFrame` (derived from `chapters`), `durationInFrames`, and `text: { vi, en }` so British/American English or other dubs reuse exact timestamps without editing the timeline.
- After generating audio, measure actual MP3 length with `ffprobe` (`FIT / OVERFLOW`). If a cue overflows slightly into trailing silence, widen `durationInFrames` first (**0 extra credits**). Only rewrite/regenerate cues that would overlap the next cue or an impact window.
