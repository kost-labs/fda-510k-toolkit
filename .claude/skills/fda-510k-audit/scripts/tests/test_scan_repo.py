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
