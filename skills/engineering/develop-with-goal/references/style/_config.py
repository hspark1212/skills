"""Configure portable style checks for this repository.

Public interface:
- `SourcePackage`: source package root and import prefix pair.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class SourcePackage:
    """Source package path and import prefix used by style checks."""

    root: str
    import_prefix: str


LONG_OK = "style: long-ok"
PY_ROOTS = ("src", "tests", "scripts", "agents", "examples")
MD_TARGETS = ("README.md", "AGENTS.md", "CONTEXT.md", "docs", "tests", "scripts", "agents", "examples")
GENERATED_ROOTS = (("docs", "_build"),)
SOURCE_PACKAGES = (SourcePackage("src/package_name", "package_name"),)
TEST_LAYOUT_SOURCE_PACKAGE = SOURCE_PACKAGES[0]
TEST_ROOT = "tests"
TEST_LAYOUT_EXCLUDED_DIRS = {"agent", "integration", "style"}
TEST_LAYOUT_ROOT_SOURCES: dict[str, str] = {}
PORTABLE_CONFIG_EXCLUDED_FILES: set[str] = set()
