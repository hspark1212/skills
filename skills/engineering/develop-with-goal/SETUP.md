# Setup

Use this when installing Develop With Goal into another Python repo.

## Companion Skills

Before using this workflow, check whether these skills are installed:

| Skill | Why |
| --- | --- |
| `tdd` | Drives the RED -> GREEN implementation loop. |
| `grill-me` | Resolves non-domain design tradeoffs before implementation. |
| `grill-with-docs` | Resolves domain language and ADR conflicts. |

If any are missing, recommend installing them. This workflow has fallback instructions, but it works best when the companion skills are available.

## Copy

Copy these into the target repo:

| Source | Target |
| --- | --- |
| [references/AGENTS.md](references/AGENTS.md) | `AGENTS.md` |
| [references/style](references/style) | `tests/style` |

Links inside `references/` are written for the target location after copying, not for browsing inside this skills repo.

Then merge these snippets into existing files:

| Source | Target |
| --- | --- |
| [references/pyproject-snippet.toml](references/pyproject-snippet.toml) | `pyproject.toml` |
| [references/makefile-snippet.mk](references/makefile-snippet.mk) | `Makefile` |

Do not replace an existing `pyproject.toml` or `Makefile` unless the repo has none.

## Edit

Update `tests/style/_config.py`:

| Setting | Replace with |
| --- | --- |
| `SourcePackage("src/package_name", "package_name")` | Target package path and import name |
| `PY_ROOTS` | Python roots that exist in the repo |
| `MD_TARGETS` | Markdown roots and files owned by style |
| `GENERATED_ROOTS` | Generated output paths to exclude |
| `TEST_LAYOUT_EXCLUDED_DIRS` | Test suites that do not mirror source modules |
| `TEST_LAYOUT_ROOT_SOURCES` | Root-level tests that mirror root Python files, such as `tests/test_run.py` -> `run.py` |
| `PORTABLE_CONFIG_EXCLUDED_FILES` | Project-specific style tests that must mention local package paths |

Update `AGENTS.md` links and commands for the target repo.

## Test Layout

Use `tests/` for ordinary unit and public contract tests.

If the project has expensive or environment-bound suites, split them into explicit subdirectories and add matching Makefile targets.

| Example folder | Typical use |
| --- | --- |
| `tests/integration/` | Real services, Docker, databases, network, filesystem contracts, or runtime compatibility checks. |
| `tests/agent/` | Optional for agent-heavy projects: live agent behavior, LLM/provider calls, tool-use evaluations, prompts, model-facing contracts, or agent regression tests. |

Keep only the targets that match the target repo. If the repo has no integration or agent suite, omit those folders and targets.

## Verify

Run:

```bash
uv run pytest tests/style -q
make lint
make type-check
make test
```
