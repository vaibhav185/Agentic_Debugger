from analysis.static_analyzer import run_pylint, run_flake8

def test_pylint_no_errors(tmp_path, caplog):
    file = tmp_path / "example.py"
    file.write_text("def foo():\n    return 1\n")
    issues = run_pylint(str(file))
    assert isinstance(issues, list)

def test_flake8_no_errors(tmp_path):
    file = tmp_path / "example.py"
    file.write_text("x = 1\n")
    errors = run_flake8(str(file))
    assert errors == []
