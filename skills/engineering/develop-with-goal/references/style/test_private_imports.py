"""Enforce private import boundaries for source modules.

- Source modules may keep private helpers with leading underscores.
- Private helpers stay module-local and are not imported across source packages.

Public interface:
- `test_private_module_imports_are_rejected`: checks private module import coverage.
- `test_relative_private_imports_are_rejected`: checks relative import coverage.
- `test_src_modules_do_not_import_private_names`: rejects internal private imports.
"""

import ast
from pathlib import Path

import pytest

from ._config import SOURCE_PACKAGES
from ._files import _python_files, _rel

# ------------------------------- File lists ------------------------------- #


def _src_python_files() -> list[Path]:
    return [path for path in _python_files() if _is_source_package_path(path)]


def _is_source_package_path(path: Path) -> bool:
    rel = _rel(path)
    return any(rel.startswith(f"{package.root}/") for package in SOURCE_PACKAGES)


def _is_internal_import(node: ast.ImportFrom) -> bool:
    if node.level:
        return True
    return node.module is not None and any(
        node.module == package.import_prefix or node.module.startswith(f"{package.import_prefix}.")
        for package in SOURCE_PACKAGES
    )


def _private_imports(path: Path) -> list[str]:
    issues: list[str] = []
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            issues.extend(_private_plain_imports(path, node))
        if isinstance(node, ast.ImportFrom) and _is_internal_import(node):
            if node.module is not None and _has_private_part(node.module):
                issues.append(f"{_display_path(path)}:{node.lineno} imports from {_module_name(node)}")
            for alias in node.names:
                if alias.name.startswith("_") and not alias.name.startswith("__"):
                    issues.append(f"{_display_path(path)}:{node.lineno} imports {alias.name} from {_module_name(node)}")
    return issues


def _private_plain_imports(path: Path, node: ast.Import) -> list[str]:
    """Return issues for `import package._private` statements."""
    issues: list[str] = []
    for alias in node.names:
        if _is_internal_module(alias.name) and _has_private_part(alias.name):
            issues.append(f"{_display_path(path)}:{node.lineno} imports {alias.name}")
    return issues


def _is_internal_module(name: str) -> bool:
    return any(
        name == package.import_prefix or name.startswith(f"{package.import_prefix}.") for package in SOURCE_PACKAGES
    )


def _has_private_part(name: str) -> bool:
    return any(part.startswith("_") and not part.startswith("__") for part in name.split("."))


def _display_path(path: Path) -> str:
    try:
        return _rel(path)
    except ValueError:
        return path.name


def _module_name(node: ast.ImportFrom) -> str:
    return f"{'.' * node.level}{node.module or ''}"


# --------------------------------- Tests ---------------------------------- #


def test_private_module_imports_are_rejected(tmp_path: Path) -> None:
    """Reject direct imports from private source modules.

    Args:
        tmp_path: Temporary directory for source file samples.
    """
    source_package = SOURCE_PACKAGES[0]
    path = tmp_path / "sample.py"
    path.write_text(
        "\n".join(
            [
                f"import {source_package.import_prefix}._private",
                f"from {source_package.import_prefix}._private import public_name",
            ]
        ),
        encoding="utf-8",
    )

    assert _private_imports(path) == [
        f"sample.py:1 imports {source_package.import_prefix}._private",
        f"sample.py:2 imports from {source_package.import_prefix}._private",
    ]


def test_relative_private_imports_are_rejected(tmp_path: Path) -> None:
    """Reject relative imports of source private names.

    Args:
        tmp_path: Temporary directory for a source file sample.
    """
    path = tmp_path / "sample.py"
    path.write_text("from .other import _helper\n", encoding="utf-8")

    assert _private_imports(path) == ["sample.py:1 imports _helper from .other"]


def test_src_modules_do_not_import_private_names() -> None:
    """Reject cross-module imports of source private names."""
    issues = [issue for path in _src_python_files() for issue in _private_imports(path)]
    if issues:
        pytest.fail("\n" + "\n".join(issues), pytrace=False)
