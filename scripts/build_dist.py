#!/usr/bin/env python3
"""Refresh the packwiz index and build validated client/server zip and .mrpack exports."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

from pack_names import NamingError, apply_names
from validate_pack import (
    digest,
    load_external_files,
    validate_curseforge_zip,
    validate_mrpack,
    validate_pack,
)

ROOT = Path(__file__).resolve().parent.parent


def run(command: list[str], cwd: Path) -> None:
    print("+ " + " ".join(command), flush=True)
    completed = subprocess.run(command, cwd=cwd)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def write_side_mrpack(source: Path, target: Path, root: Path, side: str) -> None:
    """Copy a universal .mrpack with only the files required by one side."""
    if side not in {"client", "server"}:
        raise ValueError(f"unknown Modrinth .mrpack side: {side!r}")
    expected_paths = {
        path
        for path, mod in load_external_files(root).items()
        if mod.get("side") in {"both", side}
    }
    with zipfile.ZipFile(source) as archive:
        index = json.loads(archive.read("modrinth.index.json").decode("utf-8"))
        files = index.get("files")
        if not isinstance(files, list) or not all(isinstance(entry, dict) for entry in files):
            raise ValueError("universal .mrpack has an invalid files list")
        filtered = [entry for entry in files if entry.get("path") in expected_paths]
        if len(filtered) != len(expected_paths) or {entry["path"] for entry in filtered} != expected_paths:
            raise ValueError(f"universal .mrpack does not cover the expected {side} mod set")
        index["files"] = filtered
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as output:
            output.writestr(
                "modrinth.index.json",
                json.dumps(index, ensure_ascii=False, indent=2).encode("utf-8"),
            )
            for info in archive.infolist():
                if info.is_dir() or info.filename == "modrinth.index.json":
                    continue
                output.writestr(info, archive.read(info.filename))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "dist",
        help="directory for the client/server zips, universal and side-specific .mrpack files and SHA256SUMS.txt",
    )
    args = parser.parse_args()
    output_dir = args.output_dir.resolve()

    if shutil.which("packwiz") is None:
        print("ERROR: packwiz was not found on PATH", file=sys.stderr)
        return 1

    with (ROOT / "pack.toml").open("rb") as fh:
        pack = tomllib.load(fh)
    version = str(pack["version"])

    try:
        name_changes = apply_names(ROOT)
    except NamingError as exc:
        print(f"ERROR: display naming failed: {exc}", file=sys.stderr)
        return 1
    for change in name_changes:
        print(
            f"Applied display filename: {Path(change['path']).name}: "
            f"{change['old']} -> {change['new']}"
        )

    run(["packwiz", "refresh"], ROOT)
    errors = validate_pack(ROOT, version)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    mrpack = output_dir / f"mini-aeronautics-{version}.mrpack"
    client_zip = output_dir / f"mini-aeronautics-{version}-client.zip"
    server_zip = output_dir / f"mini-aeronautics-{version}-server.zip"
    client_mrpack = output_dir / f"mini-aeronautics-{version}-client.mrpack"
    server_mrpack = output_dir / f"mini-aeronautics-{version}-server.mrpack"
    jobs = [
        (
            "client zip",
            client_zip,
            ["packwiz", "curseforge", "export", "-s", "client", "-o", str(client_zip)],
            lambda path: validate_curseforge_zip(path, ROOT, "client"),
        ),
        (
            "server zip",
            server_zip,
            ["packwiz", "curseforge", "export", "-s", "server", "-o", str(server_zip)],
            lambda path: validate_curseforge_zip(path, ROOT, "server"),
        ),
        (
            "Modrinth .mrpack",
            mrpack,
            ["packwiz", "modrinth", "export", "--output", str(mrpack)],
            lambda path: validate_mrpack(path, ROOT),
        ),
    ]

    for label, target, command, validator in jobs:
        target.unlink(missing_ok=True)
        run(command, ROOT)
        errors = validator(target)
        if errors:
            print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
            return 1
        print(f"Built and validated {label}: {target} ({target.stat().st_size} bytes)")

    for side, target in (("client", client_mrpack), ("server", server_mrpack)):
        target.unlink(missing_ok=True)
        try:
            write_side_mrpack(mrpack, target, ROOT, side)
        except (OSError, ValueError, KeyError, zipfile.BadZipFile, json.JSONDecodeError) as exc:
            print(f"ERROR: cannot build {side} .mrpack: {exc}", file=sys.stderr)
            return 1
        errors = validate_mrpack(target, ROOT, side)
        if errors:
            print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
            return 1
        print(f"Built and validated {side} Modrinth .mrpack: {target} ({target.stat().st_size} bytes)")

    # GitHub Release assets. The universal mrpack is the upload payload for Modrinth.
    artifacts = sorted([client_zip, server_zip, client_mrpack, server_mrpack], key=lambda path: path.name)
    checksum_lines = [f"{digest(path, 'sha256')}  {path.name}" for path in artifacts]
    (output_dir / "SHA256SUMS.txt").write_text(
        "\n".join(checksum_lines) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"Wrote {output_dir / 'SHA256SUMS.txt'}")
    for line in checksum_lines:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
