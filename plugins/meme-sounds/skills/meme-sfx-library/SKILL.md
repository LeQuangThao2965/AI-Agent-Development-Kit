---
name: meme-sfx-library
description: "Search, browse trending TikTok/viral meme sound effects from MyInstants and DankMachine (38,000+ sounds), cache locally, and sanitize to -17.5 LUFS / -1.5 dBTP."
---

# Meme Sounds & Trending SFX Library

Use this plugin to grab the latest viral / reaction / TikTok meme sound effects and drop them cleanly into Remotion or Blender timelines.

## Available MCP Tools (`meme_sounds`)
- `meme_list_categories()` — List all 14 MyInstants categories, vendored repo status, and cached MP3 count.
- `meme_search(query, source="auto", limit=10)` — Search MyInstants + DankMachine (`38,000+` sounds).
- `meme_browse_trending(category="tiktok trends", limit=12)` — Browse trending categories (`tiktok trends`, `viral`, `memes`, `reactions`, `games`, `anime & manga`, `best_of_all_time`).
- `meme_download(query_or_url, out_path, sanitize_sfx=True, target_lufs=-17.5)` — Download, cache locally, apply HPF 45Hz + `qsin` micro-fades + constant gain + `alimiter(-1.5 dBTP, level=false)`.
- `meme_list_cached()` — List previously cached MP3s.

## Copyright & Toggle
- Meme sounds are **not CC0** — keep comedic stingers brief (`0.5–1.5s`).
- Toggle this plugin on/off anytime in Hermes **Plugins / Connections** or via `hermes plugins disable meme-sounds`.
