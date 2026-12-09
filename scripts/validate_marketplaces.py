from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODEX = ".agents/plugins/marketplace.json"
CLAUDE = ".claude-plugin/marketplace.json"


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate(root: Path) -> list[str]:
    codex = read_json(root / CODEX)
    claude = read_json(root / CLAUDE)
    errors = []
    if codex["name"] != claude["name"]:
        errors.append("Codex and Claude marketplace names must match.")
    if not claude["owner"]["name"].strip():
        errors.append(f"{CLAUDE}: owner.name is required.")

    packages = {}
    for directory in sorted((root / "plugins").iterdir()):
        if not directory.is_dir() or directory.name.startswith("."):
            continue
        manifest = directory / "plugin.json"
        if not manifest.is_file():
            errors.append(f"plugins/{directory.name}: missing plugin.json")
            continue
        package = read_json(manifest)
        if package["name"] != directory.name:
            errors.append(f"plugins/{directory.name}: plugin name must match the directory name")
        packages[directory.name] = package

    catalogues = {}
    for filename, catalogue in ((CODEX, codex), (CLAUDE, claude)):
        entries = {}
        for entry in catalogue["plugins"]:
            name = entry["name"]
            if name in entries:
                errors.append(f"{filename}: duplicate plugin {name}")
            entries[name] = entry
        for name in sorted(packages.keys() - entries.keys()):
            errors.append(f"{filename}: missing plugin {name}")
        for name in sorted(entries.keys() - packages.keys()):
            errors.append(f"{filename}: unknown plugin {name}")
        for name in sorted(entries.keys() & packages.keys()):
            entry = entries[name]
            path = f"./plugins/{name}"
            expected = {"source": "local", "path": path} if filename == CODEX else path
            if entry["source"] != expected:
                errors.append(f"{filename}: {name} must point to {path}")
            if filename == CLAUDE:
                for field in ("description", "version"):
                    if entry.get(field) != packages[name][field]:
                        errors.append(f"{filename}: {name} {field} must match plugin.json")
        catalogues[filename] = entries

    for name in sorted(catalogues[CODEX].keys() & catalogues[CLAUDE].keys()):
        if catalogues[CODEX][name].get("category") != catalogues[CLAUDE][name].get("category"):
            errors.append(f"{name}: Codex and Claude marketplace categories must match.")
    return errors


def main() -> int:
    try:
        errors = validate(ROOT)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Cannot read marketplace or plugin metadata: {error}")
        return 1
    if errors:
        print("\n".join(errors))
        return 1
    print("Codex and Claude marketplaces match the repository plugins.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
