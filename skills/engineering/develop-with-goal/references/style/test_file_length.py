"""Enforce repo file line budgets.

Keeps Python and Markdown files small enough to review early.

Public interface:
- `test_file_length`: enforces configured line budgets per file.
- `test_generated_output_is_not_style_owned`: keeps generated output outside style ownership.
"""

from pathlib import Path

import pytest

from ._config import GENERATED_ROOTS, LONG_OK
from ._files import ROOT, _has_marker, _markdown_files, _python_files, _rel

CASES = [
    *[pytest.param(path, 300, id=_rel(path)) for path in _python_files()],
    *[pytest.param(path, 100, id=_rel(path)) for path in _markdown_files()],
]


@pytest.mark.parametrize(("path", "max_lines"), CASES)
def test_file_length(path: Path, max_lines: int) -> None:
    """Enforce line budget for one maintained file.

    Args:
        path: File under repository root.
        max_lines: Maximum allowed line count.
    """
    line_count = len(path.read_text(encoding="utf-8").splitlines())
    if line_count > max_lines and not _has_marker(path, LONG_OK):
        pytest.fail(f"{_rel(path)}: {line_count} lines (limit {max_lines})", pytrace=False)


@pytest.mark.parametrize("generated_root", GENERATED_ROOTS)
def test_generated_output_is_not_style_owned(generated_root: tuple[str, ...]) -> None:
    """Ignore configured generated output.

    Args:
        generated_root: Repo-relative generated output root.
    """
    generated = ROOT.joinpath(*generated_root, "style-sentinel.md")
    created_dirs = _missing_parents(generated.parent)
    generated.parent.mkdir(parents=True, exist_ok=True)
    generated.write_text("generated\n", encoding="utf-8")

    try:
        assert generated not in _markdown_files()
    finally:
        generated.unlink(missing_ok=True)
        _remove_created_dirs(created_dirs)


def _missing_parents(path: Path) -> list[Path]:
    missing = []
    while path != ROOT and not path.exists():
        missing.append(path)
        path = path.parent
    return missing


def _remove_created_dirs(paths: list[Path]) -> None:
    for path in paths:
        try:
            path.rmdir()
        except OSError:
            return
