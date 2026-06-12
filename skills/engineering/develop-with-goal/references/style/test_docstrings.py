"""Enforce docstring rules that Ruff cannot express.

- Ruff handles public docstring presence and Google-style baseline checks.
- Modules in Python interface roots must include a `Public interface:` section
  when they define public top-level functions or classes.
- `__init__.py` package files are excluded from `Public interface:`.
- `Public interface:` must list every public top-level function and class.
- Public functions and methods with parameters must include `Args:`.
- Ruff D417 checks that written `Args:` sections do not omit parameters.
- Private functions and methods do not need `Args:` sections here.

Public interface:
- `test_project_docstrings`: enforces project docstring contracts per file.
"""

import ast
from pathlib import Path

import pytest

from ._config import PY_ROOTS
from ._files import _python_files, _rel

CHECKED_FUNCTION = ast.FunctionDef | ast.AsyncFunctionDef


def _needs_public_interface(path: Path, tree: ast.Module) -> bool:
    """Return True when module must document public call surface."""
    root = _rel(path).split("/", 1)[0]
    return root in PY_ROOTS and path.name != "__init__.py" and bool(_module_public_names(tree))


def _has_public_interface(doc: str | None) -> bool:
    """Return True when Public interface section has at least one bullet."""
    return bool(_public_interface_names(doc))


def _public_interface_names(doc: str | None) -> set[str]:
    """Return public names listed in Public interface bullets."""
    names: set[str] = set()
    lines = [line.strip() for line in (doc or "").splitlines()]
    for index, line in enumerate(lines):
        if line == "Public interface:":
            for next_line in lines[index + 1 :]:
                if not next_line.startswith("- "):
                    break
                name = next_line[2:].split(":", 1)[0].strip("` ")
                if name:
                    names.add(name)
            break
    return names


def _module_public_names(tree: ast.Module) -> set[str]:
    """Return public top-level function and class names."""
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef) and not node.name.startswith("_")
    }


def _is_dunder(name: str) -> bool:
    """Return True when name is a Python dunder method."""
    return name.startswith("__") and name.endswith("__")


def _has_params(node: CHECKED_FUNCTION) -> bool:
    """Return True when function has documentable parameters."""
    args = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
    names = [arg.arg for arg in args if arg.arg not in {"self", "cls"}]
    return bool(names or node.args.vararg or node.args.kwarg)


def _check_function(node: CHECKED_FUNCTION, issues: list[str]) -> None:
    """Append docstring issues for one checked function."""
    if _is_dunder(node.name):
        return

    if node.name.startswith("_"):
        return

    doc = ast.get_docstring(node) or ""
    if _has_params(node) and "Args:" not in doc:
        issues.append(f"line {node.lineno}: {node.name} missing Args: section")


def _check_class(node: ast.ClassDef, issues: list[str]) -> None:
    """Append docstring issues for one checked class."""
    for child in node.body:
        if isinstance(child, ast.FunctionDef | ast.AsyncFunctionDef):
            _check_function(child, issues)


def _check_tree(tree: ast.Module, path: Path) -> list[str]:
    """Return project docstring issues for one syntax tree."""
    issues: list[str] = []
    doc = ast.get_docstring(tree)
    if _needs_public_interface(path, tree) and not _has_public_interface(doc):
        issues.append("module: missing Public interface: section")
    if _needs_public_interface(path, tree):
        missing = sorted(_module_public_names(tree) - _public_interface_names(doc))
        if missing:
            issues.append(f"module: Public interface missing {', '.join(missing)}")

    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            _check_function(node, issues)
        elif isinstance(node, ast.ClassDef):
            _check_class(node, issues)
    return issues


PY_FILES = _python_files()


@pytest.mark.parametrize("path", PY_FILES, ids=_rel)
def test_project_docstrings(path: Path) -> None:
    """Enforce project docstring rules for one Python file.

    Args:
        path: Python file under repository root.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"))
    issues = _check_tree(tree, path)
    if issues:
        details = "\n  ".join(issues)
        pytest.fail(f"\n{_rel(path)}:\n  {details}", pytrace=False)
