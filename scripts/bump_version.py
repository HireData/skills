#!/usr/bin/env python3
"""Set the plugin version in all three manifests for a release.

Usage:
    python3 scripts/bump_version.py 0.11.0
    python3 scripts/bump_version.py minor      # or: major, patch

Run it in a release pull request that contains no skill changes. Skill pull
requests leave the version alone so they do not conflict with each other.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_MANIFESTS = [
    ROOT / "plugins" / "hiredata" / ".codex-plugin" / "plugin.json",
    ROOT / "plugins" / "hiredata" / ".claude-plugin" / "plugin.json",
]
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
RELEASE_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")
PARTS = ("major", "minor", "patch")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save(path: Path, document: dict) -> None:
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def marketplace_entry(document: dict) -> dict:
    for item in document.get("plugins", []):
        if isinstance(item, dict) and item.get("name") == "hiredata":
            return item
    raise SystemExit(".claude-plugin/marketplace.json does not list the hiredata plugin")


def release_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def next_version(current: str, target: str) -> str:
    if target not in PARTS:
        return target
    if not RELEASE_PATTERN.fullmatch(current):
        raise SystemExit(f"cannot increment {current!r}; pass an explicit version instead")
    numbers = list(release_key(current))
    index = PARTS.index(target)
    numbers[index] += 1
    numbers[index + 1:] = [0] * (len(numbers) - index - 1)
    return ".".join(str(number) for number in numbers)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2

    documents = {path: load(path) for path in [*PLUGIN_MANIFESTS, MARKETPLACE]}
    current = {
        str(documents[path].get("version", "")) for path in PLUGIN_MANIFESTS
    } | {str(marketplace_entry(documents[MARKETPLACE]).get("version", ""))}
    if len(current) != 1:
        raise SystemExit(f"the manifests disagree on the current version: {sorted(current)}")
    old = current.pop()

    new = next_version(old, sys.argv[1])
    if not RELEASE_PATTERN.fullmatch(new):
        raise SystemExit(f"{new!r} is not MAJOR.MINOR.PATCH")
    if RELEASE_PATTERN.fullmatch(old) and release_key(new) <= release_key(old):
        raise SystemExit(f"{new} is not higher than the current version {old}")

    for path in PLUGIN_MANIFESTS:
        documents[path]["version"] = new
    marketplace_entry(documents[MARKETPLACE])["version"] = new
    for path, document in documents.items():
        save(path, document)

    print(f"Version {old} -> {new} in {len(documents)} manifests.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
