# Merge these targets into the target repo Makefile.

.PHONY: lint type-check test integration-test agent-test

lint:
	uv run ruff check .
	uv run ruff format --check .

type-check:
	uv run pyright src tests

test:
	uv run pytest tests --ignore=tests/integration --ignore=tests/agent

integration-test:
	uv run pytest tests/integration

agent-test:
	uv run pytest tests/agent
