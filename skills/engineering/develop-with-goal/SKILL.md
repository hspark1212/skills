---
name: develop-with-goal
description: Use when the user asks an agent to implement code changes with goal tracking, TDD, self-review, adversarial reviewer subagents, style-contract checks, or evidence-based verification. Guides the agent through creating a goal, reading repo instructions, planning a public behavior slice, implementing with TDD, reviewing against the repo style contract, selecting reviewers by change surface, verifying with repo gates, and completing the goal only after verified work.
---

# Develop With Goal

Use this workflow for implementation work. Skip it only when the user asks for investigation, planning, discussion, or review without code changes.

For installing this workflow into another repo, follow [SETUP.md](SETUP.md).

## 0. Load Context

Before planning:

1. Read the `tdd` skill if available.
2. Read repo-local agent instructions such as `AGENTS.md`.
3. Read the current repo style contract, usually `tests/style/README.md`; if missing, ask whether to install the starter from [SETUP.md](SETUP.md).
4. Read the repo `Makefile` or equivalent task runner before choosing verification commands.
5. Create a Goal for the concrete implementation objective.
6. Set a token budget only when the user explicitly provides one.
7. Use [OUTPUT-FORMAT.md](OUTPUT-FORMAT.md) for compact Plan, Self Review, Review Decision, and Final formats.

## 1. Plan

Output the Plan format from [OUTPUT-FORMAT.md](OUTPUT-FORMAT.md).

The plan must identify the first public behavior test. Do not plan private-helper tests.

## 2. Implement With TDD

Use the `tdd` skill if available; otherwise follow the TDD rules below.

Rules:
- One public behavior test at a time.
- RED -> minimal GREEN.
- Refactor only while GREEN.
- Do not batch tests before implementation.
- Do not test private helpers or implementation-only shapes.

## 3. Self Review

After GREEN, output the Self Review format from [OUTPUT-FORMAT.md](OUTPUT-FORMAT.md).

Build review checks from the target repo style contract. Do not reuse a fixed checklist when the repo defines different rules.

Always cover:
- Style contract: rules and rubrics from the repo style README.
- Clean architecture: preserved boundary, public interface, or ownership rule.
- Radical minimalism: removable line, argument, helper, branch, option, or abstraction.
- Consistency: nearest pattern inspected and reused, or concrete reason to diverge.
- Tests/docs: public behavior coverage and synced docs or snapshots.

## 4. Adversarial Review

Run adversarial reviewers as a selected set, not a fixed single reviewer. Choose roles from the change surface; use multiple reviewers when the change crosses boundaries.

| Reviewer | Trigger | Focus |
| --- | --- | --- |
| `style-reviewer` | Any code/docs change | Style contract, line budgets, docstrings, separators, local consistency. |
| `minimalism-reviewer` | Any implementation change | Smaller shape, removable args/helpers/branches/options, unnecessary abstraction. |
| `contract-reviewer` | Public API, CLI, MCP, schema, output, or snapshot changes | Compatibility and user-facing behavior. |
| `architecture-reviewer` | Boundary, ownership, storage/runtime, or domain model changes | Clean architecture, CONTEXT/ADR alignment. |
| `test-reviewer` | Complex behavior, regression, or bug fix | Public behavior coverage, missing edge cases, brittle assertions. |
| `docs-reviewer` | Behavior, language, or contract changes | README, CONTEXT, ADR, and docs sync. |

Run reviewers when the user explicitly asks, or by default for public API, CLI, MCP, storage/runtime, broad refactor, architecture, or user-facing UX changes.

Pass raw artifacts to reviewers: task, diff/touched files, relevant docs, verification output, and self-review. Avoid passing your intended conclusion.

Treat reviewer output as evidence, not orders. Apply feedback that improves correctness, simplicity, or contract alignment. If rejecting material feedback, state why.

If subagents are unavailable, record that and perform the same reviewer checks yourself.

## 5. Verify

Run focused tests first, then repo gates.

Default when available:
- `make lint`
- `make type-check`
- `make test`

Also run extra commands when repo instructions require them, such as contract tests for public tool changes, integration tests for storage/runtime changes, agent tests for model/tool behavior, or browser checks for user-facing UI changes.

## 6. Final

Output the Final format from [OUTPUT-FORMAT.md](OUTPUT-FORMAT.md).

Final answers must be evidence-based. Do not present predictions, guesses, or unverified claims as facts. If something was not run or verified, say so. If making an inference, label it as inference.

Mark the Goal complete only after required verification passes. If verification is blocked, keep the Goal open unless the blocked threshold is met by the runtime goal rules.
