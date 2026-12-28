#!/usr/bin/env python3
"""Isolated worker executed inside D:/AI-Tools/vendors/VieNeu-TTS/.venv."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path


def _build_tts(mode: str = "turbo"):
    from vieneu import Vieneu
    if mode == "v3nano":
        return Vieneu(mode="v3nano"), 24000
    return Vieneu(backend="onnx"), 48000


def main() -> int:
    payload = json.loads(sys.stdin.read())
    action = payload.get("action")
    mode = payload.get("mode", "turbo")

    if action == "list_voices":
        tts, sr = _build_tts(mode)
        voices = [{"label": str(label), "voice_id": str(vid)} for label, vid in tts.list_preset_voices()]
        print(json.dumps({"ok": True, "sample_rate": sr, "voices": voices}, ensure_ascii=False))
        return 0

    if action == "speak":
        tts, sr = _build_tts(mode)
        text = payload["text"]
        out_path = Path(payload["out_path"])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        kwargs = {}
        if payload.get("voice"):
            kwargs["voice"] = payload["voice"]
        if payload.get("ref_audio"):
            kwargs["ref_audio"] = payload["ref_audio"]
            kwargs["denoise"] = bool(payload.get("denoise", True))
        if payload.get("math_mode"):
            kwargs["math_mode"] = True
        if payload.get("speed") is not None and abs(float(payload["speed"]) - 1.0) > 1e-3:
            kwargs["speed"] = float(payload["speed"])
        t0 = time.time()
        audio = tts.infer(text, **kwargs)
        elapsed = time.time() - t0
        tts.save(audio, str(out_path))
        dur = len(audio) / float(sr) if sr else 0.0
        rtf = (elapsed / dur) if dur > 0 else 0.0
        print(json.dumps({
            "ok": True,
            "out_path": str(out_path),
            "sample_rate": sr,
            "duration_s": round(dur, 3),
            "elapsed_s": round(elapsed, 3),
            "rtf": round(rtf, 4),
        }, ensure_ascii=False))
        return 0

    if action == "clone_voice":
        tts, sr = _build_tts(mode)
        name = payload["voice_name"]
        ref_audio = payload["ref_audio"]
        denoise = bool(payload.get("denoise", True))
        tts.add_voice(name, ref_audio, denoise=denoise)
        tts.save_voices()
        print(json.dumps({"ok": True, "voice_name": name, "ref_audio": ref_audio, "saved": True}, ensure_ascii=False))
        return 0

    if action == "remove_voice":
        tts, _ = _build_tts(mode)
        name = payload["voice_name"]
        tts.remove_voice(name)
        tts.save_voices()
        print(json.dumps({"ok": True, "removed": name}, ensure_ascii=False))
        return 0

    if action == "denoise":
        tts, _ = _build_tts(mode)
        in_path = payload["in_path"]
        out_path = payload["out_path"]
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        _, sr = tts.denoise(in_path, out_path=out_path)
        print(json.dumps({"ok": True, "out_path": out_path, "sample_rate": sr}, ensure_ascii=False))
        return 0

    raise ValueError(f"Unknown action: {action}")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}"}, ensure_ascii=False))
        sys.exit(1)
