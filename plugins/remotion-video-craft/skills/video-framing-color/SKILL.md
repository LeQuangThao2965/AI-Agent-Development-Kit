---
name: video-framing-color
description: Direct 3D camera framing (3/4 silhouettes, FOV modes, unobstructed close-ups), 60-30-10 color contrast, soft volumetric VFX shaders, and glass/interior fill lighting for Remotion + Three.js.
---

# Video Framing, Color & VFX Look (`video-framing-color`)

## 1. Camera Framing Rules
- **3/4 Silhouette Rule:** Offset rear/front cameras by `20°–35°` off-axis so engine plumes, wings, and silhouettes separate cleanly. Never park dead-center behind twin exhausts where plumes foreshorten into flat dots.
- **3 Clear Camera Modes:**
  - **Inspection:** `FOV 35–38°`, locked or slow constant arc (`<= 3°/s`).
  - **Character / Detail Close-Up:** `FOV 38–42°`, `~2.0–2.8m` from subject with an unobstructed line of sight (verify no windshield strut or beam blocks faces/details).
  - **Action / Supersonic Chase:** `FOV 48° -> 72°` punch at peak acceleration, bounded `~12f` lag-behind, subtle high-frequency micro-buffet, monotonic distance-driven terrain/streaks (no wrapping rain or looping star tunnels).

## 2. Color Palette & Contrast (60-30-10)
- Lock one cohesive **60-30-10 palette** across both 3D scenes and 2D Bridge Cards:
  - `60%` dark neutral foundation (slate, hull carbon, space backdrop).
  - `30%` primary readable structure (bone white, brushed steel, warm lit terrain).
  - `10%` high-contrast focal accents (hazard orange, cyan telemetry/visored glass).

## 3. Soft Volumetric VFX & Behind-Glass Lighting
- Avoid razor-thin 2D neon outlines (`exp(-abs * 85)`) or hard hoop rings that clip terrain. Favor soft feathered gradients (`alpha <= 0.45`) and fade lower shockwaves cleanly above ground geometry.
- Keep outer exhaust sheaths readable (`>= 0.5` minimum multiplier) so internal shock diamonds never clip to pure white blobs.
- When showcasing a pilot/character inside a cockpit or behind glass: keep glass opacity balanced (`~0.38–0.44`) and add a soft interior fill light so the subject pops clearly instead of disappearing into dark reflections.
