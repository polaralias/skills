from pathlib import Path
import json
import subprocess
import sys


def test_changed_skill_and_its_zip_have_one_minor_release_owner(tmp_path):
    script = Path(__file__).resolve().parents[1] / "validate_release_version.py"

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init")
    git("config", "user.name", "Release fixture")
    git("config", "user.email", "release@example.invalid")
    skill = tmp_path / "skills" / "engineering" / "fixture-skill"
    skill.mkdir(parents=True)
    metadata = skill / "SKILL.md"
    metadata.write_text("---\nmetadata:\n  version: 1.0.0\n---\n")
    archive = skill.with_suffix(".zip")
    archive.write_bytes(b"initial archive")
    (tmp_path / "VERSION").write_text("1.0.0\n")
    git("add", ".")
    git("commit", "-m", "Initial fixture")
    git("tag", "v1.0.0")
    metadata.write_text("---\nmetadata:\n  version: 1.1.0\n---\n")
    archive.write_bytes(b"updated archive")
    (tmp_path / "VERSION").write_text("1.1.0\n")
    git("add", ".")
    git("commit", "-m", "Update skill and its archive")
    result = subprocess.run([sys.executable, str(script)], cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["required_bump"] == "minor"
    assert report["changed_skills"] == [{"skill": "skills/engineering/fixture-skill", "previous": "1.0.0", "current": "1.1.0", "bump": "minor"}]


def test_plugin_skill_is_included_in_base_ref_version_check(tmp_path):
    script = Path(__file__).resolve().parents[1] / "validate_release_version.py"

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init")
    git("config", "user.name", "Release fixture")
    git("config", "user.email", "release@example.invalid")
    version = tmp_path / "VERSION"
    version.write_text("10.3.0\n")
    git("add", ".")
    git("commit", "-m", "Initial fixture")

    skill = tmp_path / "plugins/ewf/skills/ewf-example"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nmetadata:\n  version: 1.0.0\n---\n")
    plugin = tmp_path / "plugins/ewf"
    write_plugin_versions(plugin, "1.0.0", "1.0.0")
    version.write_text("11.0.0\n")
    result = subprocess.run(
        [sys.executable, str(script), "--base-ref", "HEAD"],
        cwd=tmp_path, capture_output=True, text=True,
    )

    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["required_bump"] == "major"
    assert [entry["skill"] for entry in report["changed_skills"]] == ["plugins/ewf/skills/ewf-example"]

def write_plugin_versions(plugin, package_version, codex_version):
    codex = plugin / ".codex-plugin"
    codex.mkdir(parents=True, exist_ok=True)
    (plugin / "plugin.json").write_text(json.dumps({"version": package_version}))
    (codex / "plugin.json").write_text(json.dumps({"version": codex_version}))


def test_shared_reference_change_requires_a_new_installable_version(tmp_path):
    script = Path(__file__).resolve().parents[1] / "validate_release_version.py"
    plugin = tmp_path / "plugins/ewf"
    write_plugin_versions(plugin, "1.0.0", "1.0.0")
    reference = plugin / "references" / "recovery.md"
    reference.parent.mkdir()
    reference.write_text("Original guidance")
    (tmp_path / "VERSION").write_text("11.0.0")
    for args in (["init"], ["add", "."], ["-c", "user.name=Test", "-c",
                 "user.email=test@example.invalid", "commit", "-m", "Baseline"]):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)
    reference.write_text("Corrected guidance")
    (tmp_path / "VERSION").write_text("11.0.1")
    command = [sys.executable, str(script), "--base-ref", "HEAD"]

    def validate():
        return subprocess.run(command, cwd=tmp_path, capture_output=True, text=True)

    stale = validate()
    assert stale.returncode and "must advance beyond 1.0.0" in stale.stderr
    write_plugin_versions(plugin, "1.0.1", "1.0.0")
    mismatch = validate()
    assert mismatch.returncode and "manifest versions must match" in mismatch.stderr
    write_plugin_versions(plugin, "1.0.1", "1.0.1")
    valid = validate()
    assert valid.returncode == 0, valid.stderr
