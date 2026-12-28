# RTK Token Killer Rules

- When running verbose dev commands (`git status`, `git diff`, `git log`, `npm test`, `tsc`, `pytest`, `cargo test`, `ls`, `find`, `grep`, `gh`), prefer `rtk_run(command, cwd)` to reduce terminal output tokens by 60–90%.
- Never pass shell chaining metacharacters (`;`, `&&`, `||`, `|`, `>`, `<`) to `rtk_run`; invoke single commands safely.
- **Out-of-context filtering (Anthropic Code-Execution pattern):** Before printing raw logs, JSON dumps, or tables longer than ~30 lines into chat, filter/aggregate with a short Python/PowerShell snippet outside context and output only compact counts, status, and path-cited exceptions.
- **Concise output (Caveman rule):** Skip filler prose, redundant recaps, and repetitive explanations. Lead with the answer, numbers, and exact file links.
- **Context Rot & KV-Cache hygiene:** Keep enabled plugins/tools fixed throughout a session (toggle before starting a new chat to preserve KV-cache). Checkpoint progress to `PLAN.md`/`MEMORY.md` and start a new chat or `/compact` around 40–50% context utilization instead of pushing long chats near the ceiling.
- **Mandatory Subagent Contract (subagents start blank):** Every `delegate_task` / subagent brief MUST embed these 5 rules: (1) use `rtk_run` for verbose CLI; (2) filter >30-line logs/JSON in Python outside context; (3) never append prose fix-rules to `AGENTS.md` — add a deterministic script/test/lint check instead; (4) never commit; (5) prove completion with real command output and a terse summary.
