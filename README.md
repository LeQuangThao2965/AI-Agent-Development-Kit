# AI Agent Development Kit (AADK) — Roblox, Video, Audio & Token Optimization Plugins

Portable 10-plugin toolkit (+ commercial 3D asset packager) for AI-assisted **Roblox development**, **YouTube/Remotion video & audio production**, **free local voice cloning**, and **token/context optimization** across **Antigravity**, **Hermes Agent**, **Codex**, **Claude Code**, and **OpenCode**.

Repository: [`https://github.com/LeQuangThao2965/AI-Agent-Development-Kit.git`](https://github.com/LeQuangThao2965/AI-Agent-Development-Kit.git) *(formerly `Roblox-Agent-Development-Kit`)*

### 1. Roblox Core & Game Plugins (5)
| Plugin | Purpose |
| :--- | :--- |
| **`radk-core`** | Isolated real-input Roblox Studio playtests, concurrency locks, bounded console logs, and evidence storage. |
| **`radk-blender`** | Headless Blender 5.x `bpy`/`bmesh` modeling, 4-angle QA, auto-fix, GLB/FBX export, and **Edit-Mode 2012 Blocky Avatar scale check**. |
| **`radk-viewer`** | Interactive Three.js GLB viewer, Reference vs 3D / Before vs After comparisons, and playtest reports (MCP App + Web fallback). |
| **`rbx-animation`** | General-purpose Roblox animation pipeline: mocap/sprite-sheet reference-first workflow, R6/R15 keyframe pacing (`CubicV2`), and `PreSimulation` procedural motion. |
| **`rbx-game-ui-ux`** | `1920x1080` + `UIScale` HUDs, `PreferredInput` prompts, child-`UIScale` tactile motion, ghost-damage bars, `CanvasGroup` modals, and **7-theme local `References/` library**. |

### 2. Video, Voice Cloning & SFX Plugins (4)
| Plugin | Purpose |
| :--- | :--- |
| **`remotion-video-craft`** | 16:9 Remotion video direction & post-production skills: bilingual Q&A narration, editorial pacing & `BridgeCard` interludes, 3D framing/color/VFX, and safe audio/SFX mixing. |
| **`vieneu-tts`** *(MCP: `vieneu_tts`)* | Free, local **48 kHz Vietnamese & English TTS + instant 3–8s voice cloning** powered by `VieNeu-TTS v3 Turbo` (ONNX CPU, torch-free) with emotion cues and auto `-14 LUFS` mastering. |
| **`cinematic-sfx`** *(MCP: `cinematic_sfx`)* | **100% commercial-safe YouTube cinematic SFX**: local Kenney CC0 / Sonniss GDC packs, NASA Public Domain Audio API (no key), Freesound CC0 API, with auto DSP sanitization (`-17.5 LUFS` / `-1.5 dBTP`). Hard-blocks non-commercial BBC RemArc audio. |
| **`meme-sounds`** *(MCP: `meme_sounds`)* | Search, browse trending TikTok/viral meme sound effects from **MyInstants & DankMachine (38,000+ sounds)**, cache locally, and auto-sanitize to `-17.5 LUFS` / `-1.5 dBTP`. |

### 3. Token & Context Optimization (1) + 3D Export Suite
| Component | Purpose |
| :--- | :--- |
| **`rtk-token-killer`** *(MCP: `rtk_token_killer`)* | Wraps **RTK v1.4.0** (Rust Token Killer) to compress verbose CLI outputs (`git`, `npm`, `tsc`, `pytest`, `ls`, `grep`, `gh`) by **60–90%**, plus out-of-context filtering, terse output, KV-cache hygiene, and the mandatory **Subagent Contract**. |
| **`3D-Assets-Generator/`** | Commercial `.glb`/`.fbx` QA, preview listing generator, and release packager for finished 3D assets. |

---

## Ask Your AI Agent to Install Automatically

After cloning this repo, open the folder in **Antigravity**, **Hermes Agent**, **Codex**, **Claude Code**, or **OpenCode** and paste:

> Check Python 3.11+ and Blender 5.x+, install `RADK\requirements.txt` (`mcp>=1.20.0,<2`), and populate the 35 UI reference images (`plugins\rbx-game-ui-ux\scripts\build_ui_references.py --skip-existing`). Then install the plugins as **native toggleable plugins/skills + live MCP servers for the exact AI app you are running in** (Antigravity: `.\scripts\install_all.ps1` and `.\scripts\install_plugins.ps1 -Plugin all`; Hermes Agent: `python -B .\scripts\hermes_ai_tools.py install`; Codex: `package_plugin.py` + `codex plugin marketplace add`; Claude Code: `package_claude_marketplace.py`; OpenCode: `install_opencode.py --scope global`), avoid duplicate installs, and verify that skills and MCP servers are active.

---

## App-Specific Native Setup

### 1. Antigravity (Toggleable Native Plugins + MCP)
**Double-click** `setup.bat` in the repo root, **or** run in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\install_all.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\install_plugins.ps1 -Plugin all
```

Installs native Antigravity plugins into `%USERPROFILE%\.gemini\config\plugins\`, populates the 35 UI reference PNGs, verifies `mcp>=1.20.0,<2`, and runs `doctor`.

### 2. Hermes Agent Desktop (4 Toggleable AI-Tools Plugins + MCP)
```powershell
Set-Location -LiteralPath 'D:\AI-Tools'
& 'C:\Python314\python.exe' -B .\scripts\hermes_ai_tools.py plan
& 'C:\Python314\python.exe' -B .\scripts\hermes_ai_tools.py install
```
Toggle any plugin On/Off in **Hermes → Plugins / Connections** or via:
```powershell
hermes plugins disable meme-sounds
hermes plugins enable meme-sounds
```
See [docs/HERMES_AI_TOOLS_PROMPT.md](docs/HERMES_AI_TOOLS_PROMPT.md) for ready-to-paste Hermes prompts.

### 3. OpenAI Codex (3 Native Plugins + 14 Skills + 2 MCPs)
```powershell
python .\RADK\integrations\codex\package_plugin.py
codex plugin marketplace add .\RADK\integrations\codex\.local-marketplace
codex plugin add radk@radk-local
codex plugin add rbx-animation@radk-local
codex plugin add rbx-game-ui-ux@radk-local
```

### 4. Claude Code (3 Native Plugins + 14 Skills + 6 Agents + 2 MCPs)
```powershell
python .\scripts\package_claude_marketplace.py
claude plugin marketplace add ./integrations/claude/.local-marketplace
claude plugin install radk@radk-local
claude plugin install rbx-animation@radk-local
claude plugin install rbx-game-ui-ux@radk-local
```

### 5. OpenCode (14 Native Skills + 2 Local MCPs)
```powershell
python .\scripts\install_opencode.py --scope global
opencode mcp list
```

---

## Requirements

- **OS**: Windows (PowerShell 5.1+)
- **Python**: `3.11+` and **Git** *(plus `uv` for `VieNeu-TTS` isolated Python 3.12 ONNX venv)*
- **Blender**: **5.x+ recommended (`5.1.x` / `5.2.x+`)**
- **FFmpeg**: Recommended on `PATH` for `-14 LUFS` / `-17.5 LUFS` audio normalization & SFX sanitization
- **Roblox Studio**: Required only for live Roblox playtests (`radk-core`)
- **Vendored local assets (`vendors/`, gitignored)**: `rtk.exe` (`rtk-ai/rtk` v1.4.0), `VieNeu-TTS`, `myinstants-mcp`, `dank-meme-sounds`, `cinematic-sfx-packs/`

## Python Dependencies

```powershell
pip install -r RADK\requirements.txt
```

- **`mcp>=1.20.0,<2`**, **`pillow>=10.0.0`**, **`pydantic>=2.0.0`**, **`numpy>=1.26.0`**

## Verify, Repair & Troubleshoot

- **RADK health check**: `powershell -ExecutionPolicy Bypass -File .\RADK\scripts\doctor.ps1 -Plugin all`
- **Hermes AI-Tools tests (incl. 4 live MCP probes)**: `python -B -m unittest discover -s .\scripts -p "test_hermes_ai_tools.py" -v`
- **Validate any single plugin**: `python -B .\RADK\core\validate_plugin.py .\plugins\<name>`
- **Moved folder or switched accounts?** `powershell -ExecutionPolicy Bypass -File .\RADK\scripts\repair.ps1`

## License

- RADK is licensed under the [MIT License](RADK/LICENSE).
- Bundled Viewer UI dependencies are listed in [THIRD_PARTY_NOTICES.txt](RADK/packages/radk_viewer/ui/THIRD_PARTY_NOTICES.txt).

---

# Tiếng Việt — Bộ Công Cụ Phát Triển AI Agent (AI Agent Development Kit)

Bộ công cụ di động gồm **10 plugin bật/tắt (toggle On/Off)** (+ bộ đóng gói mô hình 3D thương mại) phục vụ **làm game Roblox**, **sản xuất video YouTube/Remotion & âm thanh**, **clone giọng đọc miễn phí**, và **tối ưu token/context** cho **Antigravity**, **Hermes Agent**, **Codex**, **Claude Code**, và **OpenCode**.

Repo: [`https://github.com/LeQuangThao2965/AI-Agent-Development-Kit.git`](https://github.com/LeQuangThao2965/AI-Agent-Development-Kit.git) *(tên cũ: `Roblox-Agent-Development-Kit`)*

### 1. Nhóm Roblox Core & Làm Game (5 plugins)
| Plugin | Tác dụng |
| :--- | :--- |
| **`radk-core`** | Chạy playtest Roblox Studio bằng input thật, khóa phiên chống đụng độ, thu gọn log console và lưu bằng chứng. |
| **`radk-blender`** | Dựng mô hình bằng Blender 5.x headless (`bpy`/`bmesh`), kiểm tra QA 4 góc, tự sửa lỗi, xuất GLB/FBX và **so tỉ lệ chuẩn R6 2012**. |
| **`radk-viewer`** | Trình xem GLB tương tác Three.js, so sánh ảnh mẫu vs 3D / Trước vs Sau và xuất báo cáo playtest. |
| **`rbx-animation`** | Quy trình làm animation Roblox bám ảnh tham chiếu/mocap, chỉnh nhịp keyframe R6/R15 (`CubicV2`) và chuyển động phụ procedural. |
| **`rbx-game-ui-ux`** | HUD chuẩn `1920x1080` + `UIScale`, tự đổi nút theo thiết bị, chuyển động nảy nhẹ, thanh máu ảo, modal `CanvasGroup` và **thư viện 7 theme UI mẫu**. |

### 2. Nhóm Video, Clone Giọng & Hiệu Ứng Âm Thanh (4 plugins)
| Plugin | Tác dụng |
| :--- | :--- |
| **`remotion-video-craft`** | Skill hậu kỳ video 16:9 Remotion: kịch bản hỏi-đáp song ngữ Việt/Anh, nhịp cắt & `BridgeCard`, góc quay 3D/màu sắc/VFX và mix SFX an toàn. |
| **`vieneu-tts`** *(MCP: `vieneu_tts`)* | **TTS Việt/Anh miễn phí 48 kHz + clone giọng tức thì từ mẫu 3–8 giây** (`VieNeu-TTS v3 Turbo`, chạy ONNX trên CPU không cần PyTorch, hỗ trợ thẻ cảm xúc và tự chuẩn hóa `-14 LUFS`). Thay thế ElevenLabs khi hết credits. |
| **`cinematic-sfx`** *(MCP: `cinematic_sfx`)* | **Kho SFX cinematic sạch 100% bản quyền YouTube**: pack Kenney CC0 / Sonniss GDC local, API **NASA Public Domain Audio** (không cần key), API Freesound CC0, tự lọc chống xẹt (`-17.5 LUFS` / `-1.5 dBTP`). Chặn cứng BBC RemArc. |
| **`meme-sounds`** *(MCP: `meme_sounds`)* | Tìm & tải hiệu ứng meme/TikTok trend mới nhất từ **MyInstants & DankMachine (38,000+ âm thanh)**, cache local và tự lọc âm `-17.5 LUFS` / `-1.5 dBTP`. |

### 3. Nhóm Tối Ưu Token (1 plugin) + Đóng Gói 3D
| Thành phần | Tác dụng |
| :--- | :--- |
| **`rtk-token-killer`** *(MCP: `rtk_token_killer`)* | Bọc **RTK v1.4.0** (Rust Token Killer) nén output terminal (`git`, `npm`, `tsc`, `pytest`, `ls`, `grep`, `gh`) **giảm 60–90% token**, kèm luật lọc log ngoài context, trả lời cô đọng, giữ KV-cache và **Subagent Contract** bắt buộc cho mọi subagent. |
| **`3D-Assets-Generator/`** | Kiểm tra chất lượng, tạo ảnh listing và đóng gói file `.glb`/`.fbx` thương mại sau khi hoàn tất video/game. |

---

## Cách cài đặt nhanh

### 1. Trên Antigravity (tự nhận công tắc On/Off trong Customizations)
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\install_all.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\install_plugins.ps1 -Plugin all
```

### 2. Trên Hermes Agent Desktop (4 plugin bật/tắt độc lập + MCP)
```powershell
Set-Location -LiteralPath 'D:\AI-Tools'
& 'C:\Python314\python.exe' -B .\scripts\hermes_ai_tools.py plan
& 'C:\Python314\python.exe' -B .\scripts\hermes_ai_tools.py install
```
Bật/tắt từng plugin bất cứ lúc nào trong **Hermes → Connections / Plugins** hoặc qua lệnh:
```powershell
hermes plugins disable meme-sounds
hermes plugins enable meme-sounds
```
Prompt cài đặt copy-paste sẵn nằm trong [docs/HERMES_AI_TOOLS_PROMPT.md](docs/HERMES_AI_TOOLS_PROMPT.md).

### 3. Kiểm tra & bảo trì
- **Kiểm tra sức khỏe RADK:** `powershell -ExecutionPolicy Bypass -File .\RADK\scripts\doctor.ps1 -Plugin all`
- **Chạy test + gọi thật 4 MCP server AI-Tools:** `python -B -m unittest discover -s .\scripts -p "test_hermes_ai_tools.py" -v`
- **Kiểm tra hợp lệ 1 plugin:** `python -B .\RADK\core\validate_plugin.py .\plugins\<tên-plugin>`
- **Chuyển thư mục / đổi tài khoản:** `powershell -ExecutionPolicy Bypass -File .\RADK\scripts\repair.ps1`

*(Ghi chú: Thư mục `vendors/` chứa `rtk.exe`, `VieNeu-TTS`, `myinstants-mcp`, `dank-meme-sounds` và `cinematic-sfx-packs/` đã được thêm vào `.gitignore` để không làm nặng repo Git.)*
