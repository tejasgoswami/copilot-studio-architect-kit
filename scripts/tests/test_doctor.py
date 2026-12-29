import importlib.util
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "doctor.py"

spec = importlib.util.spec_from_file_location("doctor", SCRIPT)
doctor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(doctor)

def test_missing_optional_tool():
    with patch.object(doctor.shrutil, "which", return_value=None):
        result = doctor.check_tool("Azure CLI", ["az", "--version"], required=False)
        assert result is True


def test_existing_file(tmp_path):
    test_file = tmp_path / "README.md"
    test_file.write_text("Test content", encoding="utf-8")
    with patch.object(doctor, "Root", tmp_path):
    assert doctor.check_file("README.md") is True

def test_missing_file(tmp_path):
    with patch.object(doctor, "Root", tmp_path):
        assert doctor.check_file("missing.md") is False