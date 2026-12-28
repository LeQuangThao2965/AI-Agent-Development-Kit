#!/usr/bin/env python3
"""FastMCP stdio server for VieNeu-TTS (free local Vietnamese/bilingual TTS + voice cloning)."""
from __future__ import annotations

import glob
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("vieneu_tts")

AI_TOOLS_ROOT = Path(os.environ.get("AI_TOOLS_ROOT", Path(__file__).resolve().parents[3]))
VENDOR_DIR = AI_TOOLS_ROOT / "vendors" / "VieNeu-TTS"
VENV_PYTHON = VENDOR_DIR / ".venv" / "Scripts" / "python.exe"
WORKER = Path(__file__).resolve().parent / "worker.py"


def _find_ffmpeg() -> str | None:
    found = shutil.which("ffmpeg")
    if found:
        return found
    if os.name == "nt":
        pattern = os.path.join(
            os.environ.get("LOCALAPPDATA", ""),
            "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg_*", "*", "bin", "ffmpeg.exe",
        )
        matches = sorted(glob.glob(pattern))
        if matches:
            return matches[-1]
    return None


def _run_worker(payload: dict, timeout: int = 300) -> dict:
    if not VENV_PYTHON.is_file():
        return {
            "ok": False,
            "error": f"VieNeu-TTS venv not found at {VENV_PYTHON}. Run 'uv sync --python 3.12' inside {VENDOR_DIR}.",
        }
    proc = subprocess.run(
        [str(VENV_PYTHON), "-B", str(WORKER)],
        input=json.dumps(payload, ensure_ascii=False),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    raw = (proc.stdout or "").strip().splitlines()
    for line in reversed(raw):
        line = line.strip()
        if line.startswith("{") and line.endswith("}"):
            try:
                return json.loads(line)
            except json.JSONDecodeError:
                pass
    return {
        "ok": False,
        "exit_code": proc.returncode,
        "error": (proc.stderr or proc.stdout or "Worker returned no JSON output")[-1000:],
    }


def _normalize_audio(src: Path, dst: Path, target_lufs: float = -14.0) -> dict:
    ff = _find_ffmpeg()
    if not ff:
        shutil.copy2(src, dst)
        return {"normalized": False, "reason": "ffmpeg not found"}
    p1 = subprocess.run(
        [ff, "-y", "-hide_banner", "-i", str(src), "-af",
         f"highpass=f=65:poles=2,loudnorm=I={target_lufs}:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
    limiter = "alimiter=limit=0.8414:attack=5:release=50:level=false:latency=true"
    if m:
        st = json.loads(m.group(0))
        af = (
            f"highpass=f=65:poles=2,"
            f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:linear=true"
            f":measured_I={st['input_i']}:measured_TP={st['input_tp']}"
            f":measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}"
            f":offset={st['target_offset']},{limiter}"
        )
    else:
        af = f"highpass=f=65:poles=2,{limiter}"
    codec = ["-c:a", "libmp3lame", "-b:a", "192k"] if dst.suffix.lower() == ".mp3" else ["-c:a", "pcm_s24le"]
    subprocess.run(
        [ff, "-y", "-hide_banner", "-v", "error", "-i", str(src), "-af", af, "-ar", "48000", *codec, str(dst)],
        check=True,
    )
    return {"normalized": True, "target_lufs": target_lufs, "true_peak_dbtp": -1.5}


@mcp.tool()
def vieneu_status() -> dict:
    """Check VieNeu-TTS installation status, venv readiness, FFmpeg availability, and default mode."""
    import_ok = False
    if VENV_PYTHON.is_file():
        try:
            chk = subprocess.run(
                [str(VENV_PYTHON), "-c", "import importlib.util; print('OK' if importlib.util.find_spec('vieneu') else 'NO')"],
                capture_output=True, text=True, timeout=15,
            )
            import_ok = chk.returncode == 0 and "OK" in chk.stdout
        except subprocess.TimeoutExpired:
            import_ok = False
    return {
        "ok": True,
        "vendor_dir": str(VENDOR_DIR),
        "repo_exists": VENDOR_DIR.is_dir(),
        "venv_python": str(VENV_PYTHON),
        "venv_exists": VENV_PYTHON.is_file(),
        "vieneu_import_ok": import_ok,
        "ffmpeg": _find_ffmpeg(),
        "default_mode": "v3 Turbo (48kHz ONNX CPU, torch-free)",
        "fallback_mode": "v3nano (24kHz ONNX CPU)",
    }


@mcp.tool()
def vieneu_list_voices(mode: str = "turbo") -> dict:
    """List available built-in and saved cloned voices for VieNeu-TTS."""
    return _run_worker({"action": "list_voices", "mode": mode})


@mcp.tool()
def vieneu_speak(
    text: str,
    out_path: str,
    voice: str = "",
    ref_audio: str = "",
    denoise: bool = True,
    speed: float = 1.0,
    math_mode: bool = False,
    mode: str = "turbo",
    normalize_lufs: bool = True,
) -> dict:
    """Synthesize Vietnamese/English speech with VieNeu-TTS (optionally cloning ref_audio) and normalize to -14 LUFS."""
    dst = Path(out_path).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp_wav = Path(tmp.name)
    try:
        res = _run_worker({
            "action": "speak",
            "mode": mode,
            "text": text,
            "out_path": str(tmp_wav),
            "voice": voice,
            "ref_audio": ref_audio,
            "denoise": denoise,
            "speed": speed,
            "math_mode": math_mode,
        })
        if not res.get("ok"):
            return res
        if normalize_lufs or dst.suffix.lower() == ".mp3":
            norm_info = _normalize_audio(tmp_wav, dst, target_lufs=-14.0)
            res["post"] = norm_info
        else:
            shutil.copy2(tmp_wav, dst)
        res["out_path"] = str(dst)
        return res
    finally:
        tmp_wav.unlink(missing_ok=True)


@mcp.tool()
def vieneu_clone_voice(voice_name: str, ref_audio: str, denoise: bool = True) -> dict:
    """Enroll and persist a reusable cloned voice profile from a 3-8 second reference clip."""
    return _run_worker({
        "action": "clone_voice",
        "voice_name": voice_name,
        "ref_audio": str(Path(ref_audio).resolve()),
        "denoise": denoise,
    })


@mcp.tool()
def vieneu_remove_voice(voice_name: str) -> dict:
    """Remove a previously saved cloned voice profile."""
    return _run_worker({"action": "remove_voice", "voice_name": voice_name})


@mcp.tool()
def vieneu_denoise(in_path: str, out_path: str) -> dict:
    """Clean background noise from a voice reference clip before cloning."""
    return _run_worker({
        "action": "denoise",
        "in_path": str(Path(in_path).resolve()),
        "out_path": str(Path(out_path).resolve()),
    })


if __name__ == "__main__":
    mcp.run()
