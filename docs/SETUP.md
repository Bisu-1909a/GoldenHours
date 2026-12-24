# GoldenHours — Development Setup Guide

> **Status:** Draft for review  
> **Project stage:** Documentation and planning  
> **Important:** The core technology stack is approved. Python 3.12.10, PostgreSQL 19.0 and `uv` are verified. Exact compatible package pins and the stable Python database-driver compatibility remain to be verified before installation. Hosting, identity/OTP, speech, AI, maps, messaging and deployment providers remain undecided.

## 1. Purpose

This document describes how to prepare the GoldenHours development environment using the approved stack, while keeping provider and deployment choices explicitly separate.

GoldenHours is an emergency pre-arrival coordination and hospital-readiness platform. The first implementation is intended to be a **simulation-first MVP** using synthetic data. It is not an emergency dispatch service, ambulance operator, clinical decision-support system, or replacement for emergency services.

## 2. Current project status

At the time this guide is drafted:

- Product and technical planning documents have been prepared for review.
- No application implementation is assumed to exist.
- The core frontend, backend, database, ORM, migration and testing technologies are approved; external providers, hosting and deployment remain subject to separate approval.
- The first demonstrable version should work with synthetic patients, incidents, hospitals, facility capabilities, and readiness tasks.
- Real hospital or emergency-service integrations are outside the initial local-development setup.

Do not treat example technologies mentioned in other planning documents as final decisions unless they have been explicitly approved.

## 3. Decisions required before installation

The project owner must approve the following before dependencies are installed or application code is generated.

| Area | Approved choice / remaining decision | Status |
|---|---|---|
| Page structure | HTML | Approved |
| Styling | CSS + Bootstrap | Approved |
| Templates | Jinja2 | Approved |
| Dynamic page updates | HTMX | Approved |
| Backend | Python + FastAPI | Approved; Python runtime 3.12.10 verified on Windows |
| Database | PostgreSQL | Approved; PostgreSQL server 19.0 installed and connection verified |
| ORM and migrations | SQLAlchemy + Alembic | Approved; stable Python driver compatibility with PostgreSQL 19.0 still to verify |
| Backend tests | Pytest | Approved |
| Browser tests | Playwright | Approved |
| Dependency management | `uv` | Approved |
| Project manifest | `pyproject.toml` | Approved |
| Lockfile | `uv.lock` | Approved |
| Virtual environment | `.venv` | Approved |
| Runtime versions | Python 3.12.10 and PostgreSQL 19.0 | Verified; package pins still to verify |
| Authentication | Demo authentication and production direction | Open; separate approval required |
| Hosting/deployment | Provider and deployment target | Open; deferred |
| External providers | Maps, OTP/SMS, speech, AI and notifications | Open; deferred |

Verify mutually compatible stable versions against official project documentation, record exact versions and commands in this document, and pin dependencies with the selected Python package manager and lockfile before installation.

## 4. Prerequisites

The approved stack requires the following baseline tools; exact versions must be recorded after compatibility verification:

- A supported desktop operating system.
- Visual Studio Code.
- Kilo Code installed and configured in VS Code.
- Git installed and configured.
- Access to the GoldenHours project repository or local project folder.
- A terminal suitable for the selected runtimes and tools.

Additional runtimes, database software, containers, or command-line tools must be listed here only after the stack is approved.

## 5. Repository structure

The initial repository should keep documentation separate from implementation. The following is a logical target structure, not a claim that every directory or file already exists:

```text
GoldenHours/
├── docs/
│   ├── PRD.md
│   ├── DESIGN.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE.md
│   ├── API.md
│   ├── AGENTS.md
│   ├── PLAN.md
│   ├── SETUP.md
│   ├── FEATURES.md
│   ├── AUTHENTICATION.md
│   ├── MCP.md
│   ├── INTEGRATIONS.md
│   ├── TESTING.md
│   ├── DEBUGGING.md
│   └── README.md
├── [implementation directories to be decided]
└── README.md
```

The root `README.md` should provide the project entry point. The documentation index should link to the approved documents under `docs/`. Keep the implementation layout aligned with the approved architecture rather than creating directories speculatively.

## 6. Initial local setup sequence

After the technology decisions are approved, follow this sequence:

1. Create or open the GoldenHours project repository.
2. Confirm the repository contains the approved documentation.
3. Install only the verified Python runtime, PostgreSQL development/runtime requirements and approved development tools after reviewing the exact commands.
4. Initialize the FastAPI modular monolith and its Jinja2 template/static asset structure; do not create a separate SPA frontend.
5. Configure the local database and apply version-controlled migrations, if applicable.
6. Add environment-variable templates containing names and safe placeholders only.
7. Seed the development environment with synthetic demo data.
8. Start FastAPI and the local PostgreSQL service using the verified commands documented in this guide.
9. Run formatting, linting, type checks, automated tests, and a basic application health check.
10. Record verified setup commands and troubleshooting notes in this guide.

Do not proceed to a later step if a required earlier step fails. Resolve the issue and verify the result first.

## 7. Environment configuration and secrets

When configuration is introduced:

- Commit an `.env.example` or equivalent template containing variable names and non-secret placeholders.
- Keep real credentials, API keys, signing secrets, database passwords, and tokens out of Git.
- Use separate configuration for local development, testing, staging, and production.
- Do not place real patient information in local configuration or demo fixtures.
- Document each variable's purpose, whether it is required, and which environment uses it.
- Fail safely when a required configuration value is missing; never silently substitute a production credential or endpoint.

The exact variable names must be documented only after the relevant providers and implementation choices are approved.

## 8. Synthetic development data

The initial local environment must use fictional data.

Synthetic fixtures may represent:

- Reporter and patient profiles.
- Emergency incidents and reported symptoms.
- Hospitals and their declared capabilities.
- Time-stamped facility availability.
- Hospital users and roles.
- Acceptance, decline, clarification, and destination-change events.
- Readiness tasks and task ownership.
- Referrals, notifications, and operational reporting events.

Use clearly fictional names and reserved/example contact details. Never copy identifiable patient data from a real hospital, ambulance service, or individual into development fixtures.

Demo data must not imply that a real hospital has accepted an incident, that an ambulance has been dispatched, or that a real bed, clinician, medicine, or resource is available.

## 9. Local development safety rules

- The reporter's emergency intake must not require account creation as a prerequisite.
- A public incident reference must not act as authorization to view sensitive patient information.
- Incident submission, hospital acceptance, ambulance dispatch, and patient arrival are distinct states.
- GPS inactivity must not automatically cancel an incident.
- Cancellation and destination changes must be handled as explicit, auditable workflow events.
- AI-generated summaries are drafts for human review, not verified clinical facts or diagnoses.
- Facility capability and availability information must carry an update time and must not be presented as guaranteed real-time truth.
- Development integrations must be mocked or sandboxed unless explicitly approved.
- Do not send test alerts to real emergency services, hospitals, patients, or ambulance operators.

## 10. Verification checklist

The environment is ready for implementation when all applicable items below are verified:

- [ ] Approved technology decisions are recorded.
- [ ] Required runtimes and tools are installed at supported versions.
- [ ] Repository structure matches the approved architecture.
- [ ] Dependency manifests and lockfiles are present where applicable.
- [ ] Local configuration is documented without exposing secrets.
- [ ] Database connection and migrations work, if a database is part of the stack.
- [ ] Synthetic seed data can be loaded and reset safely.
- [ ] FastAPI can render a Jinja2 page and HTMX fragment against the local development environment.
- [ ] Health checks succeed.
- [ ] Formatting, linting, type checks, and baseline tests run successfully.
- [ ] No real patient data or production credentials are present.
- [ ] External services are mocked or safely sandboxed.

## 11. Troubleshooting

For setup failures:

1. Read the complete error message and identify the failing command or service.
2. Check the documented runtime and dependency versions.
3. Confirm required environment variables are present and correctly named.
4. Confirm local services are running and reachable.
5. Check whether a migration or seed step failed before retrying.
6. Avoid deleting databases, lockfiles, or project files as a first response.
7. Make one controlled change at a time, then rerun the failed verification.
8. Record a reproducible fix in `DEBUGGING.md` when it is likely to recur.

Never paste secrets, access tokens, or real patient data into debugging logs or AI prompts.

## 12. Kilo Code workflow

Use Kilo Code in accordance with `AGENTS.md`:

- Use planning or read-only assistance to inspect the repository and propose the next implementation task.
- Ask for an explanation when a setup command or configuration is unclear.
- Do not authorize broad file changes, dependency installation, migrations, or external service configuration without reviewing the proposed changes.
- Implement one approved task at a time.
- Review changed files and run the relevant checks after each task.
- Update the project task record and memory/progress notes as defined by the project workflow.

Kilo Code must treat the approved documentation as the source of truth and must not invent missing product or technical decisions.

## 13. Remaining setup verification after stack approval

Before this guide is used as an executable setup manual, update it with:

- Exact runtime and tool versions.
- Official installation references where useful.
- Exact repository initialization and dependency installation commands.
- Exact local start, stop, test, lint, and build commands.
- Database creation, migration, reset, and synthetic seed commands.
- Environment-variable reference with safe example values.
- Mock/sandbox setup for any approved external integration.
- Expected successful output for the main verification steps.

Every command must be tested in the intended development environment before being described as verified.

## 13.1 Approved dependency manager and database driver verification

### 13.1.1 Dependency manager: uv

`uv` is the approved Python dependency manager for GoldenHours.

Install `uv` on Windows PowerShell using the official command:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify the installation:

```powershell
uv --version
```

How `uv` manages the project:

- `pyproject.toml` is the project manifest. It records project metadata, declared dependencies and tool configuration.
- `uv.lock` is the lockfile produced by `uv`. It records the exact resolved dependency set for reproducible installs.
- `.venv` is the local virtual environment created and used by `uv` for the project.

Common `uv` commands are documented here as intended workflow commands. They are not claims that a project has already been initialized:

```powershell
uv init
uv add <package>
uv lock
uv sync
uv run <command>
```

No dependency pins are recorded in this document yet. Exact package versions and compatibility must be verified before they are added to `pyproject.toml` and `uv.lock`.

### 13.1.2 Database driver verification

PostgreSQL server 19.0 is installed and its connection has been verified. Python 3.12.10 is verified on Windows.

The stable Python database driver for PostgreSQL with this runtime and server combination must still be verified before dependency installation. Do not assume a driver name or version, and do not claim compatibility until it has been checked against official documentation and tested in the local environment.

## 13.2 Dependency compatibility and installation planning

### 13.2.1 Approved baseline

- Python runtime: 3.12.10.
- PostgreSQL server: 19.0.
- Dependency manager: `uv`.

### 13.2.2 Proposed runtime dependencies

The following Python packages are proposed for the approved stack. Exact version pins are intentionally not recorded until compatibility is verified and approved:

- FastAPI
- Uvicorn
- Jinja2
- SQLAlchemy
- Alembic
- Psycopg 3 with binary extra

### 13.2.3 Proposed development dependencies

The following Python packages are proposed for development and testing. Exact version pins are intentionally not recorded until compatibility is verified and approved:

- Pytest
- HTTPX
- Playwright

### 13.2.4 Database driver compatibility

Psycopg 3.4 documentation confirms support for Python 3.11–3.15 and PostgreSQL 10–19. This supports the approved Python 3.12.10 and PostgreSQL 19.0 combination, but it does not by itself verify installation, connection behaviour, or production suitability in this repository. Stable package releases should be used; prereleases should be avoided.

### 13.2.5 Lockfile and frontend technologies

- `uv.lock` records the exact resolved dependency versions once dependencies are approved and installed through `uv`.
- Bootstrap and HTMX are frontend technologies delivered to the browser. They are not Python dependencies and are not installed through `uv`.
- Playwright browser installation is a separate setup step from Python package installation and is deferred until browser testing begins.

The local `.venv` has already been created using Python 3.12.10 and the approved dependencies have been installed from `uv.lock`. No additional dependency installation is required for this baseline.

## 14. Related documents

- `PRD.md` — product requirements and scope.
- `DESIGN.md` — user experience and interface design.
- `ARCHITECTURE.md` — system boundaries and technical structure.
- `DATABASE.md` — logical data model and data-handling rules.
- `API.md` — API contract.
- `AGENTS.md` — AI coding-agent and repository working rules.
- `PLAN.md` — phased implementation plan.
- `FEATURES.md` — feature definitions and acceptance criteria.
- `AUTHENTICATION.md` — authentication and authorization approach.
- `MCP.md` — optional Model Context Protocol integration boundaries.
- `INTEGRATIONS.md` — external integration boundaries.
- `TESTING.md` — testing strategy and release checks.
- `DEBUGGING.md` — troubleshooting and diagnosis guidance.
- `README.md` — project entry point and documentation index.

---

---

## 15. Phase 1 development tooling

Approved baseline:

- Ruff: `0.17.8`
- mypy: `2.5.0`

Commands:

```powershell
uv sync --locked --prerelease disallow
uv run --locked --prerelease disallow ruff format --check .
uv run --locked --prerelease disallow ruff check .
uv run --locked --prerelease disallow mypy src
uv run --locked --prerelease disallow pytest -v
uv run --locked --prerelease disallow uvicorn goldenhours.main:app --reload
```

The application health endpoint remains `GET /health`. No database, authentication, templates, or business logic are included in this phase.

