#!/usr/bin/env python3
"""FastMCP stdio server for searching, browsing, caching & sanitizing meme sounds."""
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

mcp = FastMCP("meme_sounds")

AI_TOOLS_ROOT = Path(os.environ.get("AI_TOOLS_ROOT", Path(__file__).resolve().parents[3]))
MYINSTANTS_REPO = AI_TOOLS_ROOT / "vendors" / "myinstants-mcp"
DANK_REPO = AI_TOOLS_ROOT / "vendors" / "dank-meme-sounds"
CACHE_DIR = AI_TOOLS_ROOT / "vendors" / "meme-sounds-cache"

MYINSTANTS_BASE = "https://www.myinstants.com"
DANK_API = "https://dankmachine.com/api/v1"
UA = "ai-tools-meme-sounds/1.0"
ALLOWED_AUDIO_HOSTS = ("myinstants.com", "www.myinstants.com", "dankmachine.com", "cdn.dankmachine.com")

CATEGORIES = [
    "anime & manga", "games", "memes", "movies", "music", "politics",
    "pranks", "reactions", "sound effects", "sports", "television",
    "tiktok trends", "viral", "whatsapp audios",
]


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


def _http_get_text(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def _parse_myinstants(html: str, limit: int = 10) -> list[dict]:
    pattern = re.compile(r"onclick=\"play\('(/media/sounds/[^']+)',\s*'[^']*',\s*'([^']+)'\)\"")
    results = []
    seen = set()
    for match in pattern.finditer(html):
        rel_url, slug = match.group(1), match.group(2)
        if slug in seen:
            continue
        seen.add(slug)
        results.append({
            "source": "myinstants",
            "slug": slug,
            "name": re.sub(r"-\d+$", "", slug).replace("-", " "),
            "url": MYINSTANTS_BASE + rel_url,
        })
        if len(results) >= limit:
            break
    return results


def _search_dank(query: str, limit: int = 10) -> list[dict]:
    url = f"{DANK_API}/search?q={urllib.parse.quote(query)}&limit={limit}"
    data = json.loads(_http_get_text(url))
    out = []
    for s in data.get("sounds", [])[:limit]:
        out.append({
            "source": "dankmachine",
            "slug": s.get("slug", ""),
            "name": s.get("title", ""),
            "url": s.get("audio_url", ""),
        })
    return out


def _sanitize_sfx(src: Path, dst: Path, target_lufs: float = -17.5) -> dict:
    ff = _find_ffmpeg()
    if not ff:
        shutil.copy2(src, dst)
        return {"sanitized": False, "reason": "ffmpeg not found"}
    p = subprocess.run(
        [ff, "-hide_banner", "-i", str(src), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    dur_m = re.search(r"Duration:\s*(\d+):(\d+):([\d\.]+)", p.stderr)
    dur = (int(dur_m.group(1)) * 3600 + int(dur_m.group(2)) * 60 + float(dur_m.group(3))) if dur_m else 0.0
    i_vals = re.findall(r"I:\s*([-\d\.]+)\s*LUFS", p.stderr)
    cur_lufs = float(i_vals[-1]) if i_vals else target_lufs
    gain_db = max(-18.0, min(18.0, target_lufs - cur_lufs))
    fades = ""
    if dur > 0.06:
        fi = min(0.015, dur * 0.15)
        fo = min(0.025, dur * 0.20)
        fades = f",afade=t=in:st=0:d={fi:.4f}:curve=qsin,afade=t=out:st={max(0.0, dur - fo):.4f}:d={fo:.4f}:curve=qsin"
    af = (
        f"highpass=f=45:poles=2,lowpass=f=14000:poles=2{fades},"
        f"volume={gain_db:.2f}dB,"
        f"alimiter=limit=0.8414:attack=5:release=50:level=false:latency=true"
    )
    dst.parent.mkdir(parents=True, exist_ok=True)
    codec = ["-c:a", "pcm_s24le"] if dst.suffix.lower() == ".wav" else ["-c:a", "libmp3lame", "-b:a", "192k"]
    subprocess.run(
        [ff, "-y", "-hide_banner", "-v", "error", "-i", str(src), "-af", af, "-ar", "48000", "-ac", "2", *codec, str(dst)],
        check=True,
    )
    return {"sanitized": True, "duration_s": round(dur, 3), "target_lufs": target_lufs, "gain_db": round(gain_db, 2)}


@mcp.tool()
def meme_list_categories() -> dict:
    """List supported MyInstants categories, vendored repo status, and cached MP3 count (offline)."""
    cached = list(CACHE_DIR.glob("*.mp3")) if CACHE_DIR.is_dir() else []
    return {
        "ok": True,
        "categories": CATEGORIES,
        "myinstants_repo_exists": MYINSTANTS_REPO.is_dir(),
        "dank_repo_exists": DANK_REPO.is_dir(),
        "cache_dir": str(CACHE_DIR),
        "cached_count": len(cached),
    }


@mcp.tool()
def meme_search(query: str, source: str = "auto", limit: int = 10) -> dict:
    """Search trending meme sounds across MyInstants and/or DankMachine (38,000+ sounds)."""
    results: list[dict] = []
    errors: list[str] = []
    if source in ("auto", "myinstants"):
        try:
            html = _http_get_text(f"{MYINSTANTS_BASE}/en/search/?name={urllib.parse.quote(query)}")
            results.extend(_parse_myinstants(html, limit=limit))
        except Exception as exc:
            errors.append(f"myinstants: {exc}")
    if source == "dankmachine" or (source == "auto" and len(results) < limit):
        try:
            need = max(1, limit - len(results)) if source == "auto" else limit
            results.extend(_search_dank(query, limit=need))
        except Exception as exc:
            errors.append(f"dankmachine: {exc}")
    return {"ok": len(results) > 0 or not errors, "query": query, "count": len(results), "results": results[:limit], "errors": errors}


@mcp.tool()
def meme_browse_trending(category: str = "tiktok trends", limit: int = 12) -> dict:
    """Browse trending meme sound effects by MyInstants category or 'best_of_all_time'."""
    if category == "best_of_all_time":
        url = f"{MYINSTANTS_BASE}/en/best_of_all_time/"
    else:
        url = f"{MYINSTANTS_BASE}/en/categories/{urllib.parse.quote(category)}/"
    try:
        html = _http_get_text(url)
        items = _parse_myinstants(html, limit=limit)
        return {"ok": True, "category": category, "count": len(items), "results": items}
    except Exception as exc:
        return {"ok": False, "category": category, "error": str(exc)}


@mcp.tool()
def meme_download(
    query_or_url: str,
    out_path: str,
    sanitize_sfx: bool = True,
    target_lufs: float = -17.5,
) -> dict:
    """Download a meme sound (by search query or allowlisted MyInstants/DankMachine URL), cache locally, and sanitize."""
    slug = "meme"
    if query_or_url.startswith("https://"):
        parsed = urllib.parse.urlparse(query_or_url)
        if not any(parsed.hostname == h or (parsed.hostname or "").endswith("." + h) for h in ALLOWED_AUDIO_HOSTS):
            return {"ok": False, "error": f"Host not allowlisted: {parsed.hostname}"}
        url = query_or_url
        slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", Path(parsed.path).stem)[:64] or "meme"
    else:
        found = meme_search(query_or_url, source="auto", limit=1)
        if not found.get("results"):
            return {"ok": False, "error": f"No meme sound found for '{query_or_url}'"}
        hit = found["results"][0]
        url = hit["url"]
        slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", hit.get("slug") or query_or_url)[:64] or "meme"

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cached = CACHE_DIR / f"{slug}.mp3"
    if not cached.is_file():
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as resp:
            cached.write_bytes(resp.read())

    dst = Path(out_path).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    if sanitize_sfx:
        info = _sanitize_sfx(cached, dst, target_lufs=target_lufs)
    else:
        shutil.copy2(cached, dst)
        info = {"sanitized": False}
    return {"ok": True, "url": url, "cached_path": str(cached), "out_path": str(dst), **info}


@mcp.tool()
def meme_list_cached() -> dict:
    """List locally cached meme MP3 files in AI-Tools."""
    if not CACHE_DIR.is_dir():
        return {"ok": True, "cache_dir": str(CACHE_DIR), "files": []}
    files = [{"name": p.name, "path": str(p), "bytes": p.stat().st_size} for p in sorted(CACHE_DIR.glob("*.mp3"))]
    return {"ok": True, "cache_dir": str(CACHE_DIR), "count": len(files), "files": files}


if __name__ == "__main__":
    mcp.run()
