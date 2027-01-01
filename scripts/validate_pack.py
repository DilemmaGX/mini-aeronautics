#!/usr/bin/env python3
"""Validate packwiz metadata and exported client zip, server zip, and .mrpack files."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tomllib
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from pathlib import PurePosixPath
from typing import Any
from urllib.parse import unquote, urlparse

from pack_names import NamingError, expected_filenames

ROOT = Path(__file__).resolve().parent.parent
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
VALID_SIDES = {"both", "client", "server"}

# project id -> (name, expected side)
# Keep this list in sync when intentionally adding, removing, or re-siding a mod.
EXPECTED_MODS = {
    # Content and dependencies
    "oWaK0Q19": ("Create Aeronautics", "both"),
    "T9PomCSv": ("Sable", "both"),
    "LNytGWDc": ("Create", "both"),
    "R2OftAxM": ("Farmer's Delight", "both"),
    "TyCTlI4b": ("Sophisticated Backpacks", "both"),
    "nmoqTijg": ("Sophisticated Core", "both"),
    "VTnHoofC": ("Liteminer", "both"),
    "vjGZJDu5": ("Amber", "both"),
    "pp7kIrlM": ("Konfig", "both"),
    "lhGA9TYQ": ("Architectury API", "client"),
    "9s6osm5g": ("Cloth Config API", "client"),
    "ordsPcFz": ("Kotlin for Forge", "client"),
    # Rendering and client-side optimization
    "AANobbMI": ("Sodium", "client"),
    "YL57xq9U": ("Iris Shaders", "client"),
    "owQyCHo4": ("Iris Veil Compat", "client"),
    "ndHYMY2K": ("Iris & Oculus Flywheel Compat", "client"),
    "5ZwdcRci": ("ImmediatelyFast", "client"),
    "NNAgCjsB": ("Entity Culling", "client"),
    "LQ3K71Q1": ("Dynamic FPS", "client"),
    "RLzHAoZe": ("Resourcify", "client"),
    "PtjYWJkn": ("Sodium Extra", "client"),
    # Shared / dedicated-server optimization and gameplay
    "uXXizFIs": ("FerriteCore", "both"),
    "nmDcB62a": ("ModernFix", "both"),
    "Wnxd13zP": ("Clumps", "server"),
    "r0v8vy1s": ("Alternate Current", "server"),
    "KuNKN7d2": ("Noisium", "server"),
    "2eT495vq": ("Saturn", "both"),
    "c7m1mi73": ("Packet Fixer", "both"),
    "JkxWVYwU": ("Krypton Reno", "both"),
    "gvQqBUqZ": ("Lithium", "both"),
    "EsAfCjCV": ("AppleSkin", "both"),
    "qQyHxfxd": ("No Chat Reports", "both"),
    # Client HUD, maps, recipe viewing, and appearance
    "nvQzSEkH": ("Jade", "both"),
    "xuDOzCLy": ("Jade Addons", "both"),
    "jCrJ4iGH": ("Jade Sable Compat", "client"),
    "nfn13YXA": ("REI", "client"),
    "7wEDGkiK": ("REI Create Integration Fix", "both"),
    "tLuRLqpa": ("Advancements Reloaded", "client"),
    "Bh37bMuy": ("Reese's Sodium Options", "client"),
    "zV5r3pPn": ("3D Skin Layers", "client"),
    "idMHQ4n2": ("CustomSkinLoader", "client"),
    "QdG47OkI": ("Model Gap Fix", "client"),
    "Si9Uim4y": ("Detail Armor Bar Reconstructed", "client"),
    "1bokaNcj": ("Xaero's Minimap", "both"),
    "NcUtCpym": ("Xaero's World Map", "both"),
    "ZcR9weSm": ("Dynamic Crosshair", "client"),
    "O7RBXm3n": ("Inventory Profiles Next", "client"),
    "onSQdWhM": ("libIPN", "client"),
    "iAiqcykM": ("Just Zoom", "client"),
    "J81TRJWm": ("Konkrete", "client"),
    # Communication, moderation, and permissions
    "9eGKb6K1": ("Simple Voice Chat", "both"),
    "Vebnzrzj": ("LuckPerms", "server"),
    "qpPoAL6m": ("Trade Cycling", "both"),
}

# project id -> (name, expected side)
EXPECTED_RESOURCEPACKS = {
    "yfDziwn1": ("Translations for Sodium", "client"),
}


def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_toml(path: Path) -> dict[str, Any]:
    with path.open("rb") as fh:
        return tomllib.load(fh)


def load_mods(root: Path) -> dict[str, dict[str, Any]]:
    """Return metadata keyed by Modrinth project id."""
    mods: dict[str, dict[str, Any]] = {}
    for path in sorted((root / "mods").glob("*.pw.toml")):
        data = load_toml(path)
        data["_path"] = path
        project_id = data.get("update", {}).get("modrinth", {}).get("mod-id")
        if project_id:
            mods[project_id] = data
    return mods


def load_resourcepacks(root: Path) -> dict[str, dict[str, Any]]:
    """Return resource pack metadata keyed by Modrinth project id."""
    packs: dict[str, dict[str, Any]] = {}
    for path in sorted((root / "resourcepacks").glob("*.pw.toml")):
        data = load_toml(path)
        data["_path"] = path
        project_id = data.get("update", {}).get("modrinth", {}).get("mod-id")
        if project_id:
            packs[project_id] = data
    return packs


def load_external_files(root: Path) -> dict[str, dict[str, Any]]:
    """Return packaged metadata keyed by its path inside the game directory."""
    files: dict[str, dict[str, Any]] = {}
    for folder, entries in (
        ("mods", load_mods(root)),
        ("resourcepacks", load_resourcepacks(root)),
    ):
        for data in entries.values():
            files[f"{folder}/{data['filename']}"] = data
    return files


def _selected_for_side(entry_side: str, side: str) -> bool:
    """Return whether an external file belongs in a universal or side-filtered export."""
    return side == "both" or entry_side in {"both", side}


class _ModlistParser(HTMLParser):
    """Collect the display names from packwiz's generated modlist.html."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.items: list[str] = []
        self._current: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "li":
            self._current = []

    def handle_data(self, data: str) -> None:
        if self._current is not None:
            self._current.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "li" and self._current is not None:
            self.items.append("".join(self._current).strip())
            self._current = None


def validate_pack(root: Path, expect_version: str | None = None) -> list[str]:
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    pack_path = root / "pack.toml"
    if not pack_path.is_file():
        return ["pack.toml not found"]
    pack = load_toml(pack_path)

    check(pack.get("name") == "mini-aeronautics", "pack.toml name must be 'mini-aeronautics'")
    version = str(pack.get("version", ""))
    check(bool(VERSION_RE.fullmatch(version)), f"pack.toml version is not SemVer: {version!r}")
    if expect_version is not None:
        check(version == expect_version, f"pack version {version!r} does not match expected {expect_version!r}")
    check(str(pack.get("pack-format", "")).startswith("packwiz:"), "pack-format must be a packwiz format")

    versions = pack.get("versions", {})
    check(versions.get("minecraft") == "1.21.1", "minecraft must be 1.21.1")
    check(bool(versions.get("neoforge")), "neoforge version must be set")
    unexpected_loaders = set(versions) - {"minecraft", "neoforge"}
    check(not unexpected_loaders, f"unexpected extra loaders/versions: {sorted(unexpected_loaders)}")

    index_path = root / pack.get("index", {}).get("file", "index.toml")
    if not index_path.is_file():
        errors.append("index.toml not found")
        return errors
    index_hash = pack.get("index", {}).get("hash", "")
    check(str(pack.get("index", {}).get("hash-format", "")).lower() == "sha256", "index hash-format must be sha256")
    check(digest(index_path, "sha256") == index_hash, "index.toml is stale; run 'packwiz refresh'")

    index = load_toml(index_path)
    index_entries = index.get("files", [])
    index_by_file = {entry["file"]: entry for entry in index_entries}
    mod_paths = sorted((root / "mods").glob("*.pw.toml"))
    pack_paths = sorted((root / "resourcepacks").glob("*.pw.toml"))
    meta_paths = mod_paths + pack_paths
    if not mod_paths:
        errors.append("no mod metadata found in mods/")
    try:
        display_names = expected_filenames(root)
    except NamingError as exc:
        errors.append(f"pack display naming: {exc}")
        display_names = {}

    seen_projects: set[str] = set()
    for path in mod_paths:
        rel = path.relative_to(root).as_posix()
        entry = index_by_file.get(rel)
        if entry is None:
            errors.append(f"{rel}: missing from index.toml")
            continue
        check(entry.get("metafile") is True, f"{rel}: index entry must be marked metafile")
        check(entry.get("hash-format", index.get("hash-format", "")).lower() == "sha256", f"{rel}: index hash-format must be sha256")
        check(entry.get("hash") == digest(path, "sha256"), f"{rel}: index hash is stale; run 'packwiz refresh'")

        data = load_toml(path)
        name = data.get("name")
        filename = str(data.get("filename", ""))
        side = data.get("side")
        download = data.get("download", {})
        update = data.get("update", {}).get("modrinth", {})
        project_id = str(update.get("mod-id", ""))
        pinned_version = str(update.get("version", ""))

        check(bool(name), f"{rel}: missing name")
        check(bool(filename) and Path(filename).name == filename, f"{rel}: invalid filename {filename!r}")
        check(side in VALID_SIDES, f"{rel}: invalid side {side!r}")
        check(bool(project_id) and bool(pinned_version), f"{rel}: must pin update.modrinth mod-id and version")
        if project_id:
            check(project_id not in seen_projects, f"{rel}: duplicate Modrinth project {project_id}")
            seen_projects.add(project_id)
        expected_name = display_names.get(project_id)
        if expected_name is not None:
            check(
                filename == expected_name,
                f"{rel}: JAR filename must follow the display naming table: expected "
                f"{expected_name!r}, got {filename!r}; run 'python scripts/pack_names.py'",
            )

        url = str(download.get("url", ""))
        parsed = urlparse(url)
        parts = [unquote(part) for part in parsed.path.split("/") if part]
        check(parsed.scheme == "https" and parsed.netloc == "cdn.modrinth.com", f"{rel}: download URL must be on cdn.modrinth.com")
        check(
            len(parts) == 5
            and parts[:2] == ["data", project_id]
            and parts[2] == "versions"
            and parts[3] == pinned_version
            and parts[4].lower().endswith(".jar"),
            f"{rel}: download URL does not match its Modrinth project/version or is not a JAR",
        )
        hash_format = str(download.get("hash-format", "")).lower()
        check(hash_format == "sha512", f"{rel}: download hash-format should be sha512")
        check(bool(re.fullmatch(r"[0-9a-f]{128}", str(download.get("hash", "")))), f"{rel}: download sha512 hash is invalid")

    for path in pack_paths:
        rel = path.relative_to(root).as_posix()
        entry = index_by_file.get(rel)
        if entry is None:
            errors.append(f"{rel}: missing from index.toml")
            continue
        check(entry.get("metafile") is True, f"{rel}: index entry must be marked metafile")
        check(entry.get("hash-format", index.get("hash-format", "")).lower() == "sha256", f"{rel}: index hash-format must be sha256")
        check(entry.get("hash") == digest(path, "sha256"), f"{rel}: index hash is stale; run 'packwiz refresh'")

        data = load_toml(path)
        name = data.get("name")
        filename = str(data.get("filename", ""))
        side = data.get("side")
        download = data.get("download", {})
        update = data.get("update", {}).get("modrinth", {})
        project_id = str(update.get("mod-id", ""))
        pinned_version = str(update.get("version", ""))

        check(bool(name), f"{rel}: missing name")
        check(
            bool(filename)
            and Path(filename).name == filename
            and filename.lower().endswith(".zip"),
            f"{rel}: invalid resource pack filename {filename!r}",
        )
        check(side in VALID_SIDES, f"{rel}: invalid side {side!r}")
        check(bool(project_id) and bool(pinned_version), f"{rel}: must pin update.modrinth mod-id and version")
        if project_id:
            check(project_id not in seen_projects, f"{rel}: duplicate Modrinth project {project_id}")
            seen_projects.add(project_id)

        url = str(download.get("url", ""))
        parsed = urlparse(url)
        parts = [unquote(part) for part in parsed.path.split("/") if part]
        check(parsed.scheme == "https" and parsed.netloc == "cdn.modrinth.com", f"{rel}: download URL must be on cdn.modrinth.com")
        check(
            len(parts) == 5
            and parts[:2] == ["data", project_id]
            and parts[2] == "versions"
            and parts[3] == pinned_version
            and parts[4].lower().endswith(".zip")
            and parts[4] == filename,
            f"{rel}: download URL does not match its Modrinth project/version or resource pack filename",
        )
        check(str(download.get("hash-format", "")).lower() == "sha512", f"{rel}: download hash-format should be sha512")
        check(bool(re.fullmatch(r"[0-9a-f]{128}", str(download.get("hash", "")))), f"{rel}: download sha512 hash is invalid")

    for project_id, (name, expected_side) in EXPECTED_MODS.items():
        data = next((load_toml(path) for path in meta_paths if load_toml(path).get("update", {}).get("modrinth", {}).get("mod-id") == project_id), None)
        if data is None:
            errors.append(f"required mod missing: {name} ({project_id})")
            continue
        check(data.get("side") == expected_side, f"{data.get('name', name)}: expected side={expected_side}, got {data.get('side')!r}")

    loaded_resourcepacks = load_resourcepacks(root)
    for project_id, (name, expected_side) in EXPECTED_RESOURCEPACKS.items():
        data = loaded_resourcepacks.get(project_id)
        if data is None:
            errors.append(f"required resource pack missing: {name} ({project_id})")
            continue
        check(data.get("side") == expected_side, f"{data.get('name', name)}: expected side={expected_side}, got {data.get('side')!r}")

    orphan_entries = [entry["file"] for entry in index_entries if entry.get("metafile") and entry["file"] not in {p.relative_to(root).as_posix() for p in meta_paths}]
    check(not orphan_entries, f"index.toml lists missing metafiles: {orphan_entries}")
    return errors


def validate_mrpack(mrpack_path: Path, root: Path, side: str = "both") -> list[str]:
    """Validate a Modrinth .mrpack, optionally limited to one pack side."""
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    if side not in {"both", "client", "server"}:
        return [f"unknown .mrpack side: {side!r}"]
    if not mrpack_path.is_file():
        return [f".mrpack not found: {mrpack_path}"]

    pack = load_toml(root / "pack.toml")
    expected_files: dict[str, dict[str, Any]] = {}
    for folder, entries in (
        ("mods", load_mods(root)),
        ("resourcepacks", load_resourcepacks(root)),
    ):
        for mod in entries.values():
            if _selected_for_side(str(mod.get("side", "")), side):
                expected_files[f"{folder}/{mod['filename']}"] = mod
    scope = "mrpack" if side == "both" else f"{side} mrpack"
    try:
        with zipfile.ZipFile(mrpack_path) as archive:
            bad_member = archive.testzip()
            check(bad_member is None, f"{scope} has a corrupt member: {bad_member}")
            names = archive.namelist()
            if "modrinth.index.json" not in names:
                return errors + [f"{scope} has no modrinth.index.json"]
            index = json.loads(archive.read("modrinth.index.json").decode("utf-8"))
    except (zipfile.BadZipFile, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return errors + [f"cannot read {scope}: {exc}"]

    check(index.get("formatVersion") == 1, f"{scope} formatVersion must be 1")
    check(index.get("game") == "minecraft", f"{scope} game must be 'minecraft'")
    check(index.get("name") == pack.get("name"), f"{scope} name does not match pack.toml")
    check(index.get("versionId") == pack.get("version"), f"{scope} versionId does not match pack.toml")
    expected_deps = {"minecraft": pack["versions"]["minecraft"], "neoforge": pack["versions"]["neoforge"]}
    check(index.get("dependencies") == expected_deps, f"{scope} dependencies mismatch: {index.get('dependencies')!r}")

    files = index.get("files")
    if not isinstance(files, list):
        return errors + [f"{scope} files must be a list"]
    unexpected_members = sorted(
        name for name in names
        if not name.endswith("/") and name != "modrinth.index.json"
    )
    check(
        not unexpected_members,
        f"{scope} contains unexpected embedded files (check .packwizignore): {unexpected_members}",
    )
    by_path = {entry.get("path"): entry for entry in files if isinstance(entry, dict)}
    check(len(by_path) == len(files), f"{scope} contains duplicate or invalid file entries")
    check(
        len(files) == len(expected_files),
        f"{scope} has {len(files)} external files, expected {len(expected_files)} for side={side}",
    )

    expected_paths = set(expected_files)
    for rel, mod in expected_files.items():
        entry = by_path.get(rel)
        if entry is None:
            errors.append(f"{scope} missing {rel}")
            continue
        download = mod["download"]
        check(entry.get("downloads") == [download["url"]], f"{scope} {rel}: unexpected download URL list")
        hashes = entry.get("hashes", {})
        check(hashes.get("sha512") == download["hash"], f"{scope} {rel}: sha512 does not match pinned metadata")
        check(hashes.get("sha1", "") and re.fullmatch(r"[0-9a-f]{40}", hashes.get("sha1", "")) is not None, f"{scope} {rel}: missing/invalid sha1 hash")
        mod_side = mod["side"]
        expected_env = {
            "client": "unsupported" if mod_side == "server" else "required",
            "server": "unsupported" if mod_side == "client" else "required",
        }
        check(entry.get("env") == expected_env, f"{scope} {rel}: env {entry.get('env')!r} does not match side={mod_side!r}")

    check(set(by_path) == expected_paths, f"{scope} has unexpected or missing paths: {sorted(set(by_path) ^ expected_paths)}")
    return errors


def validate_curseforge_zip(zip_path: Path, root: Path, side: str) -> list[str]:
    """Validate a side-filtered packwiz CurseForge-format export with bundled mods."""
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    if side not in {"client", "server"}:
        return [f"unknown CurseForge export side: {side!r}"]
    if not zip_path.is_file():
        return [f"{side} zip not found: {zip_path}"]

    pack = load_toml(root / "pack.toml")
    expected_entries: dict[str, dict[str, Any]] = {}
    for folder, entries in (
        ("mods", load_mods(root)),
        ("resourcepacks", load_resourcepacks(root)),
    ):
        for mod in entries.values():
            if mod.get("side") in {"both", side}:
                expected_entries[f"overrides/{folder}/{mod['filename']}"] = mod
    expected_manifest = {
        "author": str(pack.get("author", "")),
        "files": [],
        "manifestType": "minecraftModpack",
        "manifestVersion": 1,
        "minecraft": {
            "modLoaders": [{"id": f"neoforge-{pack['versions']['neoforge']}", "primary": True}],
            "version": pack["versions"]["minecraft"],
        },
        "name": pack["name"],
        "overrides": "overrides",
        "projectID": 0,
        "version": str(pack["version"]),
    }

    try:
        with zipfile.ZipFile(zip_path) as archive:
            bad_member = archive.testzip()
            check(bad_member is None, f"{side} zip has a corrupt member: {bad_member}")
            names = archive.namelist()
            check(len(names) == len(set(names)), f"{side} zip contains duplicate archive entries")
            for name in names:
                path = PurePosixPath(name)
                if (
                    not name
                    or name.startswith("/")
                    or "\\" in name
                    or ".." in path.parts
                    or (path.parts and ":" in path.parts[0])
                ):
                    check(False, f"{side} zip contains an unsafe path: {name!r}")
            file_members = {name for name in names if not name.endswith("/")}
            required_members = {"manifest.json", "modlist.html"}
            if not required_members.issubset(file_members):
                return errors + [f"{side} zip is missing required entries: {sorted(required_members - file_members)}"]
            manifest = json.loads(archive.read("manifest.json").decode("utf-8"))
            modlist_html = archive.read("modlist.html").decode("utf-8")
            actual_hashes: dict[str, str] = {}
            for path in expected_entries:
                if path not in file_members:
                    continue
                h = hashlib.sha512()
                with archive.open(path) as member:
                    for chunk in iter(lambda: member.read(1024 * 1024), b""):
                        h.update(chunk)
                actual_hashes[path] = h.hexdigest()
    except (zipfile.BadZipFile, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return errors + [f"cannot read {side} zip: {exc}"]

    check(manifest == expected_manifest, f"{side} zip: manifest.json mismatch: {manifest!r}")

    expected_files = required_members | set(expected_entries)
    missing = sorted(expected_files - file_members)
    unexpected = sorted(file_members - expected_files)
    check(not missing, f"{side} zip is missing bundles: {missing}")
    check(not unexpected, f"{side} zip contains unexpected embedded files (check .packwizignore / overrides): {unexpected}")

    for path, mod in expected_entries.items():
        if path in actual_hashes:
            check(
                actual_hashes[path] == mod["download"]["hash"],
                f"{side} zip {path}: sha512 does not match pinned metadata",
            )

    try:
        parser = _ModlistParser()
        parser.feed(modlist_html)
        parser.close()
    except Exception as exc:  # HTMLParser can raise on malformed HTML
        errors.append(f"cannot read {side} zip modlist.html: {exc}")
    else:
        expected_names = sorted(str(mod["name"]) for mod in expected_entries.values())
        check(
            sorted(parser.items) == expected_names,
            f"{side} zip modlist.html names do not match the expected side-filtered mods and resource packs",
        )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (default: parent of scripts/)")
    parser.add_argument("--mrpack", type=Path, help="also validate an exported universal .mrpack")
    parser.add_argument("--client-mrpack", type=Path, help="also validate an exported client-only .mrpack")
    parser.add_argument("--server-mrpack", type=Path, help="also validate an exported server-only .mrpack")
    parser.add_argument("--client-zip", type=Path, help="also validate an exported client CurseForge-format zip")
    parser.add_argument("--server-zip", type=Path, help="also validate an exported server CurseForge-format zip")
    parser.add_argument("--expect-version", help="require pack.toml version to equal this value")
    args = parser.parse_args()
    root = args.root.resolve()

    errors = validate_pack(root, args.expect_version)
    mrpack_exports = [
        ("both", args.mrpack),
        ("client", args.client_mrpack),
        ("server", args.server_mrpack),
    ]
    for side, path in mrpack_exports:
        if path:
            errors.extend(validate_mrpack(path.resolve(), root, side))
    if args.client_zip:
        errors.extend(validate_curseforge_zip(args.client_zip.resolve(), root, "client"))
    if args.server_zip:
        errors.extend(validate_curseforge_zip(args.server_zip.resolve(), root, "server"))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    pack = load_toml(root / "pack.toml")
    mods = load_mods(root)
    resourcepacks = load_resourcepacks(root)
    print(
        f"OK: {pack['name']} {pack['version']} - Minecraft {pack['versions']['minecraft']}, "
        f"NeoForge {pack['versions']['neoforge']}, {len(mods)} Modrinth mods and "
        f"{len(resourcepacks)} resource packs pinned"
    )
    if args.mrpack:
        print(f"OK: {args.mrpack} - manifest, hashes and client/server environments verified")
    if args.client_mrpack:
        print(f"OK: {args.client_mrpack} - client-filtered manifest, hashes and environments verified")
    if args.server_mrpack:
        print(f"OK: {args.server_mrpack} - server-filtered manifest, hashes and environments verified")
    if args.client_zip:
        print(f"OK: {args.client_zip} - client manifest, side-filtered mod jars, hashes and modlist verified")
    if args.server_zip:
        print(f"OK: {args.server_zip} - server manifest, side-filtered mod jars, hashes and modlist verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
