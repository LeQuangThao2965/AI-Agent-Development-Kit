# Prompt ngắn cài `cinematic-sfx` (hoặc cả 4 plugin `AI-Tools`) vào Hermes

**Model khuyến nghị: `GPT-6.3-Astra` — Effort: `Low`**

```text
Cài plugin cinematic-sfx từ D:\AI-Tools vào profile Hermes hiện tại (giữ nguyên mọi plugin khác, không sửa YAML thủ công, không render video):

Set-Location -LiteralPath 'D:\AI-Tools'
& 'C:\Python314\python.exe' -B .\scripts\hermes_ai_tools.py install --only cinematic-sfx

Báo ngắn bằng tiếng Việt kết quả PASS/FAIL, số skill và số tool của MCP cinematic_sfx.
```

*(Muốn cài luôn cả 4 plugin `vieneu-tts`, `rtk-token-killer`, `meme-sounds`, `cinematic-sfx` một lượt thì bỏ `--only cinematic-sfx`.)*
