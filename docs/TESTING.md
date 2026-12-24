# GoldenHours — Testing Strategy

**Document status:** Draft for founder approval
**Version:** 0.1
**Last updated:** 24 December 2026
**Implementation status:** Testing specification pending consolidation; no tests are authorized by this placeholder.

---

## 1. Purpose

This canonical document is reserved for the GoldenHours testing strategy. Detailed testing requirements currently exist in ARCHITECTURE.md, API.md and DEBUGGING.md. Consolidated testing content must be approved before implementation.

## 2. Source documents

- ARCHITECTURE.md — testing strategy and safety/security tests.
- API.md — API test scenarios.
- DEBUGGING.md — debugging verification and test-failure guidance.

---

## 3. Phase 1 baseline checks

- Format check: `uv run --locked --prerelease disallow ruff format --check .`
- Lint: `uv run --locked --prerelease disallow ruff check .`
- Type check: `uv run --locked --prerelease disallow mypy src`
- Tests: `uv run --locked --prerelease disallow pytest -v`


