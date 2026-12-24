# GoldenHours — Debugging and Troubleshooting Guide

**Document:** `DEBUGGING.md`  
**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Applies to:** Local development, automated tests and the synthetic-data demo environment  
**Related documents:** `PRD.md`, `ARCHITECTURE.md`, `DATABASE.md`, `API.md`, `AGENTS.md`, `PLAN.md`, `FEATURES.md`, `AUTHENTICATION.md`, `INTEGRATIONS.md`, `TESTING.md`  
**Implementation status:** Guidance only. This document does not select debugging tools, authorize code changes or define production operations.

---

## 1. Purpose

This document defines a consistent, safe way to investigate, reproduce, fix and verify defects in GoldenHours.

GoldenHours coordinates emergency pre-arrival information and hospital readiness. A defect can affect more than whether a screen works: it can create duplicate incidents, expose sensitive information, misrepresent a hospital decision, or show an operational status that is not supported by evidence.

Debugging must therefore protect three things:

1. **People and information:** never expose real patient data, credentials or private operational details while investigating a defect.
2. **Workflow truth:** never make a status appear successful unless the underlying operation actually succeeded.
3. **History and accountability:** never erase or rewrite audit history to hide a defect. Correct the current state through an authorized, traceable action.

This guide is for the simulation-first prototype. A real hospital pilot requires a separate operational incident-response and support procedure approved by participating organizations.

## 2. Debugging principles

- **Reproduce before changing code.** Record the conditions and smallest reliable sequence that causes the issue.
- **Find the cause, not just the symptom.** Follow the request, business rule, persistence operation and resulting UI state.
- **Use synthetic data only.** Never copy real patient records, phone numbers, transcripts, audio or precise locations into bug reports, logs or screenshots.
- **Protect secrets.** Redact passwords, OTPs, tokens, cookies, API keys, database credentials and provider secrets.
- **Preserve evidence.** Keep relevant timestamps, request/correlation IDs, safe logs, test output and the affected build or commit.
- **Make the smallest safe change.** Avoid broad rewrites when a focused correction is sufficient.
- **Verify adjacent workflows.** A fix to one incident transition must not break cancellation, destination changes, referrals or other related transitions.
- **Do not bypass controls to make a demo pass.** Never disable authorization, validation, audit events, idempotency or tenant isolation as a debugging shortcut.
- **Document uncertainty.** If the cause is not known, state what is confirmed and what remains a hypothesis.
- **Keep simulation visibly simulated.** Debugging must not create a misleading appearance of real emergency dispatch, live hospital capacity or clinical readiness.

## 3. Scope and boundaries

### 3.1 In scope

- Local application startup and configuration issues.
- Frontend rendering, form and browser interaction defects.
- API request validation and response defects.
- Database persistence, transaction and migration issues after implementation is approved.
- Authentication, authorization and hospital-scope defects.
- Incident lifecycle, task readiness and audit-history defects.
- Mocked or sandbox integration failures.
- Reporting, KPI and timestamp-calculation defects.
- Automated test failures and build/dependency issues.

### 3.2 Out of scope

This document does not authorize or define:

- Troubleshooting a live emergency dispatch operation.
- Instructions for handling a real patient or making clinical decisions.
- Production hospital IT incident response.
- Production data repair or deletion.
- Legal, privacy-breach or regulatory notification decisions.
- Real ambulance, 112/108, hospital-system or clinical-device integrations.
- A guaranteed uptime or emergency-grade support commitment.

If a real-world pilot is later proposed, its participating institutions must define their own escalation contacts, on-call responsibilities, clinical safety procedures, data-breach response and service-level commitments.

## 4. Standard debugging workflow

Use the following sequence for each defect. Do not jump directly from a vague symptom to a code change.

### Step 1 — Capture the symptom safely

Record:
- A short, neutral title.
- Environment: local, automated test or synthetic demo.
- Application version, branch or commit where available.
- Date and time, including timezone.
- User role and synthetic hospital context.
- Page or API operation involved.
- Expected result and actual result.
- Exact reproduction steps using synthetic data.
- Request/correlation ID, if available.
- Relevant safe error message or test output.

Do not include personal data, real patient narratives, raw audio, OTP values, access tokens, passwords or secrets.

### Step 2 — Assess impact and urgency

Determine whether the defect affects:
- Confidentiality or authorization.
- Integrity of an incident or its event history.
- Correctness of a hospital decision or readiness state.
- Reporter ability to submit or correct information.
- Reliability of notifications or optional providers.
- A non-critical visual or convenience feature.

Use the severity model in Section 5. If there is a credible possibility of sensitive-data exposure, cross-hospital access or false emergency status, stop the affected demonstration workflow and treat it as Critical until investigated.

### Step 3 — Reproduce in an isolated environment

- Use the smallest synthetic fixture that reproduces the issue.
- Confirm the environment and configuration before running commands.
- Prefer a local or automated test environment over staging.
- Avoid sending real SMS, contacting real hospitals or invoking live external services.
- Do not run destructive commands against a shared or production database.
- Record whether the issue is repeatable, intermittent or not reproducible.

If the defect cannot be reproduced, collect additional safe evidence rather than guessing.

### Step 4 — Trace the operation

Follow the request across the relevant boundaries:

1. User action and client-side validation.
2. Network request and API contract.
3. Authentication, authorization and hospital scope.
4. Backend validation and domain/state-transition rules.
5. Database transaction and event-history write.
6. Background job or notification, if applicable.
7. API response and client-side state refresh.

Use request/correlation IDs to connect records. Check timestamps and environment labels. Distinguish a failed operation from a delayed UI update or failed notification delivery.

### Step 5 — Form and test a cause hypothesis

Write down:
- The observed evidence.
- The most likely cause.
- Other plausible causes considered.
- A test that would confirm or disprove the hypothesis.

Change one relevant variable at a time where practical. Do not treat correlation as proof of cause.

### Step 6 — Apply a focused correction

Before editing:
- Identify the approved requirement and affected document.
- Check whether the defect is in UI behaviour, API contract, business logic, persistence, configuration or an external adapter.
- Check whether a documentation update is needed.
- Preserve existing conventions and avoid unrelated refactoring.

For a business-rule defect, fix the authoritative backend rule rather than only hiding a UI control. For a data defect, use an approved, auditable correction path; do not silently alter historical events.

### Step 7 — Verify the correction

Run:
- The test that originally failed.
- Relevant unit and API tests.
- Integration tests for affected persistence or provider boundaries.
- Regression tests for adjacent lifecycle states and permissions.
- The appropriate end-to-end synthetic workflow.
- Formatting, lint, type and build checks required by the approved stack.

For authorization or data-integrity defects, include negative tests proving that prohibited actions remain prohibited.

### Step 8 — Record and close

Record the root cause, change made, tests run, result, remaining risks and affected version/commit. Close the defect only when its acceptance criteria are met. If a safe fix is not yet available, document the limitation and keep the defect open.

## 5. Severity and escalation

Severity describes impact, not how difficult a defect is to fix.

| Severity | Definition | Required response in prototype work |
|---|---|---|
| **Critical** | Sensitive information exposed; cross-hospital access; corrupted or duplicated authoritative incident state; unauthorized consequential action; false claim of hospital acceptance, ambulance dispatch or confirmed capacity | Stop the affected workflow/demo, do not continue using the affected data path, preserve safe evidence, notify the project owner immediately, and do not release until resolved and retested |
| **High** | Core reporter submission, hospital response, lifecycle or readiness workflow is unavailable or materially incorrect | Prioritize before other work; do not present the affected workflow as working; fix and run regression tests before demo release |
| **Medium** | Important feature is degraded but a safe, documented workaround exists; no sensitive-data or workflow-integrity boundary is breached | Record, prioritize and fix within the planned iteration; disclose the workaround where relevant |
| **Low** | Cosmetic issue, minor wording/layout defect or non-blocking convenience issue | Add to the backlog and resolve according to priority |

### 5.1 Stop conditions

Immediately stop testing or demonstrating the affected path when:
- A user can view another hospital's incident or restricted patient information.
- A public incident reference exposes private details.
- A duplicate or partial write makes the authoritative incident state uncertain.
- The application claims a hospital accepted an incident when no authorized acceptance exists.
- The application claims an ambulance was dispatched without a verified dispatch source.
- Stale or simulated facility data is represented as confirmed live availability.
- AI-generated content is treated as verified information or triggers a consequential action.
- A fix requires disabling an essential security, audit or data-integrity control.

Do not attempt an improvised production repair. The prototype must use synthetic data; any discovery involving real data must be escalated for appropriate privacy/security review.

## 6. Evidence, logs and diagnostics

### 6.1 Useful diagnostic fields

Where appropriate and safe, structured diagnostic records may include:
- Timestamp in a consistent format, with timezone or UTC convention documented.
- Environment and application version.
- Severity and event category.
- Request/correlation ID.
- API route or internal operation name.
- HTTP status or safe error code.
- Duration and retry count.
- Non-sensitive resource type and opaque internal identifier, where approved.
- Actor role and organization scope identifier, where approved and access-controlled.
- Provider name and operation outcome, without provider secrets or sensitive payloads.

### 6.2 Information that must not be logged

Do not write the following to ordinary application, browser, analytics or error-monitoring logs:
- Passwords, OTP values, reset codes or authentication secrets.
- Session cookies, bearer tokens, API keys, private keys or database credentials.
- Full patient narratives, symptom descriptions or medical history.
- Raw audio or unredacted transcripts.
- Full phone numbers, personal email addresses or unnecessary identity details.
- Precise location coordinates or address details unless a separately approved, access-restricted diagnostic need exists.
- Full request/response bodies containing sensitive fields.

Use redaction or omission before data reaches a logging system. Do not rely on manually cleaning sensitive values after they have already been recorded.

### 6.3 Safe diagnostic approach

- Prefer synthetic records and deliberately generated test identifiers.
- Inspect schemas and field names before logging objects.
- Log an allowlisted subset of fields rather than serializing entire objects.
- Restrict access to logs and define retention before any real-patient pilot.
- Do not paste raw production logs into an AI assistant or issue tracker.
- If evidence must be shared, remove sensitive values and verify the redaction before sharing.

## 7. Common troubleshooting playbooks

These playbooks describe investigation paths, not assumptions about the cause. Follow the standard workflow and consult `API.md`, `DATABASE.md`, `AUTHENTICATION.md` and `INTEGRATIONS.md` for the authoritative contract.

### 7.1 Application does not start

Check in order:
1. Confirm the correct project directory and approved startup instructions.
2. Read the first meaningful error, not only the final stack-trace line.
3. Confirm required environment variables exist without printing their secret values.
4. Confirm dependencies match the approved lockfile and runtime version.
5. Confirm required local services, such as the development database, are running.
6. Check whether a port is already in use.
7. Re-run the documented startup command and capture the safe error output.

Do not delete lockfiles, reset databases or reinstall every dependency as the first response. Identify the failing dependency or configuration first.

### 7.2 Frontend page is blank or fails to render

Check:
- Browser console for the first application error.
- Network panel for failed API requests and status codes.
- Whether the correct environment/API base URL is configured.
- Whether the page assumes data exists when the API returns an empty result.
- Whether a recent component or route change introduced a runtime error.
- Whether loading, empty and error states are handled separately.

Do not put sensitive incident data into console logs or screenshots. Verify both the failing page and its related responsive layout after a fix.

### 7.3 Reporter cannot submit an incident

Check:
1. Required fields and validation messages against `FEATURES.md` and `API.md`.
2. Whether optional questions have accidentally become mandatory.
3. Whether manual entry remains available when voice, location or AI services fail.
4. Whether the API request reaches the backend and passes validation.
5. Whether the database transaction commits both the incident and its initial event.
6. Whether a retry uses the same idempotency key and returns the existing result safely.
7. Whether the UI is incorrectly interpreting notification failure as submission failure.

Never tell the user that submission succeeded unless the backend confirms it. A failed notification after a committed incident must not erase or reverse the incident.

### 7.4 Duplicate incidents appear after a retry

Investigate:
- Whether the client reuses the intended idempotency key for the same logical submission.
- Whether the server stores and checks the key within the correct scope and retention period.
- Whether concurrent requests can both pass a check before either commits.
- Whether the database enforces the required uniqueness/transaction rules.
- Whether the client creates a new key on every network retry.

Test sequential and concurrent retries. Do not merge records based only on similar names, symptoms, phone numbers or locations. Any data correction must preserve an auditable history.

### 7.5 Hospital queue is empty or shows the wrong incidents

Check:
- The signed-in user's active hospital membership and role.
- Server-side tenant filtering and query parameters.
- Queue filters, date ranges, pagination and status mapping.
- Whether the incident was routed to that hospital or is still awaiting a decision.
- Whether a delayed refresh or stale client cache is involved.
- Whether the API response is correctly scoped before it reaches the UI.

Use at least two synthetic hospitals in regression tests. Never fix a queue issue by removing hospital-scope authorization or exposing all incidents to every staff user.

### 7.6 Hospital cannot accept or decline an incident

Check:
- Whether the actor is authenticated and has the required hospital role.
- Whether the incident is currently in a state that permits the requested transition.
- Whether another staff member has already changed the incident.
- Whether a version/concurrency check returned a conflict.
- Whether the decision and audit event are written in one transaction.
- Whether the UI is showing an old state and needs a safe refresh.

An incident submission is not acceptance. Do not change the state directly in the database to bypass the authorized decision workflow.

### 7.7 Readiness indicator is incorrect

Check:
- The approved list of required tasks for the incident/workflow.
- Whether task states and ownership are valid.
- Whether blocked, unassigned or unknown tasks are handled as specified.
- Whether the readiness summary is derived from current task records rather than stale client data.
- Whether a concurrent update was rejected or overwritten.
- Whether the UI labels the result as operational task readiness rather than clinical clearance or guaranteed capacity.

Do not mark tasks complete merely to improve a percentage. Task corrections must be authorized and recorded in task history.

### 7.8 Destination change, cancellation or non-arrival behaves unexpectedly

Check the distinct request, review and outcome states. Confirm the actor, reason, timestamp, current destination and affected hospital notifications. Check whether the system preserved previous events and access history.

GPS inactivity, loss of connectivity or a missing location update must not automatically cancel an incident or prove non-arrival. Non-arrival requires the documented follow-up and authorized review. A referral request must not be represented as a completed transfer or ambulance dispatch.

### 7.9 OTP, speech, AI, maps or notification integration fails

Check the adapter boundary and the provider's safe error code, timeout and retry outcome. Confirm the provider configuration belongs to the current environment and that secrets are not exposed.

Expected fallback behaviour:

| Integration | Expected safe fallback |
|---|---|
| OTP / SMS | Show a clear verification failure or delay; preserve the approved alternative flow; never expose the OTP |
| Speech-to-text | Allow manual text entry; retain the original reporter-provided input |
| AI summary | Retain original input; label generated text as a draft; allow correction; do not treat it as verified |
| Maps / geocoding | Allow manual location entry or correction; show unknown/approximate status honestly |
| Notifications | Keep the committed business state; record delivery separately and retry safely where supported |
| Hospital system adapter | Mark integration data unavailable or stale; use only the approved manual workflow |

Do not repeatedly retry non-idempotent operations without checking their contract. Do not use a live provider during routine automated tests.

### 7.10 Dashboard or KPI values look wrong

Check:
- Metric definition and event timestamps.
- Timezone and date-range boundaries.
- Whether the calculation uses submission, acknowledgement, acceptance or readiness timestamps correctly.
- Whether missing or incomplete timestamps are handled explicitly.
- Whether filters and denominators are consistent.
- Whether reported categories are being confused with confirmed diagnoses.
- Whether the data belongs to the authorized hospital and selected environment.

Recalculate using a small, known synthetic dataset with expected results. Do not infer clinical outcomes or claim reduced mortality from operational workflow metrics.

### 7.11 Automated tests fail unexpectedly

Check:
1. Whether the failure is deterministic or intermittent.
2. The first failing assertion and its test fixture.
3. Whether tests share mutable state or depend on execution order.
4. Whether the database or external service mock was reset correctly.
5. Whether timestamps, timezones or random identifiers make the test unstable.
6. Whether the implementation changed but the approved requirement or test expectation did not.

Do not weaken or delete a test simply to obtain a green build. If a test expectation is wrong, explain why and update it with approval and traceability to the requirement.

## 8. Database and data-integrity debugging

Database investigation requires extra care because a mistaken repair can make the incident history unreliable.

- Confirm the active environment and database connection before any query or command.
- Use read-only inspection first wherever possible.
- Use synthetic fixtures in local/test databases.
- Review transaction boundaries for incident creation, hospital decisions, task updates and lifecycle outcomes.
- Check uniqueness constraints, foreign keys, tenant ownership and version/concurrency fields.
- Compare current business state with append-only event history; investigate discrepancies rather than rewriting history.
- Check migration status and schema version before debugging application queries.
- Back up or snapshot disposable local data before an approved destructive test.
- Never run a destructive reset, migration rollback or manual update against a shared or production database without explicit authorization and a reviewed recovery plan.

If a migration or data repair is required, document the affected records/tables, preconditions, expected result, rollback/recovery approach and verification query. Real-patient data repair is outside this prototype guide and requires authorized institutional procedures.

## 9. API and browser diagnostics

For API defects, compare the actual request and response with `API.md`:
- HTTP method and route.
- Required headers and authentication context.
- Request schema and validation behaviour.
- Response schema and status code.
- Error code and safe message.
- Idempotency and version/concurrency headers or fields, where defined.
- Authorization and hospital scope.

For browser defects:
- Check console errors and failed requests.
- Confirm the UI does not infer success from a button click alone.
- Confirm a refresh displays the persisted server state.
- Check loading, empty, offline, conflict and retry states.
- Confirm sensitive values do not appear in URLs, browser storage or client logs.

A frontend-only fix is insufficient when the backend accepts an invalid state transition or exposes unauthorized data.

## 10. AI-assisted debugging rules

AI coding assistants may help explain stack traces, propose test cases or review a small code change, but they must not be treated as the source of truth.

Before sharing diagnostic material with an AI assistant:
- Remove all real patient information and secrets.
- Replace identifiers with synthetic placeholders.
- Share only the minimum relevant code or error excerpt.
- Include the expected behaviour and the approved document requirement.
- Ask for hypotheses and tests, not an unverified direct patch.

Review every proposed change. Confirm that it follows `AGENTS.md`, preserves authorization and audit controls, and passes the required tests. Never allow an AI tool to independently diagnose a patient, make a hospital decision, dispatch an ambulance, cancel an incident or alter historical events.

## 11. Defect record template

Use this template in the chosen issue tracker or project task log. The tracker itself is not selected by this document.

```text
ID:
Title:
Environment:
Build / commit:
Date and time (timezone):
Severity:
Affected feature / requirement:
User role and synthetic hospital:
Preconditions:
Steps to reproduce:
Expected result:
Actual result:
Reproducibility: Always / Intermittent / Not reproduced
Request / correlation ID:
Safe evidence:
Impact and stop conditions:
Cause hypothesis:
Confirmed root cause:
Correction made:
Tests run and results:
Regression coverage:
Remaining risks / workaround:
Documentation updated:
Status: Open / Investigating / Fixed / Verified / Closed
Reviewed by:
```

Do not place patient data, OTPs, credentials or unredacted provider payloads in this record.

## 12. Definition of fixed

A defect may be marked **Verified** only when:
- The reproduction steps no longer produce the defect.
- The underlying cause has been addressed or a clearly documented containment is approved.
- Relevant automated and manual checks pass.
- Adjacent workflows and authorization boundaries have been regression-tested.
- No audit history or sensitive data was improperly altered during the fix.
- Any affected documentation is updated.
- Remaining limitations are recorded.

A defect may be marked **Closed** after the agreed reviewer accepts the evidence. Critical and High defects require explicit review before a demo release.

## 13. Tooling and configuration decisions

The application debugging baseline follows the approved stack: Python/FastAPI server logs and debugger, SQLAlchemy/Alembic diagnostics for database work, browser developer tools for HTML/HTMX/CSS behaviour, Pytest output for backend failures and Playwright traces/screenshots for browser failures. This document intentionally does not select:
- IDE debugger or browser debugging extensions.
- Logging, metrics or error-monitoring vendors.
- Distributed tracing or log aggregation services.
- Database administration tools.
- Issue tracker or incident-management platform.
- CI provider or automated security scanners.

Prefer simple local tooling for the prototype. Any external diagnostic service must be reviewed for data handling, access controls, cost and suitability before sensitive information is sent to it.

## 14. Relationship to other project documents

- `AGENTS.md` defines the coding agent's mandatory safety, privacy and change-control rules.
- `TESTING.md` defines test levels, test cases and release acceptance.
- `API.md` defines endpoint contracts, validation and error behaviour.
- `DATABASE.md` defines data ownership, transactions, event history and persistence constraints.
- `AUTHENTICATION.md` defines identity, roles, sessions and authorization boundaries.
- `INTEGRATIONS.md` defines provider boundaries and fallback expectations.
- `ARCHITECTURE.md` defines system components, observability and failure handling.
- `PLAN.md` defines implementation phases and approval gates.

If this document conflicts with an approved product, architecture, security or API requirement, do not silently choose one. Stop the affected change, identify the conflict and request a decision. Update the relevant documents after the decision is approved.

## 15. Open decisions

The following remain open until the stack and development workflow are approved:
- Exact local startup and debugging commands.
- Logging format and correlation-ID implementation.
- Error-monitoring and tracing approach, if any.
- Database inspection and migration tooling.
- Issue tracking and defect-status workflow.
- CI failure-artifact retention.
- Prototype performance thresholds.
- Pilot-specific operational escalation and support process.

No production support commitment or emergency-grade operational readiness is implied by this document.

---

## 16. Debugging summary

GoldenHours debugging must be reproducible, evidence-based, privacy-conscious and traceable. Investigate from the user action through the API, authorization, business rules, database transaction and resulting UI state. Use synthetic data, protect logs and secrets, preserve audit history, and verify fixes with targeted and regression tests.

---

## 17. Phase 1 verification commands

After a fix, run:

```powershell
uv run --locked --prerelease disallow ruff format --check .
uv run --locked --prerelease disallow ruff check .
uv run --locked --prerelease disallow mypy src
uv run --locked --prerelease disallow pytest -v
```

