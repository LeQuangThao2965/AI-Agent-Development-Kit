# VieNeu TTS Plugin (`vieneu-tts`)

Free, local, zero-credit **Vietnamese & bilingual (vi/en) TTS + instant voice cloning** powered by [`pnnbao97/VieNeu-TTS`](https://github.com/pnnbao97/VieNeu-TTS) (`D:\AI-Tools\vendors\VieNeu-TTS`).

- **Default engine:** VieNeu-TTS **v3 Turbo (48 kHz, ONNX Runtime CPU — torch-free)**.
- **Optional fallback:** `mode="v3nano"` (24 kHz, faster on weak CPUs).
- **MCP tools (`vieneu_tts`):** `vieneu_status`, `vieneu_list_voices`, `vieneu_speak`, `vieneu_clone_voice`, `vieneu_remove_voice`, `vieneu_denoise`.
- **Toggle on/off:** Toggle `vieneu-tts` in Hermes **Plugins / Connections** or run `hermes plugins disable vieneu-tts` / `hermes plugins enable vieneu-tts`.
