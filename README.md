# GoldenHours

**Emergency pre-arrival coordination and hospital readiness**

> GoldenHours is a simulation-first product concept for helping a reporter share structured emergency information and helping participating hospitals coordinate their pre-arrival response. It is a portfolio prototype, not a live emergency service.

## 1. Project overview

GoldenHours explores a focused coordination gap between an emergency being reported and a hospital being ready to receive the patient.

The proposed experience has two primary sides:

- **Reporter experience:** lets a patient or companion submit an emergency incident without first creating an account. The reporter can provide information through manual input, with optional voice assistance where supported. The reporter reviews and confirms the information before submission.
- **Hospital experience:** gives authenticated hospital staff an incident queue, explicit accept/decline and clarification actions, operational preparation tasks, lifecycle updates and reporting.

The platform is intended to make information handover and operational coordination clearer. It does not replace emergency services, ambulance operators, hospital emergency departments or clinical judgement.

## 2. Important safety boundary

GoldenHours is not an emergency number, ambulance-dispatch service, clinical triage system or diagnostic tool. It must not imply that an ambulance has been dispatched, a hospital has accepted an incident, or a resource is available unless the relevant authorized source has confirmed that state.

If someone may be experiencing a real emergency, they should contact the appropriate local emergency service or go to the nearest emergency department. Do not rely on this prototype for urgent care.

The MVP is intended to use synthetic data and simulated workflows only. Real-world use would require qualified hospital partners, clinical workflow validation, privacy and security assessment, legal/regulatory review, operational procedures and explicit institutional approval.

## 3. MVP scope

The initial demonstrable MVP is deliberately limited to a controlled simulation:

1. Reporter starts an incident without account registration.
2. Reporter enters and reviews the available information.
3. The system creates an incident record and records its history.
4. Synthetic participating hospitals receive an appropriately scoped alert.
5. Authorized hospital staff explicitly accept, decline or request clarification.
6. Staff coordinate operational readiness tasks and record task history.
7. The workflow supports reviewed destination-change, cancellation, referral, arrival and non-arrival outcomes.
8. Authorized users can view basic operational reports based on recorded events.

Manual input is the dependable baseline. Voice, AI summarization, maps, messaging and external integrations are optional capabilities and must not block the core workflow. AI-generated summaries, if implemented, remain drafts for human review and must not make clinical decisions.

## 4. Product principles

- **Human decisions remain authoritative:** hospital acceptance, operational verification and consequential lifecycle actions require authorized people.
- **No invented certainty:** unknown, unverified or stale information must remain clearly identified.
- **Privacy by design:** collect and display only what is needed for the workflow; protect incident information behind appropriate access controls.
- **Traceability:** consequential changes must have an attributable history.
- **Resilient fallbacks:** manual entry remains available when optional providers or device capabilities fail.
- **Small, testable scope:** begin with a modular, simulation-first product rather than building a full hospital information system or ambulance platform.

## 5. Repository documentation

The approved product and engineering documents are maintained in `docs/` and act as the source of truth for implementation.

| Document | Purpose |
|---|---|
| `docs/PRD.md` | Product problem, goals, users, scope, requirements, risks and success measures |
| `docs/DESIGN.md` | User experience, interface structure and design guidance |
| `docs/ARCHITECTURE.md` | Proposed system boundaries, components, data flow and architecture decisions |
| `docs/DATABASE.md` | Logical data model, entities, relationships, integrity and audit requirements |
| `docs/API.md` | API contract, request/response conventions and workflow operations |
| `docs/AGENTS.md` | Instructions and constraints for AI coding agents and contributors |
| `docs/PLAN.md` | Phases and implementation sequence |
| `docs/FEATURES.md` | Feature behaviour, requirements and acceptance criteria |
| `docs/AUTHENTICATION.md` | Reporter access, staff authentication, roles and authorization |
| `docs/MCP.md` | Optional Model Context Protocol integration boundaries and safeguards |
| `docs/INTEGRATIONS.md` | External integration boundaries, provider considerations and failure behaviour |
| `docs/TESTING.md` | Test strategy, critical business rules and release acceptance |
| `docs/DEBUGGING.md` | Debugging workflow, diagnostics, defect handling and privacy-safe logging |
| `docs/SETUP.md` | Approved-stack prerequisites, version verification and local setup instructions |

When documents conflict, follow the source-of-truth and approval rules in `docs/AGENTS.md`. Do not silently resolve a product, security, data or architecture conflict by guessing; raise it for review.

## 6. Technology and implementation status

The core technology stack is approved: HTML/CSS, Bootstrap, Jinja2, HTMX, Python/FastAPI, PostgreSQL, SQLAlchemy, Alembic, Pytest and Playwright. Hosting, identity/OTP, speech, AI, maps, messaging and deployment providers remain undecided. Exact compatible dependency versions and verified setup commands must be recorded in `docs/SETUP.md`.

This README intentionally does not duplicate install commands, environment-variable names, database commands or deployment steps. Those verified instructions belong in `docs/SETUP.md`; no dependencies have been installed and no application has been implemented as part of this documentation update.

**Current project stage:** documentation and planning. Approval of documentation does not by itself authorize implementation, provider registration, paid services, production deployment or use of real patient information.

## 7. Development workflow

Before implementation begins:

1. Review the approved documents in `docs/`.
2. Resolve outstanding product, security, provider and prototype-scope decisions; the core technology stack is already approved.
3. Complete `docs/SETUP.md` for the selected stack and local environment.
4. Confirm the repository structure, development commands and environment configuration.
5. Break the approved plan into small tasks with clear acceptance criteria.

During implementation:

- Work on one approved task at a time.
- Read the relevant requirements before changing code.
- Keep business rules on the trusted backend rather than relying on frontend state.
- Use synthetic fixtures and mock external providers in development and automated tests.
- Add or update tests for each behaviour change.
- Do not commit credentials, tokens, real patient information or sensitive logs.
- Update project documentation when an approved decision or implemented behaviour changes.
- Report changed files, checks run, results, known limitations and the next proposed task.

AI coding agents must follow `docs/AGENTS.md`. Planning and review should precede code changes; agents must not invent requirements or silently expand scope.

## 8. Data and privacy for the prototype

Use fictional people, contact details, facilities and incident narratives in development, tests, screenshots and demonstrations. Keep secrets in local environment configuration or an approved secret manager, never in source control. Avoid retaining raw audio or unnecessary sensitive information. Logs and analytics must not contain full patient narratives, authentication secrets or unnecessary precise location data.

Any future pilot involving real information requires a separate approved data-protection and operational plan. The prototype's controls and test results must not be presented as proof of production or regulatory readiness.

## 9. Roadmap at a glance

The detailed sequencing and dependencies are in `docs/PLAN.md`. At a high level:

1. Complete documentation and open decisions.
2. Approve the stack and establish the development foundation.
3. Implement the core domain model and synthetic data.
4. Build reporter intake and incident submission.
5. Build the authenticated hospital queue and explicit response workflow.
6. Add readiness tasks and incident lifecycle handling.
7. Add operational reporting and quality checks.
8. Prepare a clear, safe portfolio demonstration.
9. Treat any real-world pilot discovery as a separate, gated activity.

## 10. Contribution and change expectations

This project is being developed with a documentation-first, approval-gated workflow. Before changing a requirement, schema, API contract, security boundary or architecture decision:

- identify the affected document(s);
- explain the reason and impact;
- propose the smallest safe change;
- obtain approval where the workflow requires it;
- update related tests and documentation alongside implementation.

Do not represent simulated hospitals, alerts, acceptance, readiness or integrations as live operational services.

## 11. Project status

GoldenHours is currently a planned portfolio prototype. The documentation set is being completed one document at a time. The local setup guide and final technology decisions remain outstanding. No claim of live hospital connectivity, ambulance dispatch, clinical validation or emergency-service availability should be made.
