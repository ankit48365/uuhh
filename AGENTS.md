# AGENTS.md

## Repository Purpose

This repository contains small Python utility modules.

Structure:

- Source code: src/
- Tests: tests/

---

## Agent Workflow Rules

- Do not push directly to main.
- Create a branch per issue:

  codex/issue-<issue-number>-<short-description>

- Keep changes small and scoped to the issue.
- Do not add unnecessary dependencies.
- Follow issue acceptance criteria exactly.
- If requirements are unclear, proceed with a reasonable assumption and document it in the PR.


- Keep changes small and scoped to the issue.
- Do not add unnecessary dependencies.
- Follow issue acceptance criteria exactly.
- If requirements are unclear, proceed with a reasonable assumption and document it in the PR.

---

## Python Standards

- Python >= 3.11
- Use type hints and docstrings.
- Prefer simple, readable functions.
- Raise clear errors for invalid inputs.
- Do not introduce external packages unless explicitly required.

---

## Environment Setup (uv required)
This repository uses uv for dependency management.
The repository must already contain:

- pyproject.toml
- uv.lock

### Verify tools (must pass)

Run:

    uv run pytest --version
    uv run coverage --version
    uv run pylint --version

If any command fails:
- Stop and report the failure with full output.
- Do not proceed to testing or PR creation.

#### Use these commands for validation:
```
    uv run pytest -q
    uv run pytest --cov=src --cov-report=term-missing
    uv run coverage run -m pytest
    uv run coverage report -m
    uv run pylint src
```
Do not use pip.
Do not install dependencies globally.
Do not run uv init unless pyproject.toml is missing.
Do not run uv add unless the issue explicitly requires changing project dependencies.
All commands must succeed before the PR is considered ready.

---

## Dependency Changes

Do NOT add or modify dependencies unless the GitHub issue explicitly requires it.

If required:
- Use: uv add <package>
- Run: uv lock
- Ensure pyproject.toml and uv.lock are updated in the PR
- Mention the dependency change in the PR summary


## Testing Rules

- Use pytest
- Place tests in tests/
- Cover:
  - normal cases
  - edge cases
  - invalid inputs
- All tests must pass

---

## README Badge Rules

When Python code, tests, or lint-related files change:

1. Run validation commands.
2. Extract:
   - coverage percentage
   - pylint score
3. Update README.md badges using actual results.

### Badge formats

Coverage:
![coverage](https://img.shields.io/badge/coverage-<PERCENT>%25-<COLOR>)

Pylint:
![pylint](https://img.shields.io/badge/pylint-<SCORE>-<COLOR>)

### Color thresholds

Coverage:
- >= 90 → brightgreen
- 75–89 → yellow
- < 75 → red

Pylint:
- >= 9.00 → brightgreen
- 7.00–8.99 → yellow
- < 7.00 → red

### Rules

- Never guess values
- Do not update badges if validation failed
- If validation fails, mark task as blocked

---
## Pull Request Creation

Do NOT use the `gh` CLI.

Create pull requests using the GitHub integration available in the environment.

## Pull Request Requirements

Every PR must include:

- Summary of changes
- Linked issue
- Tests added or updated
- Test, coverage, and pylint results
- Assumptions made

---

## Completion Policy

Do NOT mark PR as ready if:

- Environment setup failed
- Any validation command failed
- Tests are missing
- README badges are not updated (when required)

---

## Human Review

A human must review and approve every PR before merge.


