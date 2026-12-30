#!/usr/bin/env python3
"""Apply the pack's display naming convention to packed Modrinth JARs.

packwiz stores the local JAR name in each ``mods/*.pw.toml``'s ``filename``.
The download URL keeps pointing at Modrinth's original filename. Running
``packwiz modrinth update`` resets ``filename`` to the upstream name, so this
module is also called by ``build_dist.py`` before every build.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tomllib
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
NAMES_PATH = SCRIPT_DIR / "mod_names.toml"
VERSIONS_PATH = SCRIPT_DIR / "mod_versions.json"
MODRINTH_VERSIONS_URL = "https://api.modrinth.com/v2/versions"
USER_AGENT = "mini-aeronautics-pack-naming/1.0"

LOADER_AND_CHANNEL_TOKENS = {
    "neoforge",
    "forge",
    "fabric",
    "quilt",
    "minecraft",
    "release",
}
ILLEGAL_FILENAME_CHARS = set('<>:"/\\|?*')


class NamingError(RuntimeError):
    """The naming table, version cache, or metadata cannot be reconciled."""


def _load_toml(path: Path) -> dict[str, Any]:
    try:
        with path.open("rb") as handle:
            return tomllib.load(handle)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise NamingError(f"cannot read {path}: {exc}") from exc


def _safe_label(value: Any, field: str, project_id: str) -> str:
    if not isinstance(value, str):
        raise NamingError(f"{project_id}: {field} must be a string")
    label = value.strip()
    if not label:
        raise NamingError(f"{project_id}: {field} must not be empty")
    if any(ch in ILLEGAL_FILENAME_CHARS or ord(ch) < 32 for ch in label):
        raise NamingError(f"{project_id}: {field} contains an unsafe filename character: {value!r}")
    if label.endswith(".") or label.endswith(" "):
        raise NamingError(f"{project_id}: {field} must not end with a dot or space")
    return label


def load_naming_table(path: Path = NAMES_PATH) -> dict[str, dict[str, str]]:
    """Return validated naming entries keyed by Modrinth project ID."""
    data = _load_toml(path)
    raw_entries = data.get("mod")
    if not isinstance(raw_entries, list) or not raw_entries:
        raise NamingError(f"{path}: expected a non-empty [[mod]] table array")

    entries: dict[str, dict[str, str]] = {}
    for raw in raw_entries:
        if not isinstance(raw, dict):
            raise NamingError(f"{path}: every [[mod]] entry must be a table")
        project_id = raw.get("project_id")
        if not isinstance(project_id, str) or not re.fullmatch(r"[A-Za-z0-9]+", project_id):
            raise NamingError(f"{path}: invalid project_id {project_id!r}")
        if project_id in entries:
            raise NamingError(f"{path}: duplicate project_id {project_id}")
        unknown = sorted(set(raw) - {"project_id", "purpose", "en", "version_override"})
        if unknown:
            raise NamingError(
                f"{path}: unsupported field(s) for {project_id}: {', '.join(unknown)}"
            )
        purpose = _safe_label(raw.get("purpose"), "purpose", project_id)
        if not 2 <= len(purpose) <= 4:
            raise NamingError(f"{project_id}: purpose must be 2-4 characters, got {purpose!r}")
        entry = {
            "purpose": purpose,
            "en": _safe_label(raw.get("en"), "en", project_id),
        }
        if raw.get("version_override") is not None:
            entry["version_override"] = _safe_label(
                raw["version_override"], "version_override", project_id
            )
        entries[project_id] = entry
    return entries


def _mc_aliases(mc_version: str) -> set[str]:
    aliases = {mc_version.lower(), f"mc{mc_version}".lower()}
    parts = mc_version.split(".")
    if len(parts) >= 2:
        short = ".".join(parts[:2])
        aliases.update({short.lower(), f"mc{short}".lower()})
    return aliases


def _is_qualifier(token: str, mc_aliases: set[str]) -> bool:
    low = token.lower()
    return low in LOADER_AND_CHANNEL_TOKENS or low in mc_aliases


def _is_qualifier_part(text: str, mc_aliases: set[str]) -> bool:
    tokens = [token for token in text.split("-") if token]
    return bool(tokens) and all(_is_qualifier(token, mc_aliases) for token in tokens)


def display_version(version_number: str, mc_version: str) -> str:
    """Turn a Modrinth version number into a compact filename-safe version.

    Examples: ``1.21.1-0.15.4-neoforge`` -> ``0.15.4``;
    ``1.3.3+mc1.21.1`` -> ``1.3.3``; ``1.8.14-beta.1+1.21.1-neoforge`` ->
    ``1.8.14-beta.1``. Use ``version_override`` in the naming table when an
    upstream scheme does not fit this heuristic.
    """
    raw = version_number.strip()
    if not raw:
        raise NamingError("Modrinth returned an empty version_number")
    mc_aliases = _mc_aliases(mc_version)
    version = raw
    if "+" in version:
        left, right = version.split("+", 1)
        if _is_qualifier_part(right, mc_aliases):
            version = left
        elif _is_qualifier_part(left, mc_aliases):
            version = right
        else:
            version = left
    tokens = version.split("-")
    while tokens and _is_qualifier(tokens[0], mc_aliases):
        tokens.pop(0)
    while tokens and _is_qualifier(tokens[-1], mc_aliases):
        tokens.pop()
    version = "-".join(tokens)
    version = re.sub(r"^[vV](?=\d)", "", version)
    version = re.sub(r"\s+", "-", version)
    if not version or any(ch in ILLEGAL_FILENAME_CHARS or ord(ch) < 32 for ch in version):
        raise NamingError(
            f"cannot derive a safe display version from {version_number!r}; "
            "set version_override in scripts/mod_names.toml"
        )
    return version


def _load_cache(path: Path = VERSIONS_PATH) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise NamingError(f"cannot read {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise NamingError(f"{path}: expected a JSON object keyed by Modrinth version ID")
    return data


def _write_text_atomic(path: Path, content: str) -> None:
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(content, encoding="utf-8", newline="\n")
    os.replace(temp, path)


def _load_pinned_mods(root: Path) -> list[dict[str, Any]]:
    mods: list[dict[str, Any]] = []
    seen_projects: set[str] = set()
    for path in sorted((root / "mods").glob("*.pw.toml")):
        data = _load_toml(path)
        update = data.get("update", {}).get("modrinth", {})
        project_id = update.get("mod-id")
        version_id = update.get("version")
        filename = data.get("filename")
        if not isinstance(project_id, str) or not isinstance(version_id, str):
            raise NamingError(f"{path}: missing update.modrinth mod-id/version")
        if project_id in seen_projects:
            raise NamingError(f"{path}: duplicate Modrinth project {project_id}")
        seen_projects.add(project_id)
        mods.append(
            {
                "path": path,
                "project_id": project_id,
                "version_id": version_id,
                "filename": filename if isinstance(filename, str) else "",
            }
        )
    if not mods:
        raise NamingError(f"no mod metadata found in {root / 'mods'}")
    return mods


def _mc_version(root: Path) -> str:
    pack = _load_toml(root / "pack.toml")
    return str(pack.get("versions", {}).get("minecraft", "1.21.1"))


def _reconcile_projects(
    mods: list[dict[str, Any]], entries: dict[str, dict[str, str]]
) -> None:
    metadata_ids = {mod["project_id"] for mod in mods}
    table_ids = set(entries)
    unmanaged = sorted(metadata_ids - table_ids)
    stale = sorted(table_ids - metadata_ids)
    if unmanaged:
        raise NamingError(
            "mods missing from scripts/mod_names.toml: " + ", ".join(unmanaged)
        )
    if stale:
        raise NamingError(
            "scripts/mod_names.toml lists projects not present under mods/: "
            + ", ".join(stale)
        )


def _fetch_versions(version_ids: list[str]) -> list[dict[str, Any]]:
    ids = sorted(set(version_ids))
    query = urllib.parse.quote(json.dumps(ids, separators=(",", ":")), safe="")
    request = urllib.request.Request(
        f"{MODRINTH_VERSIONS_URL}?ids={query}",
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            versions = json.load(response)
    except Exception as exc:  # urllib raises several exception types
        raise NamingError(
            "could not fetch Modrinth version metadata for "
            f"{len(ids)} new version ID(s): {exc}"
        ) from exc
    if not isinstance(versions, list):
        raise NamingError("Modrinth version API returned an unexpected payload")
    return versions


def _resolve_version_cache(
    root: Path,
    mods: list[dict[str, Any]],
    entries: dict[str, dict[str, str]],
    *,
    allow_fetch: bool,
) -> tuple[dict[str, dict[str, str]], bool]:
    """Return the refreshed cache and whether it changed."""
    cache = _load_cache()
    mc_version = _mc_version(root)
    changed = False
    missing: dict[str, list[dict[str, Any]]] = {}

    for mod in mods:
        entry = entries[mod["project_id"]]
        if "version_override" in entry:
            continue
        record = cache.get(mod["version_id"])
        if (
            isinstance(record, dict)
            and record.get("project_id") == mod["project_id"]
            and isinstance(record.get("version"), str)
            and record.get("version")
        ):
            continue
        # Cached data for another project or an incomplete record is refreshed too.
        missing.setdefault(mod["version_id"], []).append(mod)

    if missing:
        if not allow_fetch:
            raise NamingError(
                "scripts/mod_versions.json is missing version metadata for "
                + ", ".join(sorted(missing))
                + "; run 'python scripts/pack_names.py' once with network access"
            )
        for version in _fetch_versions(list(missing)):
            version_id = version.get("id")
            if version_id not in missing:
                continue
            project_id = version.get("project_id")
            version_number = version.get("version_number")
            if not isinstance(project_id, str) or not isinstance(version_number, str):
                raise NamingError(f"Modrinth returned incomplete metadata for version {version_id}")
            expected_projects = {mod["project_id"] for mod in missing[version_id]}
            if project_id not in expected_projects:
                raise NamingError(
                    f"version {version_id} belongs to Modrinth project {project_id}, "
                    f"not {sorted(expected_projects)}"
                )
            try:
                normalized = display_version(version_number, mc_version)
            except NamingError as exc:
                raise NamingError(f"{project_id} ({version_id}): {exc}") from exc
            cache[version_id] = {
                "project_id": project_id,
                "version_number": version_number,
                "version": normalized,
            }
            changed = True
        still_missing = sorted(set(missing) - set(cache))
        if still_missing:
            raise NamingError(
                "Modrinth did not return metadata for version IDs: " + ", ".join(still_missing)
            )

    return cache, changed


def _expected_versions(
    root: Path,
    *,
    allow_fetch: bool,
    allow_cache_write: bool,
) -> tuple[dict[str, dict[str, str]], bool]:
    entries = load_naming_table()
    mods = _load_pinned_mods(root)
    _reconcile_projects(mods, entries)
    old_cache = _load_cache()
    cache, changed = _resolve_version_cache(
        root, mods, entries, allow_fetch=allow_fetch
    )
    if changed and allow_cache_write:
        _write_text_atomic(
            VERSIONS_PATH,
            json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        )
    versions: dict[str, str] = {}
    for mod in mods:
        project_id = mod["project_id"]
        entry = entries[project_id]
        if "version_override" in entry:
            versions[project_id] = entry["version_override"]
            continue
        record = cache.get(mod["version_id"])
        if record is None:
            raise NamingError(
                f"no cached version metadata for {project_id} ({mod['version_id']}); "
                "run 'python scripts/pack_names.py' with network access"
            )
        versions[project_id] = record["version"]
    return versions, (changed or cache != old_cache)


def expected_filenames(root: Path = ROOT) -> dict[str, str]:
    """Return project ID -> display filename without network access or writes."""
    entries = load_naming_table()
    mods = _load_pinned_mods(root)
    _reconcile_projects(mods, entries)
    try:
        versions, _ = _expected_versions(root, allow_fetch=False, allow_cache_write=False)
    except NamingError:
        raise
    result: dict[str, str] = {}
    for mod in sorted(mods, key=lambda item: item["path"].name):
        project_id = mod["project_id"]
        entry = entries[project_id]
        result[project_id] = (
            f"[{entry['purpose']}]{entry['en']}-{versions[project_id]}.jar"
        )
    return result


def apply_names(
    root: Path = ROOT,
    *,
    check: bool = False,
    allow_fetch: bool = True,
) -> list[dict[str, str]]:
    """Rename metadata filename fields to the display convention.

    Returns the list of changes (old filename -> new filename). With
    ``check=True`` nothing is written and an error is raised if anything is
    out of date.
    """
    entries = load_naming_table()
    mods = _load_pinned_mods(root)
    _reconcile_projects(mods, entries)
    versions, cache_changed = _expected_versions(
        root, allow_fetch=allow_fetch, allow_cache_write=not check
    )

    planned: list[tuple[dict[str, Any], str, str]] = []
    used_names: dict[str, str] = {}
    for mod in mods:
        project_id = mod["project_id"]
        entry = entries[project_id]
        new_name = (
            f"[{entry['purpose']}]{entry['en']}-{versions[project_id]}.jar"
        )
        if len(new_name) > 240:
            raise NamingError(f"{project_id}: display filename is too long: {new_name!r}")
        if new_name in used_names:
            raise NamingError(
                f"duplicate display filename {new_name!r} for {used_names[new_name]} and {project_id}"
            )
        used_names[new_name] = project_id
        if mod["filename"] != new_name:
            planned.append((mod, mod["filename"], new_name))

    if check and (planned or cache_changed):
        details = []
        if planned:
            details.extend(f"{mod['path'].name}: {old!r} -> {new!r}" for mod, old, new in planned)
        if cache_changed:
            details.append("scripts/mod_versions.json is not up to date")
        raise NamingError(
            "packaged JAR names/version cache are not up to date; run "
            "'python scripts/pack_names.py': " + "; ".join(details)
        )

    if not check:
        for mod, _old, new_name in planned:
            text = mod["path"].read_text(encoding="utf-8")
            pattern = re.compile(r'(?m)^filename = "[^"\n]*"$')
            replacement = "filename = " + json.dumps(new_name, ensure_ascii=False)
            updated, count = pattern.subn(lambda _match: replacement, text)
            if count != 1:
                raise NamingError(
                    f"{mod['path']}: expected exactly one simple filename line, found {count}"
                )
            _write_text_atomic(mod["path"], updated)

    return [
        {"path": str(mod["path"]), "old": old, "new": new}
        for mod, old, new in planned
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root")
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify names without writing; exit non-zero if changes are needed",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="never contact Modrinth; fail if a pinned version is not cached",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        changes = apply_names(root, check=args.check, allow_fetch=not args.offline)
    except NamingError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for change in changes:
        print(f"renamed: {Path(change['path']).name}: {change['old']} -> {change['new']}")
    if args.check:
        print(f"OK: {len(expected_filenames(root))} JAR filenames and version cache are current")
    else:
        print(f"OK: applied display names to {len(expected_filenames(root))} mods")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
