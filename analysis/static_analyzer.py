import subprocess
import json
from typing import List

def run_pylint(path: str) -> List[dict]:
    """Run pylint and return parsed JSON output."""
    result = subprocess.run(
        ["pylint", path, "-f", "json", "--disable=all", "--enable=E,W,C,R"],
        capture_output=True,
        text=True,
    )
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return []

def run_flake8(path: str) -> List[str]:
    """Run flake8 and return list of warnings/errors."""
    result = subprocess.run(["flake8", path, "--format=%(path)s:%(row)d:%(col)d:%(code)s %(text)s"],
                            capture_output=True, text=True)
    return result.stdout.splitlines()
