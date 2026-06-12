# Code Style

## Coding Philosophy

Apply during planning, implementation choices, and self-review. Keep each answer concrete and one line.

- [ ] Clean architecture: What boundary, public interface, or ownership rule does this preserve?
- [ ] Radical minimalism: What line, argument, helper, branch, option, or abstraction can be removed without losing public behavior?
- [ ] Consistency: What nearest existing pattern did we inspect and reuse? If diverging, why?

## Rules

| Rule | Title | Target | Enforcement | Override |
| --- | --- | --- | --- | --- |
| R1 | Python file length | Python roots; max 300 lines | [tests/style/test_file_length.py](test_file_length.py) | `style: long-ok` with approval |
| R2 | Markdown file length | Markdown targets; max 100 lines | [tests/style/test_file_length.py](test_file_length.py) | `style: long-ok` with approval |
| R3 | Public docstring baseline | Public modules, classes, functions, methods | Ruff `D` + Google convention | None |
| R4 | Public interface | Python roots except `__init__.py`; modules with public top-level names list them in `Public interface:` | [tests/style/test_docstrings.py](test_docstrings.py) | None |
| R5 | Args section | Public functions, methods, tests, fixtures with parameters | [tests/style/test_docstrings.py](test_docstrings.py); Ruff checks listed params | None |
| R6 | Test layout | Unit test files mirror modules under the configured test-layout source package and appear in local README tables | [tests/style/test_test_layout.py](test_test_layout.py) | None |
| R7 | Private imports | Source package modules do not import `_private` names from other source package modules | [tests/style/test_private_imports.py](test_private_imports.py) | None |

## Roots

Configured in [tests/style/_config.py](_config.py).

| Name | Targets |
| --- | --- |
| Python roots | `src`, `tests`, `scripts`, `agents`, `examples` |
| Markdown targets | `README.md`, `AGENTS.md`, `CONTEXT.md`, `docs`, `tests`, `scripts`, `agents`, `examples` |
| Source packages | `src/package_name` as `package_name`; first package owns R6 layout |

## Rubric

### G1. Local Consistency

Critical: local precedent wins before new shape.

| Surface | Guidance |
| --- | --- |
| Search first | Inspect neighboring files, sibling tests, local README tables, and related docs before choosing names, layout, helpers, or assertions. |
| Module shape | Match nearby docstring style, import grouping, separators, helper placement, dataclass/result naming, errors, and return payloads. |
| Tests | Mirror nearby fixture style, fake helpers, test names, behavior vocabulary, and assertion shape. |
| Divergence | Diverge only when the local pattern is wrong for this change; make the reason visible in tests, docs, or simpler code. |

### G2. Python Separators

Critical: default to adding labeled 80-character separators whenever a Python file shifts responsibility; missing separators are a style failure.

- [ ] Add separators before dataclasses, public API, validation, helpers, builders, adapters, fixtures, and test sections.
- [ ] Skip separators only when the file has one obvious responsibility and no internal groups.

### G3. Markdown Style

| Rule | Guidance |
| --- | --- |
| Prefer tables | Use tables for Markdown that lists rules, options, ownership, file structure, or tradeoffs. Use prose when a table would hide context. |
| Line wrapping | Do not hard-wrap Markdown prose to 80 columns; keep one logical sentence or paragraph per line. |
| Caveman style | Write terse technical prose: drop filler, pleasantries, and inflated wording while keeping exact technical terms. |

### G4. Bullet Module Docstrings

Prefer bullet module docstrings when a file has multiple responsibilities or non-obvious rules.

| Part | Guidance |
| --- | --- |
| Bullets | Use terse bullets for file responsibilities and non-obvious rules. |
| Public interface | List public top-level functions and classes under `Public interface:`. |
| Args | Public callables with parameters need `Args:` unless Ruff owns the exception. |

### G5. Documentation Sync

Active for every behavior change; no handoff until affected documentation surfaces are checked and updated.

| Surface | Examples |
| --- | --- |
| Public docstrings | Module, class, function, and method docstrings |
| README files | [README.md](../../README.md), nested `README.md` files |
| Agent instruction files | [AGENTS.md](../../AGENTS.md), `CLAUDE.md` |
| Domain language docs | [CONTEXT.md](../../CONTEXT.md) |
| Decision docs | [docs/adr](../../docs/adr) |
| Shared docs | [docs](../../docs) |

Only update [CONTEXT.md](../../CONTEXT.md) for domain language, relationships, and ambiguities.

## Files

| Path | Source module | Purpose |
| --- | --- | --- |
| [pyproject.toml](../../pyproject.toml) | Ruff | Enable `D` rules and Google-style pydocstyle. (R3) |
| [tests/style/_config.py](_config.py) | `dataclasses` | Configure portable roots, package imports, and layout exceptions. |
| [tests/style/_files.py](_files.py) | `pathlib` | Share repo file discovery for style bullets. (R1, R2, R4) |
| [tests/style/test_file_length.py](test_file_length.py) | Pytest | Enforce Python and Markdown line budgets. (R1, R2) |
| [tests/style/test_docstrings.py](test_docstrings.py) | Pytest + `ast` | Enforce public interface and Args section rules. (R4, R5) |
| [tests/style/test_test_layout.py](test_test_layout.py) | Pytest + pathlib | Enforce test layout and README coverage. (R6) |
| [tests/style/test_private_imports.py](test_private_imports.py) | Pytest + `ast` | Enforce source private import boundaries. (R7) |
| [tests/style/test_portable_config.py](test_portable_config.py) | Pytest + pathlib | Keep project-specific package values in style config. |
| [tests/style/README.md](README.md) | Markdown | Document style bullets and ownership. (R1-R7, G1-G5) |
