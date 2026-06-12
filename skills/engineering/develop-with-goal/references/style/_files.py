"""Collect maintained project files for style bullets.

File discovery uses portable style configuration.
"""

from pathlib import Path

from ._config import GENERATED_ROOTS, MD_TARGETS, PY_ROOTS

ROOT = Path(__file__).resolve().parents[2]


def _existing(targets: tuple[str, ...]) -> list[Path]:
    """Return existing configured files or dirs."""
    return [path for name in targets if (path := ROOT / name).exists()]


def _files(pattern: str, targets: tuple[str, ...]) -> list[Path]:
    """Return matching files from configured targets."""
    paths: list[Path] = []
    for target in _existing(targets):
        matches = [target] if target.is_file() and target.match(pattern) else target.rglob(pattern)
        paths.extend(path for path in matches if not _is_generated(path))
    return sorted(paths)


def _is_generated(path: Path) -> bool:
    """Return True for generated files outside style ownership."""
    rel = path.relative_to(ROOT)
    return any(rel.parts[: len(parts)] == parts for parts in GENERATED_ROOTS)


def _python_files() -> list[Path]:
    """Return Python files covered by style bullets."""
    return _files("*.py", PY_ROOTS)


def _markdown_files() -> list[Path]:
    """Return Markdown files covered by style bullets."""
    return _files("*.md", MD_TARGETS)


def _has_marker(path: Path, marker: str) -> bool:
    """Return True when marker appears near file top."""
    return any(marker in line for line in path.read_text(encoding="utf-8").splitlines()[:5])


def _rel(path: Path) -> str:
    """Return repo-relative path string."""
    return str(path.relative_to(ROOT))
