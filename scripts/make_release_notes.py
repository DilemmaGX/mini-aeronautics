#!/usr/bin/env python3
"""Generate Markdown release notes from git commits since the previous tag."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], check=check, text=True, capture_output=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="tag/ref to describe (for example v0.1.0)")
    parser.add_argument("--output", type=Path, help="write Markdown here instead of stdout")
    args = parser.parse_args()

    previous = git("describe", "--tags", "--abbrev=0", f"{args.tag}^", check=False)
    revisions = f"{previous.stdout.strip()}..{args.tag}" if previous.returncode == 0 and previous.stdout.strip() else args.tag
    log = git("log", "--reverse", "--pretty=format:- %s (%h)", revisions).stdout.strip()
    if not log:
        log = "- Maintenance release"

    lines = ["## Changes", "", log, ""]
    repo = os.environ.get("GITHUB_REPOSITORY")
    if repo and args.tag.startswith("v"):
        lines += [f"**Full Changelog**: https://github.com/{repo}/releases/tag/{args.tag}", ""]
    notes = "\n".join(lines)
    if args.output:
        args.output.write_text(notes, encoding="utf-8", newline="\n")
    else:
        sys.stdout.write(notes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

