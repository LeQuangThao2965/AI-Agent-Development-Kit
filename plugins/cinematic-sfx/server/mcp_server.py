#!/usr/bin/env python3
"""FastMCP stdio server for commercial-safe Cinematic SFX (Kenney CC0, Sonniss local, NASA Audio, Freesound CC0)."""
from __future__ import annotations

import glob
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import urllib.parse
import urllib.request

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("cinematic_sfx")

AI_TOOLS_ROOT = Path(os.environ.get("AI_TOOLS_ROOT", Path(__file__).resolve().parents[3]))
PACKS_DIR = AI_TOOLS_ROOT / "vendors" / "cinematic-sfx-packs"
CACHE_DIR = AI_TOOLS_ROOT / "vendors" / "cinematic-sfx-cache"
AUDIO_EXTS = {".ogg", ".wav", ".mp3", ".flac", ".m4a"}
ALLOWED_ONLINE_HOSTS = ("images-assets.nasa.gov", "nasa.gov", "cdn.freesound.org", "freesound.org")
UA = "ai-tools-cinematic-sfx/1.0"

PRESETS = {
    "punchy": "highpass=f=45:poles=2,lowpass=f=14000:poles=2,equalizer=f=220:t=q:w=1.2:g=2.0,equalizer=f=3800:t=q:w=1.5:g=-3.0,highshelf=f=6500:g=-3.5",
    "whoosh": "highpass=f=60:poles=2,lowpass=f=11000:poles=2,equalizer=f=240:t=q:w=1.0:g=3.0,equalizer=f=3800:t=q:w=1.4:g=-4.5,highshelf=f=6000:g=-5.0",
    "mechanical": "highpass=f=50:poles=2,lowpass=f=14000:poles=2,equalizer=f=220:t=q:w=1.2:g=2.5,equalizer=f=3800:t=q:w=1.5:g=-2.5,highshelf=f=7000:g=-2.5",
    "bed": "highpass=f=45:poles=2,lowpass=f=12000:poles=2,equalizer=f=220:t=q:w=1.1:g=2.5",
}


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


def _get_env_key(name: str) -> str:
    val = os.environ.get(name, "").strip()
    if val:
        return val
    env_file = AI_TOOLS_ROOT / ".env"
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8", errors="replace").splitlines():
            s = line.strip()
            if s.startswith(name + "="):
                return s.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _http_json(url: str, headers: dict | None = None, timeout: int = 20) -> dict | list:
    hdrs = {"User-Agent": UA, **(headers or {})}
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def _local_files() -> list[Path]:
    if not PACKS_DIR.is_dir():
        return []
    return sorted(p for p in PACKS_DIR.rglob("*") if p.is_file() and p.suffix.lower() in AUDIO_EXTS)


def _pack_summary() -> dict[str, int]:
    counts: dict[str, int] = {}
    for p in _local_files():
        rel = p.relative_to(PACKS_DIR).parts
        key = "/".join(rel[:2]) if len(rel) >= 3 else (rel[0] if len(rel) >= 2 else "root")
        counts[key] = counts.get(key, 0) + 1
    return counts


@mcp.tool()
def sfx_status() -> dict:
    """Check local CC0 packs, NASA API readiness, Freesound key presence, and FFmpeg availability (offline)."""
    packs = _pack_summary()
    return {
        "ok": True,
        "packs_dir": str(PACKS_DIR),
        "cache_dir": str(CACHE_DIR),
        "local_sound_count": sum(packs.values()),
        "packs": packs,
        "nasa_api_ready": True,
        "freesound_key_configured": bool(_get_env_key("FREESOUND_API_KEY")),
        "ffmpeg": _find_ffmpeg(),
    }


@mcp.tool()
def sfx_list_packs() -> dict:
    """List installed local cinematic SFX packs and file counts."""
    packs = _pack_summary()
    return {"ok": True, "packs_dir": str(PACKS_DIR), "total_files": sum(packs.values()), "packs": packs}


@mcp.tool()
def sfx_search_local(query: str = "", pack: str = "", limit: int = 20) -> dict:
    """Search local CC0/royalty-free SFX packs (Kenney CC0 + Sonniss GDC if added)."""
    terms = [t.lower() for t in query.split() if t.strip()]
    pack_l = pack.strip().lower()
    hits = []
    for p in _local_files():
        rel = str(p.relative_to(PACKS_DIR)).replace("\\", "/")
        rel_l = rel.lower()
        if pack_l and pack_l not in rel_l:
            continue
        if terms and not all(t in rel_l for t in terms):
            continue
        hits.append({"source": "local", "rel_path": rel, "path": str(p), "bytes": p.stat().st_size})
        if len(hits) >= limit:
            break
    return {"ok": True, "query": query, "count": len(hits), "results": hits}


def _search_nasa(query: str, limit: int = 10) -> list[dict]:
    url = f"https://images-api.nasa.gov/search?q={urllib.parse.quote(query)}&media_type=audio"
    data = _http_json(url)
    items = (data.get("collection") or {}).get("items", [])[:limit]
    results = []
    for item in items:
        d = (item.get("data") or [{}])[0]
        href = item.get("href", "")
        audio_url = ""
        if href:
            try:
                assets = _http_json(href, timeout=15)
                if isinstance(assets, list):
                    mp3s = [a for a in assets if isinstance(a, str) and a.lower().endswith((".mp3", ".wav"))]
                    audio_url = mp3s[0] if mp3s else ""
            except Exception:
                audio_url = ""
        if audio_url:
            results.append({
                "source": "nasa",
                "nasa_id": d.get("nasa_id", ""),
                "title": d.get("title", ""),
                "license": "U.S. Public Domain (NASA)",
                "url": audio_url,
            })
    return results


def _search_freesound(query: str, limit: int = 10) -> tuple[list[dict], str]:
    key = _get_env_key("FREESOUND_API_KEY")
    if not key:
        return [], "FREESOUND_API_KEY not set in environment or D:\\AI-Tools\\.env (optional free key)."
    params = urllib.parse.urlencode({
        "query": query,
        "filter": 'license:"Creative Commons 0"',
        "fields": "id,name,duration,license,previews",
        "page_size": limit,
    })
    url = f"https://freesound.org/apiv2/search/text/?{params}"
    data = _http_json(url, headers={"Authorization": f"Token {key}"})
    results = []
    for item in data.get("results", [])[:limit]:
        previews = item.get("previews") or {}
        audio_url = previews.get("preview-hq-mp3") or previews.get("preview-lq-mp3") or ""
        if audio_url:
            results.append({
                "source": "freesound_cc0",
                "id": item.get("id"),
                "title": item.get("name", ""),
                "duration_s": round(float(item.get("duration", 0)), 2),
                "license": item.get("license", "CC0"),
                "url": audio_url,
            })
    return results, ""


@mcp.tool()
def sfx_search_online(query: str, source: str = "auto", limit: int = 10) -> dict:
    """Search commercial-safe online SFX: NASA Public Domain Audio (no key) and/or Freesound CC0 API."""
    results: list[dict] = []
    notes: list[str] = []
    if source in ("auto", "nasa"):
        try:
            results.extend(_search_nasa(query, limit=limit))
        except Exception as exc:
            notes.append(f"nasa error: {exc}")
    if source in ("auto", "freesound"):
        try:
            fs_res, note = _search_freesound(query, limit=limit)
            results.extend(fs_res)
            if note:
                notes.append(note)
        except Exception as exc:
            notes.append(f"freesound error: {exc}")
    return {"ok": True, "query": query, "count": len(results), "results": results[:limit], "notes": notes}


@mcp.tool()
def sfx_export(
    source_path_or_url: str,
    out_path: str,
    role: str = "sfx",
    preset: str = "punchy",
    target_lufs: float = -17.5,
    sanitize: bool = True,
) -> dict:
    """Export a local pack file or allowlisted NASA/Freesound URL to out_path with optional FFmpeg DSP sanitization."""
    if source_path_or_url.startswith("https://"):
        parsed = urllib.parse.urlparse(source_path_or_url)
        if not any(parsed.hostname == h or (parsed.hostname or "").endswith("." + h) for h in ALLOWED_ONLINE_HOSTS):
            return {"ok": False, "error": f"Host not allowlisted: {parsed.hostname}"}
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", Path(parsed.path).stem)[:64] or "sfx"
        ext = Path(parsed.path).suffix.lower() or ".mp3"
        src = CACHE_DIR / f"{slug}{ext}"
        if not src.is_file():
            req = urllib.request.Request(source_path_or_url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                src.write_bytes(resp.read())
    else:
        src = Path(source_path_or_url).resolve()
        if not src.is_file():
            return {"ok": False, "error": f"Source file not found: {src}"}
        if not src.is_relative_to(PACKS_DIR.resolve()) and not src.is_relative_to(CACHE_DIR.resolve()):
            return {"ok": False, "error": "Local source must be inside vendors/cinematic-sfx-packs or cinematic-sfx-cache."}

    dst = Path(out_path).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    ff = _find_ffmpeg()
    if not sanitize or not ff:
        shutil.copy2(src, dst)
        return {"ok": True, "source": str(src), "out_path": str(dst), "sanitized": False}

    eq = PRESETS.get(preset, PRESETS["punchy"])
    probe = subprocess.run(
        [ff, "-hide_banner", "-i", str(src), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    dur_m = re.search(r"Duration:\s*(\d+):(\d+):([\d\.]+)", probe.stderr)
    dur = (int(dur_m.group(1)) * 3600 + int(dur_m.group(2)) * 60 + float(dur_m.group(3))) if dur_m else 0.0
    i_vals = re.findall(r"I:\s*([-\d\.]+)\s*LUFS", probe.stderr)
    cur_lufs = float(i_vals[-1]) if i_vals else target_lufs
    limiter = "alimiter=limit=0.8414:attack=5:release=50:level=false:latency=true"
    fades = ""
    if role != "bed" and dur > 0.06:
        fi = min(0.015, dur * 0.15)
        fo = min(0.025, dur * 0.20)
        fades = f",afade=t=in:st=0:d={fi:.4f}:curve=qsin,afade=t=out:st={max(0.0, dur - fo):.4f}:d={fo:.4f}:curve=qsin"

    if dur >= 3.0:
        p1 = subprocess.run(
            [ff, "-y", "-hide_banner", "-i", str(src), "-af", f"{eq}{fades},loudnorm=I={target_lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
        if m:
            st = json.loads(m.group(0))
            ln = (
                f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:linear=true"
                f":measured_I={st['input_i']}:measured_TP={st['input_tp']}"
                f":measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}"
                f":offset={st['target_offset']}"
            )
            af = f"{eq}{fades},{ln},{limiter}"
        else:
            gain_db = max(-18.0, min(18.0, target_lufs - cur_lufs))
            af = f"{eq}{fades},volume={gain_db:.2f}dB,{limiter}"
    else:
        gain_db = max(-18.0, min(18.0, target_lufs - cur_lufs))
        af = f"{eq}{fades},volume={gain_db:.2f}dB,{limiter}"

    codec = ["-c:a", "pcm_s24le"] if dst.suffix.lower() == ".wav" else ["-c:a", "libmp3lame", "-b:a", "192k"]
    subprocess.run(
        [ff, "-y", "-hide_banner", "-v", "error", "-i", str(src), "-af", af, "-ar", "48000", "-ac", "2", *codec, str(dst)],
        check=True,
    )
    return {"ok": True, "source": str(src), "out_path": str(dst), "sanitized": True, "target_lufs": target_lufs, "duration_s": round(dur, 3)}


if __name__ == "__main__":
    mcp.run()
