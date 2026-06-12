"""Enforce test layout rules.

- Unit tests mirror source modules before splitting into behavior files.
- Each test file is listed in the nearest tests README table.
- Configured excluded suites own mirror-only layout exceptions.

Public interface:
- `test_unit_tests_mirror_source_modules`: enforces module-first test names.
- `test_readme_test_files_allows_indented_table_rows`: checks README parsing.
- `test_tests_are_listed_in_local_readmes`: enforces local README coverage.
"""

from pathlib import Path

import pytest

from ._config import (
    TEST_LAYOUT_EXCLUDED_DIRS,
    TEST_LAYOUT_ROOT_SOURCES,
    TEST_LAYOUT_SOURCE_PACKAGE,
    TEST_ROOT,
)
from ._files import ROOT, _rel

# ------------------------------- File lists ------------------------------- #


def _is_excluded_test_path(path: Path) -> bool:
    """Return whether a test path belongs to an excluded test suite."""
    rel = path.relative_to(ROOT / TEST_ROOT)
    return bool(rel.parts) and rel.parts[0] in TEST_LAYOUT_EXCLUDED_DIRS


def _unit_test_files() -> list[Path]:
    """Return test files that should mirror source modules."""
    return sorted(path for path in (ROOT / TEST_ROOT).rglob("test_*.py") if not _is_excluded_test_path(path))


def _readme_test_files(readme: Path) -> set[str]:
    """Return test filenames linked from one README."""
    files: set[str] = set()
    for line in readme.read_text(encoding="utf-8").splitlines():
        for segment in line.split("[")[1:]:
            if "](" not in segment:
                continue
            name = Path(segment.split("](", 1)[0]).name
            if name.startswith("test_") and name.endswith(".py"):
                files.add(name)
    return files


def _source_paths_for(test_path: Path) -> list[Path]:
    """Return expected source module paths for one test file."""
    rel = test_path.relative_to(ROOT / TEST_ROOT)
    name = test_path.stem.removeprefix("test_")
    if mapped := TEST_LAYOUT_ROOT_SOURCES.get(_rel(test_path)):
        return [ROOT / mapped]
    if len(rel.parts) == 1:
        module = name.split("_", 1)[0]
        return [ROOT / TEST_LAYOUT_SOURCE_PACKAGE.root / f"{module}.py"]

    candidates: list[Path] = []
    package_root = ROOT / TEST_LAYOUT_SOURCE_PACKAGE.root / Path(*rel.parts[:-1])
    names = name.split("_")
    candidates.extend(package_root / f"{'_'.join(names[:index])}.py" for index in range(len(names), 0, -1))
    return candidates


# --------------------------------- Tests ---------------------------------- #


@pytest.mark.parametrize("path", _unit_test_files(), ids=_rel)
def test_unit_tests_mirror_source_modules(path: Path) -> None:
    """Require unit test filenames to start with an existing source module name.

    Args:
        path: Test file under tests.
    """
    if not any(candidate.exists() for candidate in _source_paths_for(path)):
        pytest.fail(f"{_rel(path)} does not mirror a source module", pytrace=False)


def test_readme_test_files_allows_indented_table_rows(tmp_path: Path) -> None:
    """Parse README test rows with harmless leading whitespace.

    Args:
        tmp_path: Temporary directory for a sample README.
    """
    readme = tmp_path / "README.md"
    readme.write_text("  | [test_sample.py](test_sample.py) | sample |\n", encoding="utf-8")

    assert _readme_test_files(readme) == {"test_sample.py"}


@pytest.mark.parametrize("readme", sorted((ROOT / TEST_ROOT).rglob("README.md")), ids=_rel)
def test_tests_are_listed_in_local_readmes(readme: Path) -> None:
    """Require each local test file to appear in the nearest README.

    Args:
        readme: README under tests.
    """
    listed = _readme_test_files(readme)
    missing = sorted(path.name for path in readme.parent.glob("test_*.py") if path.name not in listed)
    if missing:
        pytest.fail(f"{_rel(readme)} missing {', '.join(missing)}", pytrace=False)
