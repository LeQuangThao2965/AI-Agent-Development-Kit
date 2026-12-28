---
name: rtk-token-compression
description: "Compress verbose terminal outputs (git, npm, tsc, pytest, ls, grep, gh) by 60-90% using the RTK Rust Token Killer binary and enforce concise out-of-context filtering to protect context budget."
---

# RTK Token Compression

Use `rtk_token_killer` whenever a dev command would otherwise dump hundreds of lines into the LLM context window.

## MCP Tools (`rtk_token_killer`)
- `rtk_status()` — Verify `rtk.exe` path and version.
- `rtk_run(command, cwd="", timeout_sec=60)` — Execute a single command via RTK (e.g., `git status`, `git diff`, `git log -n 10`, `tsc --noEmit`). Shell chaining (`&&`, `|`, `;`, `>`) is intentionally blocked.
- `rtk_gain()` — Display cumulative token savings stats.
- `rtk_discover(cwd="")` — Find commands where RTK can save more tokens.

## High-Impact Context Habits
1. **RTK for CLI logs:** Route `git`, `npm`, `tsc`, `pytest`, `cargo`, and `gh` through `rtk_run` (60–90% fewer tokens).
2. **Filter >30-line outputs in code:** Aggregate large JSON/logs/CSV in Python outside context and print only concise summaries.
3. **Terse replies & cache hygiene:** Cut filler prose, keep plugin toggles fixed inside a session (preserves KV-cache), and start a fresh chat or `/compact` around 40–50% context usage.
4. **Propagate Subagent Contract:** Because subagents start blank, paste this 5-rule block into every `delegate_task` brief: `use rtk_run; filter >30-line logs in Python; never add prose fix-rules to AGENTS.md — write a script/test instead; do not commit; prove completion with real command output & terse summary.`

## Toggle On/Off
Manage as a single unit in Hermes **Plugins / Connections** or Antigravity **Customizations**, or via `hermes plugins disable rtk-token-killer` / `hermes plugins enable rtk-token-killer`.
