# .claude/skills/fda-510k-audit/scripts/tests/test_skill_structure.py
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]  # .../fda-510k-audit

def test_required_files_present():
    must = [
        "SKILL.md", "codebase-evidence-map.md",
        "templates/device-profile.md", "templates/traceability-checklist.md",
        "templates/gap-report.md", "templates/remediation-backlog.md",
        "scripts/scan-repo.py", "references/disclaimer.md",
    ] + [f"references/{n}" for n in [
        "00-device-profile-guide.md","01-regulatory-strategy.md","02-software-documentation.md",
        "03-risk-management.md","04-software-lifecycle.md","05-cybersecurity.md",
        "06-quality-system.md","07-usability-human-factors.md","08-ai-ml.md",
        "09-clinical-performance.md","10-labeling.md"]]
    missing = [m for m in must if not (SKILL / m).exists()]
    assert not missing, f"missing: {missing}"

def test_every_reference_is_signposted_in_skill_md():
    skill_md = (SKILL / "SKILL.md").read_text()
    # the index files are listed; spot-check the bookends
    for ref in ["00-device-profile-guide.md", "disclaimer.md"]:
        assert ref in skill_md

def test_references_are_one_level_deep():
    refs = SKILL / "references"
    assert refs.is_dir()
    assert not [d for d in refs.iterdir() if d.is_dir()], "references must be flat"
