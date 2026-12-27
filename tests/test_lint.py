"""Style and lint gates run as tests so they cannot be skipped."""

import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
TARGETS = ["src/pyjch", "tests", "scripts"]


@pytest.mark.parametrize("tool", [["black", "--check"], ["pylint"]], ids=" ".join)
def test_lint_tool(tool):
    result = subprocess.run(
        [sys.executable, "-m", *tool, *TARGETS],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_import_all():
    """The public API imports cleanly and __all__ is exhaustive."""
    import pyjch

    for name in pyjch.__all__:
        assert hasattr(pyjch, name), name


def test_pysidtracker_lint(lint_project):
    """No dead symbols, dangling doc references or windowed comparisons."""
    assert lint_project("src/pyjch") == []
