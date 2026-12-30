#!/usr/bin/env python3
"""Create a Modrinth version from an exported .mrpack using the v2 API."""

from __future__ import annotations

import argparse
import json
import os
import secrets
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOADER_KEYS = {"neoforge": "neoforge", "forge": "forge", "fabric": "fabric", "quilt": "quilt"}


def build_multipart(payload: dict, file_path: Path, field_name: str = "file") -> tuple[bytes, str]:
    boundary = f"----mini-aeronautics-{secrets.token_hex(16)}"
    chunks: list[bytes] = []

    def add(text: str) -> None:
        chunks.append(text.encode("utf-8"))

    add(f"--{boundary}\r\n")
    add('Content-Disposition: form-data; name="data"\r\n')
    add("Content-Type: application/json; charset=utf-8\r\n\r\n")
    add(json.dumps(payload, ensure_ascii=False))
    add("\r\n")
    add(f"--{boundary}\r\n")
    add(f'Content-Disposition: form-data; name="{field_name}"; filename="{file_path.name}"\r\n')
    add("Content-Type: application/java-archive\r\n\r\n")
    chunks.append(file_path.read_bytes())
    add(f"\r\n--{boundary}--\r\n")
    return b"".join(chunks), f"multipart/form-data; boundary={boundary}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, required=True, help="exported .mrpack to upload")
    parser.add_argument("--version-number", help="Modrinth version number (default: pack.toml version; must match it)")
    parser.add_argument("--version-type", choices=("release", "beta", "alpha"), default="release")
    parser.add_argument("--project-id", default=os.environ.get("MODRINTH_PROJECT_ID", ""))
    parser.add_argument("--api-base", default="https://api.modrinth.com", help=argparse.SUPPRESS)
    parser.add_argument("--root", type=Path, default=ROOT)
    changelog = parser.add_mutually_exclusive_group(required=True)
    changelog.add_argument("--changelog", help="changelog text")
    changelog.add_argument("--changelog-file", type=Path, help="read changelog from this UTF-8 file")
    parser.add_argument("--dry-run", action="store_true", help="validate and print the JSON payload without uploading")
    args = parser.parse_args()

    with (args.root / "pack.toml").open("rb") as fh:
        pack = tomllib.load(fh)
    version = str(pack["version"])
    version_number = args.version_number or version
    if version_number != version:
        print(f"ERROR: version number {version_number!r} does not match pack.toml version {version!r}", file=sys.stderr)
        return 1

    file_path = args.file.resolve()
    if not file_path.is_file() or file_path.suffix != ".mrpack" or file_path.stat().st_size == 0:
        print(f"ERROR: not a non-empty .mrpack file: {file_path}", file=sys.stderr)
        return 1

    versions = pack.get("versions", {})
    loaders = [LOADER_KEYS[key] for key in versions if key in LOADER_KEYS]
    if len(loaders) != 1 or "minecraft" not in versions:
        print(f"ERROR: cannot derive exactly one supported loader and a Minecraft version from pack.toml: {versions!r}", file=sys.stderr)
        return 1

    text = args.changelog if args.changelog is not None else Path(args.changelog_file).read_text(encoding="utf-8")
    if not text.strip():
        print("ERROR: changelog must not be empty", file=sys.stderr)
        return 1
    if not args.project_id:
        print("ERROR: set MODRINTH_PROJECT_ID or pass --project-id", file=sys.stderr)
        return 1

    payload = {
        "name": f"{pack['name']} {version_number}",
        "version_number": version_number,
        "changelog": text,
        "dependencies": [],
        "game_versions": [versions["minecraft"]],
        "loaders": loaders,
        "version_type": args.version_type,
        "project_id": args.project_id,
        "file_parts": ["file"],
        "primary_file": "file",
        "featured": False,
        "environment": "client_and_server",
    }

    if args.dry_run:
        print(json.dumps({"payload": payload, "file": {"name": file_path.name, "size": file_path.stat().st_size}}, ensure_ascii=False, indent=2))
        return 0

    token = os.environ.get("MODRINTH_TOKEN", "")
    if not token:
        print("ERROR: MODRINTH_TOKEN is not set", file=sys.stderr)
        return 1

    body, content_type = build_multipart(payload, file_path)
    repo = os.environ.get("GITHUB_REPOSITORY")
    user_agent = f"github.com/{repo}" if repo else "mini-aeronautics-packwiz-publisher"
    request = urllib.request.Request(
        f"{args.api_base.rstrip('/')}/v2/version",
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "User-Agent": user_agent,
            "Accept": "application/json",
            "Content-Type": content_type,
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        print(f"ERROR: Modrinth API returned HTTP {exc.code}: {detail}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"ERROR: Modrinth upload failed: {exc}", file=sys.stderr)
        return 1

    print(f"Published Modrinth version {result.get('version_number', version_number)} (id: {result.get('id', 'unknown')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
