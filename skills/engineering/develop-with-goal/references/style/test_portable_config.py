"""Enforce portable style-suite configuration.

- Project-specific source package values live in the style config only.
- Style test logic stays reusable across copied projects.

Public interface:
- `test_project_package_values_stay_in_config`: enforces portable config ownership.
"""

import ast
from pathlib import Path

from ._config import (
    PORTABLE_CONFIG_EXCLUDED_FILES,
    SOURCE_PACKAGES,
    TEST_ROOT,
)
from ._files import ROOT, _rel

# ------------------------------- File lists ------------------------------- #


def _style_python_files() -> list[Path]:
    return sorted((ROOT / TEST_ROOT / "style").glob("*.py"))


def _source_package_tokens() -> set[str]:
    tokens: set[str] = set()
    for source_package in SOURCE_PACKAGES:
        tokens.add(source_package.root)
        tokens.add(f"{source_package.root}/")
        tokens.add(source_package.import_prefix)
        tokens.add(f"{source_package.import_prefix}.")
    return tokens


def _string_values(path: Path) -> list[tuple[int, str]]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    values: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            values.append((_line(node), node.value))
        if value := _path_value(node):
            values.append((_line(node), value))
    return values


def _line(node: ast.AST) -> int:
    return getattr(node, "lineno", 0)


def _path_value(node: ast.AST) -> str:
    parts = _path_parts(node)
    return "/".join(parts) if len(parts) > 1 else ""


def _path_parts(node: ast.AST) -> list[str]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return [*_path_parts(node.left), *_path_parts(node.right)]
    return []


# --------------------------------- Tests ---------------------------------- #


def test_project_package_values_stay_in_config() -> None:
    """Require project package values to stay out of style test logic."""
    allowed = {"_config.py", *PORTABLE_CONFIG_EXCLUDED_FILES}
    issues = [
        f"{_rel(path)}:{line} contains {token}"
        for path in _style_python_files()
        if path.name not in allowed
        for token in _source_package_tokens()
        for line, value in _string_values(path)
        if token in value
    ]
    if issues:
        raise AssertionError("\n" + "\n".join(issues))
