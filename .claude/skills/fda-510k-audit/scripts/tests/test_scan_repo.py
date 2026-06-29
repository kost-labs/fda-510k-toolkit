import json, subprocess, sys, importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scan-repo.py"

def load():
    spec = importlib.util.spec_from_file_location("scan_repo", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_scan_returns_envelope(tmp_path):
    mod = load()
    result = mod.scan(str(tmp_path))
    assert result["target"] == str(tmp_path.resolve())
    assert isinstance(result["errors"], list)
    assert "generated_note" in result

def test_scan_missing_dir_records_error():
    mod = load()
    result = mod.scan("/no/such/path/xyz")
    assert result["errors"], "missing dir should record an error, not raise"

def test_scan_detects_signals(tmp_path):
    mod = load()
    (tmp_path / "pyproject.toml").write_text("[project]\nname='x'\n")
    (tmp_path / "requirements.txt").write_text("requests\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_a.py").write_text("def test_a(): pass\n")
    (tmp_path / ".github" / "workflows").mkdir(parents=True)
    (tmp_path / ".github" / "workflows" / "ci.yml").write_text("on: push\n")
    (tmp_path / "sbom.json").write_text("{}")
    (tmp_path / "risk").mkdir()
    (tmp_path / ".git").mkdir()
    r = mod.scan(str(tmp_path))
    assert "python" in r["languages"]
    assert "requirements.txt" in r["dependency_manifests"]
    assert any("tests" in d for d in r["test_dirs"])
    assert any("ci.yml" in c for c in r["ci_files"])
    assert r["sbom_present"] is True
    assert r["evidence_dirs"]["risk"] is True
    assert r["evidence_dirs"]["regulatory"] is False
    assert r["vcs"]["git"] is True

def test_scan_empty_repo_has_empty_sections(tmp_path):
    mod = load()
    r = mod.scan(str(tmp_path))
    assert r["languages"] == []
    assert r["sbom_present"] is False
