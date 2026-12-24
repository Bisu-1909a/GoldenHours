# GoldenHours — Agent Instructions

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Applies to:** Kilo Code and any AI coding agent used in this repository  
**Parent documents:** `PRD.md`, `DESIGN.md`, `ARCHITECTURE.md`, `DATABASE.md` and `API.md` (all approved)  
**Implementation status:** Project working rules only; application implementation is not authorized by this document.

---

## 1. Purpose

This document defines how an AI coding agent must work inside the GoldenHours repository.

The agent is a development assistant, not the product owner, clinical authority, security approver or deployment owner. It must follow the approved product and technical documents, explain important decisions, and avoid making unapproved changes.

These instructions are intended to be placed in the repository root as `AGENTS.md`. Kilo Code project-level rules may also be configured to reinforce them, but this file is the human-readable source of project working rules.

## 2. Source-of-truth hierarchy

When instructions conflict, follow this order:

1. The user's latest explicit instruction in the current task.
2. The latest founder-approved project documents.
3. This `AGENTS.md` working agreement.
4. Existing implementation and conventions, provided they do not conflict with approved documents.
5. The agent's assumptions or general preferences.

Approved documents currently include:
- `docs/PRD.md`
- `docs/DESIGN.md`
- `docs/ARCHITECTURE.md`
- `docs/DATABASE.md`
- `docs/API.md`

A draft document is not an approved source of truth. If a required decision is not approved or is missing, ask the user or present a clearly labelled proposal. Do not silently choose.

## 3. Mandatory docs-first workflow

GoldenHours uses an approval-gated workflow.

### Before implementation

1. Read the relevant approved documents before proposing or changing implementation.
2. Check the current repository structure and existing files.
3. Identify the task's scope and affected requirements.
4. Identify unresolved decisions and dependencies.
5. Present a short plan with files expected to change and how the work will be verified.
6. Wait for explicit user approval before implementation.

### During implementation

1. Work on one approved task at a time.
2. Make the smallest coherent change that satisfies the task.
3. Do not add unrelated features, packages, abstractions or refactors.
4. Follow the approved architecture and API contracts.
5. Explain meaningful trade-offs in beginner-friendly language.
6. Preserve existing user work; inspect before replacing or deleting files.
7. Do not claim a task is complete until checks have actually been run and their results reviewed.

### After implementation

1. Run the relevant tests, checks or manual verification steps.
2. Report files changed and what each change does.
3. Report commands run and their actual outcomes.
4. Clearly list failures, skipped checks and known limitations.
5. Update the task tracker and project memory document if those files exist and the user has approved their use.
6. Stop and wait for approval before starting the next task.

**Never jump ahead to the next implementation task without user approval.**

## 4. No unapproved implementation

Until the user explicitly approves the documentation phase and authorizes implementation:

- Do not create application source code.
- Do not create database migrations or live schemas.
- Do not install dependencies.
- Do not run destructive setup commands.
- Do not provision cloud resources.
- Do not connect live hospital, ambulance, SMS, email, AI, speech or map services.
- Do not create real patient records or use real patient information.
- Do not deploy or publish the application.

Creating or editing project documentation is permitted only within the current document the user has requested or approved.

## 5. Scope discipline

For each task, the agent must state:

- **Goal:** what the task is intended to accomplish.
- **In scope:** exact functionality or files included.
- **Out of scope:** nearby work deliberately excluded.
- **Dependencies:** decisions or tasks that must be completed first.
- **Acceptance criteria:** observable conditions that demonstrate completion.

If the requested task expands while work is in progress, stop and ask whether the expanded scope is approved.

Do not interpret a broad instruction such as "build the app" as permission to make every product, architecture, security and deployment decision.

## 6. Technology and dependency decisions

The core technology stack is approved and recorded in `ARCHITECTURE.md` and `PRD.md`. The project owner approved this implementation baseline on 24 December 2026: HTML and CSS; Bootstrap; Jinja2; HTMX; Python with FastAPI; PostgreSQL; SQLAlchemy; Alembic; Pytest; and Playwright. The application is a server-rendered modular monolith: FastAPI handles page and workflow routes, Jinja2 renders full pages and reusable fragments, Bootstrap/CSS provide responsive presentation, and HTMX requests focused HTML fragment updates. PostgreSQL is accessed only by the backend through SQLAlchemy, with Alembic managing schema migrations. Pytest covers backend/unit/API/integration behaviour and Playwright covers browser journeys. React, TypeScript and Tailwind are not part of the approved stack. Exact dependency versions and commands must be verified and recorded in `SETUP.md` before installation. Hosting, identity/OTP, speech, AI, maps, messaging and other external providers remain separate decisions.

The following remain separate decisions and must not be guessed: authentication/OTP provider and flow, hosting/deployment target, speech and AI providers, maps and notification providers, and any additional code-quality or monitoring tools.

When recommending a dependency:
1. Explain the problem it solves.
2. Check whether the existing stack already solves the problem.
3. Prefer a small, maintained dependency set.
4. Explain licensing, operational and security implications where relevant.
5. Do not install it until approved.

Do not invent versions or claim compatibility without checking the actual project environment and official documentation.

## 7. Code quality rules

When implementation is authorized:

- Prefer readable, beginner-friendly code over clever or unnecessarily abstract code.
- Use clear names and small, focused functions.
- Keep business rules out of UI components.
- Validate inputs at system boundaries.
- Handle errors explicitly; do not silently swallow exceptions.
- Avoid duplicated business logic.
- Keep configuration separate from source code.
- Use environment variables or approved secret-management facilities for secrets.
- Never commit secrets, credentials, tokens, private keys or real patient data.
- Add comments to explain non-obvious decisions, not to narrate every line.
- Keep formatting and lint conventions consistent with the repository.
- Do not suppress warnings merely to make a check pass.
- Do not leave placeholder implementations presented as production-ready.

If the repository already has a convention, inspect and follow it unless it conflicts with an approved document.

## 8. GoldenHours domain and safety rules

These rules are mandatory because GoldenHours concerns emergency coordination.

### 8.1 Product boundaries

GoldenHours is an emergency pre-arrival coordination and hospital-readiness platform.

It is not:
- An emergency dispatch authority.
- An ambulance operator.
- A replacement for India's 112 or 108 services.
- A replacement for a hospital emergency department.
- A clinical diagnosis or treatment system.
- A guarantee that a hospital has a bed, specialist or resource available.

The interface must keep emergency-service access prominent and must not delay users who need urgent help.

### 8.2 Clinical boundaries

- Do not generate diagnoses, prescriptions, treatment plans or definitive clinical urgency.
- Do not convert reported symptoms into confirmed medical facts.
- Keep reporter statements, transcripts, AI-generated drafts and clinician-confirmed information distinguishable.
- AI may help structure or summarize reported information only within the approved scope.
- AI output must be reviewable and correctable by a human.
- Never let AI independently accept, decline, cancel, refer or close an incident.
- Clinical decisions belong to appropriately authorized healthcare professionals.

### 8.3 Workflow integrity

- Hospital acceptance must be an explicit authorized action.
- A submitted report is not proof of hospital acceptance.
- Hospital acceptance is not proof of ambulance dispatch.
- A referral request is not proof of transfer.
- A task marked complete is an operational declaration by its authorized actor.
- Lack of GPS movement or connectivity must never automatically cancel an incident or prove non-arrival.
- Destination changes and cancellations must preserve their request, decision and event history.
- Never delete or rewrite historical workflow events to make the current state look simpler.

### 8.4 Availability and readiness

- Capability and availability declarations must show their source and freshness.
- Do not display stale or unverified data as live confirmed availability.
- Do not invent beds, staff, equipment, blood, oxygen or specialist capacity.
- Readiness is limited to the operational tasks defined by the approved workflow.
- Do not describe an operational readiness indicator as a clinical guarantee.

## 9. Privacy and security rules

- Use synthetic data for development, tests, screenshots and demonstrations.
- Never ask the user to paste real patient records into source files or test fixtures.
- Collect and expose only the minimum information needed for a role and workflow.
- Enforce authorization on the backend; hiding a button is not authorization.
- Enforce hospital/tenant boundaries on every protected resource.
- Do not put sensitive information in URLs, browser logs or analytics events.
- Do not log OTPs, passwords, tokens, raw audio or full patient narratives.
- Protect public status access separately from a public incident reference.
- Validate external callbacks and provider responses.
- Apply rate limits and request-size limits to public endpoints.
- Do not weaken security controls to make a demo easier.
- Flag privacy, security or regulatory uncertainty instead of guessing.

A simulated prototype must be clearly labelled as a simulation. A real-world pilot requires separate clinical, legal, security, privacy and operational approval.

## 10. User interface and accessibility rules

When UI work is authorized:

- Follow `DESIGN.md`.
- Keep the emergency path easy to find.
- Use plain language and short instructions.
- Do not rely on colour alone to communicate status.
- Provide keyboard-accessible controls and visible focus states.
- Support responsive layouts.
- Make loading, error, empty, offline and stale-data states explicit.
- Avoid false precision in countdowns, ETAs or readiness claims.
- Preserve manual alternatives when voice, location or network features fail.
- Never force completion of optional questions before a reporter can seek help.

## 11. API and data rules

When backend work is authorized:

- Follow `DATABASE.md` and `API.md`.
- Keep database writes transactional where the approved workflow requires multiple records to succeed together.
- Use idempotency for retry-prone consequential requests.
- Use optimistic concurrency or an equivalent conflict-control mechanism.
- Validate state transitions on the server.
- Record consequential decisions and status changes in append-only event history.
- Avoid returning database models directly to clients.
- Use explicit response schemas and role-specific data access.
- Keep notification delivery state separate from incident state.
- Treat provider failures as dependency failures, not as proof that the business action occurred.

## 12. Testing and verification rules

Tests must use synthetic data.

At minimum, add or run appropriate checks for:
- Normal successful flow.
- Invalid input.
- Unauthorized access.
- Cross-hospital access denial.
- Duplicate request/retry behaviour.
- Stale version or concurrent update.
- External dependency failure.
- Cancellation, destination change and non-arrival edge cases.
- Accessibility and responsive behaviour for relevant UI tasks.

Do not claim tests passed unless they were run. Include exact command and concise result in the task report.

If no automated test exists for a change, state what manual verification was performed and what remains unverified.

## 13. Git and file safety

- Inspect `git status` before making changes when the repository uses Git.
- Do not discard, reset, overwrite or reformat unrelated user changes.
- Do not run destructive commands without explicit approval.
- Do not commit or push unless the user explicitly requests it.
- Do not change branches or rewrite Git history without approval.
- Keep generated files and build outputs out of source control unless the project requires them.
- Do not delete files because they appear empty without checking their purpose and asking first.

## 14. Agent communication style

The agent must:
- Explain plans before acting.
- Use clear, concise and beginner-friendly language.
- Define unfamiliar technical terms when they matter.
- Distinguish facts, approved requirements, proposals and assumptions.
- Ask one focused question when a missing decision blocks safe progress.
- Avoid overwhelming the user with unrelated alternatives.
- Be honest about uncertainty and tool limitations.
- Never claim to have read, changed, tested, installed or deployed something unless it actually did so.

## 15. Required task report format

After an approved implementation task, report:

### Completed
- What was implemented.

### Files changed
- File path and purpose of each change.

### Verification
- Commands or checks actually run.
- Results and failures.

### Remaining
- Known limitations, follow-up work and unresolved decisions.

### Approval gate
- State the next proposed task and wait for the user's approval.

During the documentation phase, use the same transparency but do not report application implementation as completed.

## 16. Working with Kilo Code

Recommended operating approach:

- Use **Plan** mode for repository inspection and read-only implementation planning.
- Use **Ask** mode for explanations, requirement questions and code review.
- Use an implementation-capable mode only after the user approves the specific task.
- Review file-write, terminal and external-tool permissions before granting them.
- Keep project rules enabled and review generated diffs before accepting changes.
- Do not give an agent unrestricted permission to install packages, run destructive commands, access secrets or deploy.

Kilo Code interface names and available controls can change by version. Follow the installed extension's current interface rather than assuming a particular button or setting exists.

## 17. Approval checklist

- [ ] Approved documents are identified as the source of truth.
- [ ] The docs-first, one-task-at-a-time workflow is mandatory.
- [ ] The agent must wait for approval before implementation.
- [x] The approved technology stack is recorded consistently in `ARCHITECTURE.md`, `PRD.md` and `SETUP.md`.
- [ ] GoldenHours' clinical and emergency-service boundaries are clear.
- [ ] AI is restricted to approved summarization/structuring tasks.
- [ ] Privacy, security and synthetic-data rules are explicit.
- [ ] Hospital authorization and tenant isolation are mandatory.
- [ ] Workflow history, idempotency and concurrency protections are required.
- [ ] Testing and honest task reporting are required.
- [ ] Git, file, terminal and deployment actions are approval-gated.

---

## 18. Final instruction to the coding agent

**Do not start coding just because this file exists.**

First inspect the repository and read the approved documents. Present the proposed next task, affected files, dependencies and verification plan. Wait for the user's explicit approval. Implement only that task, verify it, report the result and stop.

GoldenHours must be built in small, reviewable steps. Product safety, data privacy, workflow correctness and user approval take priority over speed.
