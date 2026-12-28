#!/usr/bin/env python3
"""FastMCP stdio server wrapping RTK (Rust Token Killer) v1.4.0 OSS binary."""
from __future__ import annotations

import os
from pathlib import Path
import shlex
import subprocess

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("rtk_token_killer")

AI_TOOLS_ROOT = Path(os.environ.get("AI_TOOLS_ROOT", Path(__file__).resolve().parents[3]))
RTK_EXE = AI_TOOLS_ROOT / "vendors" / "rtk" / "rtk.exe"
FORBIDDEN_CHARS = (";", "&&", "||", "|", ">", "<", "`", "$(")


def _exec(args: list[str], cwd: str = "", timeout_sec: int = 60) -> dict:
    if not RTK_EXE.is_file():
        return {"ok": False, "error": f"rtk.exe not found at {RTK_EXE}"}
    work_dir = cwd if cwd and Path(cwd).is_dir() else None
    proc = subprocess.run(
        [str(RTK_EXE), *args],
        cwd=work_dir,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout_sec,
        shell=False,
    )
    out = proc.stdout or ""
    err = proc.stderr or ""
    return {
        "ok": proc.returncode == 0,
        "exit_code": proc.returncode,
        "stdout": out,
        "stderr": err,
        "compressed_chars": len(out) + len(err),
    }


@mcp.tool()
def rtk_status() -> dict:
    """Check RTK binary path and version (offline)."""
    if not RTK_EXE.is_file():
        return {"ok": False, "rtk_exe": str(RTK_EXE), "exists": False}
    res = _exec(["--version"], timeout_sec=15)
    return {
        "ok": res["ok"],
        "rtk_exe": str(RTK_EXE),
        "exists": True,
        "version": res["stdout"].strip(),
    }


@mcp.tool()
def rtk_run(command: str, cwd: str = "", timeout_sec: int = 60) -> dict:
    """Run a single dev command through RTK to compress verbose terminal output (60-90% fewer tokens)."""
    if any(tok in command for tok in FORBIDDEN_CHARS):
        return {"ok": False, "error": "Shell chaining/redirection metacharacters are blocked; pass a single command."}
    parts = [p.strip('"') for p in shlex.split(command, posix=False)]
    if not parts:
        return {"ok": False, "error": "Empty command"}
    if parts[0].lower() in ("rtk", "rtk.exe"):
        parts = parts[1:]
    if not parts:
        return {"ok": False, "error": "Missing subcommand after rtk"}
    return _exec(parts, cwd=cwd, timeout_sec=timeout_sec)


@mcp.tool()
def rtk_gain() -> dict:
    """Show cumulative token savings recorded by RTK."""
    return _exec(["gain"], timeout_sec=20)


@mcp.tool()
def rtk_discover(cwd: str = "") -> dict:
    """Scan local command history/workspace for missed RTK token-saving opportunities."""
    return _exec(["discover"], cwd=cwd, timeout_sec=30)


if __name__ == "__main__":
    mcp.run()
