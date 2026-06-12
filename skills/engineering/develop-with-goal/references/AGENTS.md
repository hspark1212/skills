# Agent Instructions

## Coding Philosophy

During planning, implementation choices, and self-review, apply the checklist in [tests/style/README.md](tests/style/README.md). Treat it as the decision gate for every code change:

- [ ] Clean architecture
- [ ] Radical minimalism
- [ ] Consistency

## Agent Workflow

Before updating code, follow [tests/style/README.md](tests/style/README.md) as the source of truth for project style.

- Use `tdd`: one public behavior test, RED -> GREEN, then refactor.
- Preserve [tests/style/](tests/style/) exactly; do not rewrite style rules to make code pass.
- If code wants to diverge from `CONTEXT.md` or `docs/adr/`, stop and ask the user first; use `grill-with-docs` for domain/ADR conflicts and `grill-me` for design tradeoffs.
- Tests must verify behavior through public interfaces, not private helpers or implementation-only data shapes.

## Project Orientation

| File | Use |
| --- | --- |
| `CONTEXT.md` | Domain language source of truth. |
| `docs/adr/` | Accepted architecture decisions. |
| `tests/README.md` | Test layout and contract test ownership. |
| `tests/style/README.md` | Copied project style contract. Do not weaken or bypass it. |
| `README.md` | User-facing project overview. |

## Test Targets

| Command | Run when |
| --- | --- |
| `make test` | Before handoff for ordinary code, docs, CLI, style, or non-integration changes. |
| `make integration-test` | When real services, storage, runtime, or compatibility behavior can change. |
| `make agent-test` | When agent prompts, tool schemas, model-facing contracts, or live agent behavior changes. |

Before handoff, run:

```bash
make lint
make type-check
make test
```

## Pull Requests

- Before opening or editing a PR, follow repo-local PR instructions such as `.github/AGENTS.md`, `.github/pull_request_template.md`, title checks, and release rules when present.

## Troubleshooting

Before adding root troubleshooting, check the nearest subdirectory README for a `Gotcha` section. Add local gotchas there; keep this section for cross-cutting setup, auth, and infrastructure failures.
