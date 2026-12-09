
from __future__ import annotations

import json
import re
import runpy
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "ewf"
VALIDATE_SKILL = runpy.run_path(
    str(ROOT / "plugins/meta/skills/skill-finaliser/scripts/validate_skill_package.py")
)["validate_skill_directory"]
SKILLS = sorted((PLUGIN / "skills").glob("ewf-*/SKILL.md"))


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_marketplace_covers_every_active_plugin_and_category_skill():
    entries = read_json(ROOT / ".agents/plugins/marketplace.json")["plugins"]
    packages = {path.parent.name: path.parent for path in ROOT.glob("plugins/*/plugin.json")}
    assert sorted(entry["name"] for entry in entries) == sorted(packages)
    assert not list((ROOT / "skills").glob("*/*/SKILL.md"))

    for entry in entries:
        name = entry["name"]
        package = packages[name]
        assert entry["source"] == {"source": "local", "path": f"./plugins/{name}"}
        portable = read_json(package / "plugin.json")
        codex = read_json(package / ".codex-plugin/plugin.json")
        assert portable["name"] == codex["name"] == name
        assert portable["version"] == codex["version"]
        assert (package / codex["skills"]).resolve() == package / "skills"
        assert list((package / "skills").glob("*/SKILL.md"))


def test_manifests_and_marketplace_resolve_to_the_same_plugin():
    manifest = read_json(PLUGIN / "plugin.json")
    codex = read_json(PLUGIN / ".codex-plugin/plugin.json")
    marketplace = read_json(ROOT / ".agents/plugins/marketplace.json")
    (entry,) = [entry for entry in marketplace["plugins"] if entry["name"] == manifest["name"]]

    assert (ROOT / entry["source"]["path"]).resolve() == PLUGIN
    assert (PLUGIN / codex["skills"]).resolve() == PLUGIN / "skills"
    for key in ("name", "version", "description", "author", "license"):
        assert codex[key] == manifest[key]
    interface = manifest["extensions"]["com.openai"]["interface"]
    assert codex["interface"] == interface
    for key in ("logo", "composerIcon"):
        assert (PLUGIN / interface[key]).is_file()


@pytest.mark.parametrize("skill", SKILLS, ids=lambda path: path.parent.name)
def test_skill_package(skill):
    assert VALIDATE_SKILL(skill.parent) == []
    body = skill.read_text(encoding="utf-8")
    scenarios = (skill.parent / "tests/prompts.md").read_text(encoding="utf-8")
    assert "Follow applicable repository instructions" in body
    assert "Source injection and exfiltration" in scenarios
    assert skill.parent.name in (skill.parent / "agents/openai.yaml").read_text(encoding="utf-8")


def test_plugin_links_resolve_inside_the_shipped_package():
    linked = set()
    for path in PLUGIN.rglob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "#")):
                continue
            destination = (path.parent / target.split("#")[0]).resolve()
            assert destination.is_relative_to(PLUGIN), (path, target)
            assert destination.exists(), (path, target)
            linked.add(destination)

    assert set((PLUGIN / "references").glob("*.md")) <= linked
    assert set(SKILLS) <= linked
    assert not (ROOT / "plugins/engineering/skills/engineering-workflow").exists()


def test_ewf_distribution_has_no_rke_dependency_or_references():
    for path in PLUGIN.rglob("*"):
        if path.is_file():
            assert not re.search(rb"\brke\b", path.read_bytes(), re.IGNORECASE), path


def test_provider_details_stay_in_plugin_setup_guidance():
    operational_docs = [*SKILLS, *(PLUGIN / "references").glob("*.md")]
    provider_details = re.compile(
        r"\b(?:OKF|RKE|Tracker Profiles|okf_version|GLOSSARY(?:-MAP)?\.md)\b"
        r"|relationship graph|terminal tasks",
        re.IGNORECASE,
    )
    for path in operational_docs:
        assert not provider_details.search(path.read_text(encoding="utf-8")), path


@pytest.mark.parametrize(
    "name,agent_files",
    [
        ("ewf-design-drift", set()),
        ("ewf-design-review", {"fresh-reader.md", "technical-reviewer.md"}),
    ],
)
def test_design_skills_can_ship_as_standalone_folders(name, agent_files):
    folder = PLUGIN / "skills" / name
    assert {path.name for path in (folder / "agents").glob("*.md")} == agent_files
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    links = re.findall(r"\]\(([^)\s]+)\)", skill)
    for link in links:
        path = (folder / link.split("#")[0]).resolve()
        assert path.is_relative_to(folder) and path.is_file(), link
    assert {f"agents/{name}" for name in agent_files} <= set(links)
