#!/usr/bin/env python3
"""Lightweight, throttled update checker and opt-in updater for t3-multi-model-orchestration.

Supports installations from:
  - LimHub (detected dynamically via `.lim-install.json` in the skill directory)
  - Git clone (detected via `.git` in the skill directory)
  - `npx skills` CLI (detected via `.skill-lock.json` / `skills-lock.json`)
  - Standalone directory / ZIP download (GitHub raw fallback)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

SKILL_NAME = "t3-multi-model-orchestration"
GITHUB_REPO = "liuzhao1225/t3-multi-model-orchestration"
GITHUB_BRANCH = "main"
GITHUB_RAW_SKILL_URL = (
    f"https://raw.githubusercontent.com/{GITHUB_REPO}/{GITHUB_BRANCH}/SKILL.md"
)
GITHUB_TARBALL_URL = (
    f"https://codeload.github.com/{GITHUB_REPO}/tar.gz/refs/heads/{GITHUB_BRANCH}"
)

DEFAULT_TTL_SECONDS = 24 * 60 * 60
ERROR_BACKOFF_SECONDS = 60 * 60
HTTP_TIMEOUT_SECONDS = 3
LIM_TIMEOUT_SECONDS = 5
DISABLE_ENV_VAR = "MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK"

SKILL_DIR = Path(__file__).resolve().parent.parent


def parse_semver(raw: str | None) -> tuple[int, int, int] | None:
    if not raw:
        return None
    match = re.match(r"^\s*v?(\d+)\.(\d+)\.(\d+)(?:[-+].*)?\s*$", raw.strip())
    if not match:
        return None
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def parse_frontmatter_version(text: str) -> str | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for line in lines[1:]:
        stripped = line.strip()
        if stripped == "---":
            break
        match = re.match(r"^version\s*:\s*['\"]?([^'\"\s#]+)['\"]?", stripped)
        if match:
            return match.group(1).strip()
    return None


def read_local_version(skill_dir: Path) -> str | None:
    skill_md = skill_dir / "SKILL.md"
    if skill_md.is_file():
        try:
            ver = parse_frontmatter_version(
                skill_md.read_text(encoding="utf-8", errors="replace")
            )
            if ver:
                return ver
        except OSError:
            pass

    lim_meta = read_lim_install_meta(skill_dir)
    if lim_meta and isinstance(lim_meta.get("version"), str):
        return lim_meta["version"].strip()
    return None


def read_lim_install_meta(skill_dir: Path) -> dict[str, Any] | None:
    meta_path = skill_dir / ".lim-install.json"
    if not meta_path.is_file():
        return None
    try:
        data = json.loads(meta_path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and data.get("namespace") and data.get("skill"):
            return data
    except (OSError, json.JSONDecodeError):
        return None
    return None


def is_skills_cli_managed(skill_dir: Path) -> bool:
    candidates = [Path.home() / ".agents" / ".skill-lock.json"]
    for parent in skill_dir.parents:
        candidates.append(parent / ".skill-lock.json")
        candidates.append(parent / "skills-lock.json")

    seen: set[Path] = set()
    for lock_path in candidates:
        if lock_path in seen or not lock_path.is_file():
            continue
        seen.add(lock_path)
        try:
            data = json.loads(lock_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        skills = data.get("skills") if isinstance(data, dict) else None
        if isinstance(skills, dict) and (
            SKILL_NAME in skills or "multi-model-orchestration" in skills
        ):
            return True
    return False


def detect_install_info(skill_dir: Path) -> dict[str, Any]:
    lim_meta = read_lim_install_meta(skill_dir)
    if lim_meta:
        namespace = str(lim_meta["namespace"]).strip()
        skill = str(lim_meta["skill"]).strip()
        canonical_id = str(lim_meta.get("canonical_id") or f"@{namespace}/{skill}").strip()
        registry = str(lim_meta.get("registry") or "").strip()
        default_lim_root = (Path.home() / ".lim" / "skills").resolve()
        custom_dir = ""
        if (
            skill_dir.name == skill
            and skill_dir.parent.name == namespace
            and skill_dir.parent.parent.resolve() != default_lim_root
        ):
            custom_dir = str(skill_dir.parent.parent.resolve())
        cmd_parts = ["lim", "install", canonical_id]
        if registry:
            cmd_parts.extend(["--registry", registry])
        if custom_dir:
            cmd_parts.extend(["--dir", custom_dir])
        return {
            "kind": "limhub",
            "source_label": f"limhub ({canonical_id})",
            "canonical_id": canonical_id,
            "namespace": namespace,
            "skill": skill,
            "registry": registry,
            "custom_dir": custom_dir,
            "update_cmd": " ".join(cmd_parts),
        }

    if (skill_dir / ".git").exists():
        return {
            "kind": "git",
            "source_label": f"github ({GITHUB_REPO})",
            "update_cmd": f'git -C "{skill_dir}" pull --ff-only',
        }

    if is_skills_cli_managed(skill_dir):
        return {
            "kind": "skills-cli",
            "source_label": f"github ({GITHUB_REPO})",
            "update_cmd": "npx -y skills update",
        }

    return {
        "kind": "standalone",
        "source_label": f"github ({GITHUB_REPO})",
        "update_cmd": f'python3 "{skill_dir / "scripts" / "check_update.py"}" --apply',
    }


def cache_file_path(skill_dir: Path) -> Path:
    base = Path(os.environ.get("XDG_CACHE_HOME") or (Path.home() / ".cache"))
    digest = hashlib.sha256(str(skill_dir).encode("utf-8")).hexdigest()[:12]
    return base / SKILL_NAME / f"update-check-{digest}.json"


def load_cache(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError):
        return None


def save_cache(path: Path, payload: dict[str, Any]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(path)
    except OSError:
        pass


def clear_cache(path: Path) -> None:
    try:
        if path.exists():
            path.unlink()
    except OSError:
        pass


def fetch_limhub_latest_version(info: dict[str, Any]) -> tuple[str | None, str | None]:
    lim_bin = shutil.which("lim")
    if not lim_bin:
        return None, "lim CLI not found in PATH"

    cmd = [
        lim_bin,
        "search",
        info["skill"],
        "--namespace",
        info["namespace"],
        "--json",
    ]
    if info.get("registry"):
        cmd.extend(["--registry", info["registry"]])

    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=LIM_TIMEOUT_SECONDS,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"lim search failed: {exc}"

    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip().splitlines()
        msg = detail[-1] if detail else f"exit {proc.returncode}"
        return None, f"lim search error: {msg}"

    try:
        items = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return None, "invalid JSON from lim search"

    if not isinstance(items, list):
        return None, "unexpected lim search response"

    for item in items:
        if not isinstance(item, dict):
            continue
        if (
            item.get("slug") == info["skill"]
            and item.get("namespace_slug") == info["namespace"]
        ):
            latest = item.get("latest_published_version")
            if not latest and isinstance(item.get("latest_release"), dict):
                latest = item["latest_release"].get("version")
            if isinstance(latest, str) and latest.strip():
                return latest.strip(), None

    return None, f"{info['canonical_id']} not found in registry search"


def fetch_github_head_text(url: str, timeout: int = HTTP_TIMEOUT_SECONDS) -> tuple[str | None, str | None]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": f"{SKILL_NAME}-update-check",
            "Range": "bytes=0-2047",
            "Cache-Control": "no-cache",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read(4096).decode("utf-8", errors="replace"), None
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, ssl.SSLError) and shutil.which("curl"):
            return fetch_github_head_text_curl(url, timeout)
        return None, f"network error: {exc.reason}"
    except Exception as exc:  # noqa: BLE001
        return None, f"request error: {exc}"


def fetch_github_head_text_curl(url: str, timeout: int) -> tuple[str | None, str | None]:
    try:
        proc = subprocess.run(
            [
                "curl",
                "-fsSL",
                "--max-time",
                str(timeout),
                "-H",
                "Range: bytes=0-2047",
                "-H",
                "Cache-Control: no-cache",
                url,
            ],
            capture_output=True,
            text=True,
            timeout=timeout + 2,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"curl failed: {exc}"
    if proc.returncode != 0:
        return None, f"curl exit {proc.returncode}"
    return proc.stdout[:4096], None


def fetch_github_latest_version() -> tuple[str | None, str | None]:
    text, err = fetch_github_head_text(GITHUB_RAW_SKILL_URL)
    if err or text is None:
        return None, err or "empty response"
    version = parse_frontmatter_version(text)
    if not version:
        return None, "remote SKILL.md has no frontmatter version"
    return version, None


def fetch_latest_version(info: dict[str, Any]) -> tuple[str | None, str | None]:
    if info["kind"] == "limhub":
        return fetch_limhub_latest_version(info)
    return fetch_github_latest_version()


def print_result(
    status: str,
    *,
    current: str | None = None,
    latest: str | None = None,
    info: dict[str, Any] | None = None,
    detail: str | None = None,
    as_json: bool = False,
) -> None:
    if as_json:
        payload = {
            "status": status,
            "current": current,
            "latest": latest,
            "install_kind": info["kind"] if info else None,
            "source": info["source_label"] if info else None,
            "update_cmd": info["update_cmd"] if info else None,
            "detail": detail,
        }
        print(json.dumps(payload, ensure_ascii=False))
        return

    if status == "UPDATE_AVAILABLE":
        print("UPDATE_AVAILABLE")
        print(f"current: {current}")
        print(f"latest: {latest}")
        if info:
            print(f"source: {info['source_label']}")
            print(f"update_cmd: {info['update_cmd']}")
    elif status == "UP_TO_DATE":
        print(f"UP_TO_DATE {current or 'unknown'}")
    else:
        suffix = f": {detail}" if detail else ""
        print(f"{status}{suffix}")


def run_check(args: argparse.Namespace) -> int:
    if os.environ.get(DISABLE_ENV_VAR, "").strip().lower() in {"1", "true", "yes"}:
        print_result("CHECK_DISABLED", detail=f"{DISABLE_ENV_VAR} is set", as_json=args.json)
        return 0

    current = read_local_version(SKILL_DIR)
    current_tuple = parse_semver(current)
    info = detect_install_info(SKILL_DIR)
    if not current or not current_tuple:
        print_result(
            "CHECK_SKIPPED",
            current=current,
            info=info,
            detail="local SKILL.md version missing or invalid",
            as_json=args.json,
        )
        return 0

    cpath = cache_file_path(SKILL_DIR)
    now = int(time.time())

    if not args.force:
        cached = load_cache(cpath)
        if cached and cached.get("kind") == info["kind"]:
            checked_at = int(cached.get("checked_at") or 0)
            ok = bool(cached.get("ok"))
            ttl = args.ttl if ok else min(args.ttl, ERROR_BACKOFF_SECONDS)
            if now - checked_at < ttl:
                cached_latest = cached.get("latest")
                latest_tuple = parse_semver(cached_latest) if isinstance(cached_latest, str) else None
                if ok and latest_tuple and latest_tuple > current_tuple:
                    print_result(
                        "UPDATE_AVAILABLE",
                        current=current,
                        latest=cached_latest,
                        info=info,
                        as_json=args.json,
                    )
                    return 0
                if ok:
                    print_result("UP_TO_DATE", current=current, latest=cached_latest, info=info, as_json=args.json)
                    return 0
                print_result(
                    "CHECK_SKIPPED",
                    current=current,
                    info=info,
                    detail=f"cached backoff ({cached.get('error', 'recent failure')})",
                    as_json=args.json,
                )
                return 0

    latest, err = fetch_latest_version(info)
    latest_tuple = parse_semver(latest)
    if err or not latest or not latest_tuple:
        save_cache(
            cpath,
            {
                "kind": info["kind"],
                "checked_at": now,
                "ok": False,
                "error": err or "invalid remote version",
            },
        )
        print_result(
            "CHECK_SKIPPED",
            current=current,
            info=info,
            detail=err or "invalid remote version",
            as_json=args.json,
        )
        return 0

    save_cache(
        cpath,
        {
            "kind": info["kind"],
            "checked_at": now,
            "ok": True,
            "latest": latest,
            "source": info["source_label"],
        },
    )

    if latest_tuple > current_tuple:
        print_result(
            "UPDATE_AVAILABLE",
            current=current,
            latest=latest,
            info=info,
            as_json=args.json,
        )
    else:
        print_result("UP_TO_DATE", current=current, latest=latest, info=info, as_json=args.json)
    return 0


def download_file(url: str, dest: Path, timeout: int = 20) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": f"{SKILL_NAME}-updater"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp, dest.open("wb") as out:
            shutil.copyfileobj(resp, out)
        return
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, ssl.SSLError) and shutil.which("curl"):
            proc = subprocess.run(
                ["curl", "-fsSL", "--max-time", str(timeout), "-o", str(dest), url],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode == 0:
                return
            raise RuntimeError(proc.stderr.strip() or f"curl exit {proc.returncode}") from exc
        raise RuntimeError(f"download failed: {exc.reason}") from exc


def safe_extract_tarball(archive_path: Path, extract_root: Path) -> Path:
    with tarfile.open(archive_path, "r:gz") as tf:
        members = tf.getmembers()
        if not members:
            raise RuntimeError("downloaded archive is empty")

        top_dirs: set[str] = set()
        safe_members: list[tarfile.TarInfo] = []
        for member in members:
            rel = Path(member.name)
            if rel.is_absolute() or ".." in rel.parts:
                raise RuntimeError(f"unsafe archive path: {member.name}")
            if member.issym() or member.islnk() or member.isdev():
                raise RuntimeError(f"unsupported special archive entry: {member.name}")
            if rel.parts:
                top_dirs.add(rel.parts[0])
            safe_members.append(member)

        if len(top_dirs) != 1:
            raise RuntimeError("unexpected archive layout")

        tf.extractall(path=extract_root, members=safe_members)
        extracted_dir = extract_root / next(iter(top_dirs))
        if not (extracted_dir / "SKILL.md").is_file():
            raise RuntimeError("downloaded archive is missing SKILL.md")
        return extracted_dir


def apply_standalone_update(skill_dir: Path) -> int:
    with tempfile.TemporaryDirectory(prefix=f"{SKILL_NAME}-update-") as tmp:
        tmp_path = Path(tmp)
        archive_path = tmp_path / "release.tar.gz"
        download_file(GITHUB_TARBALL_URL, archive_path)
        extracted_dir = safe_extract_tarball(archive_path, tmp_path / "extracted")

        for item in extracted_dir.iterdir():
            if item.name == ".git":
                continue
            target = skill_dir / item.name
            if item.is_dir():
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(item, target)
            elif item.is_file():
                shutil.copy2(item, target)

    new_version = read_local_version(skill_dir)
    print(f"UPDATED standalone to {new_version or 'latest'}")
    return 0


def run_apply() -> int:
    info = detect_install_info(SKILL_DIR)
    cpath = cache_file_path(SKILL_DIR)

    if info["kind"] == "limhub":
        lim_bin = shutil.which("lim")
        if not lim_bin:
            print("ERROR: lim CLI not found in PATH", file=sys.stderr)
            return 1
        cmd = [lim_bin, "install", info["canonical_id"]]
        if info.get("registry"):
            cmd.extend(["--registry", info["registry"]])
        if info.get("custom_dir"):
            cmd.extend(["--dir", info["custom_dir"]])
        proc = subprocess.run(cmd, check=False)
        if proc.returncode == 0:
            clear_cache(cpath)
        return proc.returncode

    if info["kind"] == "git":
        status = subprocess.run(
            ["git", "-C", str(SKILL_DIR), "status", "--porcelain"],
            capture_output=True,
            text=True,
            check=False,
        )
        if status.returncode != 0:
            print(f"ERROR: git status failed: {status.stderr.strip()}", file=sys.stderr)
            return status.returncode
        if status.stdout.strip():
            print(
                f"ERROR: uncommitted local changes in {SKILL_DIR}; commit or stash before updating.",
                file=sys.stderr,
            )
            return 1
        proc = subprocess.run(
            ["git", "-C", str(SKILL_DIR), "pull", "--ff-only"],
            check=False,
        )
        if proc.returncode == 0:
            clear_cache(cpath)
            print(f"UPDATED git to {read_local_version(SKILL_DIR) or 'latest'}")
        return proc.returncode

    if info["kind"] == "skills-cli":
        npx_bin = shutil.which("npx")
        if not npx_bin:
            print("ERROR: npx not found in PATH", file=sys.stderr)
            return 1
        proc = subprocess.run([npx_bin, "-y", "skills", "update"], check=False)
        if proc.returncode == 0:
            clear_cache(cpath)
        return proc.returncode

    try:
        rc = apply_standalone_update(SKILL_DIR)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: standalone update failed: {exc}", file=sys.stderr)
        return 1
    if rc == 0:
        clear_cache(cpath)
    return rc


def main() -> int:
    parser = argparse.ArgumentParser(
        description=f"Check for updates to {SKILL_NAME} (read-only by default)."
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Bypass the local 24-hour cache and check remotely now.",
    )
    parser.add_argument(
        "--ttl",
        type=int,
        default=DEFAULT_TTL_SECONDS,
        help="Cache TTL in seconds (default: 86400).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Apply the update using the detected installation source (run only after user confirmation).",
    )
    args = parser.parse_args()

    if args.apply:
        return run_apply()
    return run_check(args)


if __name__ == "__main__":
    sys.exit(main())
