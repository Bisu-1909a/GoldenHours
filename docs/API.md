# GoldenHours — API Specification

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Parent documents:** `PRD.md`, `DESIGN.md`, `ARCHITECTURE.md` and `DATABASE.md` (all approved)  
**Implementation status:** API contract only; no endpoints, backend code or application code are authorized.

---

## 1. Purpose and scope

This document defines the proposed application programming interface (API) between the GoldenHours web clients and the backend.

It describes:
- API conventions and versioning.
- Public reporter and incident-status access.
- Hospital staff authentication and authorization expectations.
- Incident intake and submission.
- Hospital review and decisions.
- Preparation tasks.
- Facility capability declarations.
- Destination-change, cancellation, non-arrival and referral workflows.
- Notifications and operational reports.
- Validation, errors, idempotency, concurrency and security requirements.

The approved implementation uses FastAPI with server-rendered Jinja2 pages and HTMX interactions. Browser-facing page routes return complete HTML pages; HTMX routes return narrowly scoped HTML fragments for in-page updates. JSON endpoints are reserved for machine-to-machine integrations, provider callbacks, or explicitly documented client needs. All routes use HTTPS outside local development, and all business rules, validation, authentication and authorization remain server-side. This document is a logical contract, not executable code; it does not require a separate React/SPA frontend.

## 2. API design principles

1. **Backend is authoritative.** Clients request actions; the backend validates and records them.
2. **No clinical decision endpoints.** The API does not diagnose, prescribe or assign definitive clinical urgency.
3. **Explicit human decisions.** Hospital acceptance, decline, task completion and workflow closure require authorized actions.
4. **Hospital scope on every protected request.** Authorization is enforced server-side.
5. **Minimum necessary response.** Return only fields needed by the requesting role and screen.
6. **Consistent errors.** Use predictable error codes and safe messages.
7. **Safe retries.** Support idempotency for operations that may be repeated after network failures.
8. **Concurrency protection.** Prevent stale clients from overwriting newer decisions.
9. **Provenance preserved.** Reporter text, transcript, AI draft and verified values remain distinguishable.
10. **External services are optional.** Speech, AI, maps and messaging failures must not silently discard an incident.

---

## 3. API conventions

### 3.1 Base path and versioning

Proposed base path:

`/api/v1`

All application endpoints should be versioned. A breaking contract change requires a new API version or a documented migration plan.

### 3.2 Transport and format

- HTTPS for all non-local environments.
- JSON request and response bodies unless a future approved upload endpoint requires another content type.
- UTF-8 encoding.
- UTC timestamps in ISO 8601 format.
- Opaque identifiers for internal resources.
- Public incident references are separate from authorization credentials.

### 3.3 Naming

- Resource paths use plural nouns, for example `/incidents` and `/tasks`.
- JSON fields use `snake_case`.
- Status values use documented controlled strings.
- Filtering and pagination use consistent query parameter names.
- Do not place sensitive information, OTPs, access tokens or patient narratives in URL query strings.

### 3.4 Pagination

For list endpoints, use cursor-based pagination where practical.

Common query parameters:
- `limit` — requested page size, subject to a server maximum.
- `cursor` — opaque continuation token.
- `status` — optional controlled status filter.
- `from` and `to` — optional time range in ISO 8601.
- `sort` — only documented sort fields and directions.

Example response shape:

```json
{
  "data": [],
  "page": {
    "next_cursor": null,
    "has_more": false
  }
}
```

Do not return unrestricted result sets from queue, audit or reporting endpoints.

### 3.5 Common response envelope

Successful single-resource response:

```json
{
  "data": {
    "id": "opaque-resource-id"
  },
  "meta": {
    "request_id": "request-correlation-id"
  }
}
```

A list response uses `data` as an array and includes pagination metadata.

The examples in this document are illustrative contracts. They do not represent real patient data or final database identifiers.

---

## 4. Authentication and access model

### 4.1 Public reporter access

Reporter intake does not require a user account.

Public endpoints may:
- Create an intake draft or submit a report.
- Request supported transcription or summary assistance.
- Retrieve a permitted incident status view only with a separate secure access mechanism.

The public incident reference alone must never grant access to sensitive incident data.

### 4.2 Hospital staff access

Hospital staff endpoints require an authenticated session or approved bearer-token mechanism.

The backend must establish:
- Staff identity.
- Active account status.
- Active hospital membership.
- Active hospital context.
- Role permissions for the requested action.

The browser may submit an active hospital selector in a form or HTMX request, but FastAPI must verify that the authenticated user is a member of that hospital. A client-supplied hospital ID is never trusted by itself.

### 4.3 Authorization rules

- Staff can view an incident only if it is routed to their active hospital and their role permits access.
- Only permitted roles can accept, decline or request clarification.
- Only permitted roles can create, assign or complete preparation tasks.
- Facility declarations are editable only by authorized hospital staff.
- Reporting and export permissions are separate from queue access.
- Staff administration is restricted to authorized hospital administrators.
- Every sensitive action is audited.

### 4.4 Authentication endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `POST` | `/auth/login` | Public | Authenticate staff if application-managed login is selected |
| `POST` | `/auth/logout` | Staff | End current session |
| `GET` | `/auth/me` | Staff | Return current staff identity, memberships and permitted roles |
| `POST` | `/auth/refresh` | Staff / session | Refresh session only if the chosen authentication design requires it |

These endpoints may be replaced by a managed identity provider. Password reset, MFA and account invitation details belong in `AUTHENTICATION.md`.

---

## 5. Reporter intake endpoints

### 5.1 Create an intake draft

`POST /public/intake-sessions`

Purpose:
- Start a short-lived reporter intake session without account creation.
- Return a draft/session identifier that is not itself a permanent incident reference.

Request example:

```json
{
  "client_context": {
    "locale": "en",
    "input_mode": "manual"
  }
}
```

Response example:

```json
{
  "data": {
    "intake_session_id": "opaque-short-lived-session-id",
    "expires_at": "2026-12-24T12:30:00Z"
  }
}
```

Rules:
- Apply abuse protection and rate limits.
- Do not request microphone or location permission automatically.
- Draft retention must follow a documented short-lived retention policy.
- A draft session is not an accepted incident.

### 5.2 Update intake information

`PATCH /public/intake-sessions/{intake_session_id}`

Purpose:
- Save reporter-entered information during the intake flow, if draft persistence is enabled.

Allowed fields are limited to the approved intake schema, such as:
- Reporter type and optional reporter details.
- Patient name or unknown state.
- Callback number.
- Reported event text.
- Reported observations.
- Optional reported history.
- Location and location provenance.

Rules:
- Validate every field server-side.
- Preserve original reporter wording.
- Do not accept a client-supplied incident status.
- Do not allow arbitrary field names or metadata.
- Draft persistence and device-side retention must be reviewed for privacy and safety.

### 5.3 Request transcription

`POST /public/intake-sessions/{intake_session_id}/transcriptions`

Purpose:
- Request speech-to-text processing through an approved provider adapter.

The MVP may instead use browser transcription and submit text. If server-side audio upload is approved later, a separate upload contract, file limits, malware controls, retention policy and provider privacy review are required.

Request example for text submitted from a client transcription feature:

```json
{
  "transcript_text": "The person fell and is having difficulty speaking.",
  "language": "en",
  "source": "browser_speech_recognition"
}
```

Response example:

```json
{
  "data": {
    "transcript_id": "opaque-transcript-id",
    "text": "The person fell and is having difficulty speaking.",
    "source": "browser_speech_recognition",
    "review_status": "needs_reporter_review"
  }
}
```

Rules:
- A transcript is not verified clinical information.
- Preserve the original transcript and its source.
- Allow reporter correction.
- Never infer a diagnosis.

### 5.4 Generate an AI-assisted summary

`POST /public/intake-sessions/{intake_session_id}/summaries`

Purpose:
- Produce a structured draft summary from reporter-provided information, if an approved AI provider is configured.

Request example:

```json
{
  "source_report_version": 1,
  "language": "en"
}
```

Response example:

```json
{
  "data": {
    "summary_id": "opaque-summary-id",
    "summary_text": "Reporter states that the person fell and is having difficulty speaking.",
    "source": "ai_generated_draft",
    "review_status": "requires_human_confirmation",
    "created_at": "2026-12-24T12:10:00Z"
  }
}
```

Rules:
- AI output must be labelled as a draft.
- Preserve the source information.
- Do not generate diagnosis, treatment or clinical severity.
- If AI is unavailable, return a controlled error and leave manual submission available.
- Do not allow the AI response to trigger hospital acceptance or another consequential state transition.

### 5.5 Submit an incident

`POST /public/incidents`

Purpose:
- Submit reporter-confirmed information and create the authoritative incident.

Request example:

```json
{
  "intake_session_id": "opaque-short-lived-session-id",
  "report_version": 1,
  "reporter_confirmation": {
    "confirmed": true,
    "confirmed_at": "2026-12-24T12:12:00Z"
  },
  "report": {
    "reporter_type": "companion",
    "reporter_name": "Demo Reporter",
    "reporter_relationship": "Family member",
    "callback_phone": "+910000000000",
    "patient_name": "Demo Patient",
    "reported_event_text": "The person fell and is having difficulty speaking.",
    "reported_observations": [
      {
        "description": "Difficulty speaking",
        "source": "reporter"
      }
    ],
    "reported_history": [],
    "location": {
      "text": "Demo location, Bhubaneswar",
      "source": "manual",
      "captured_at": "2026-12-24T12:11:00Z"
    }
  }
}
```

Response example:

```json
{
  "data": {
    "incident_reference": "GH-7K4M2Q",
    "status": "submitted",
    "submitted_at": "2026-12-24T12:12:10Z",
    "status_access": {
      "method": "secure_link_or_code",
      "delivery_status": "pending"
    }
  },
  "meta": {
    "request_id": "request-correlation-id"
  }
}
```

Rules:
- Require an idempotency key for safe retry.
- Validate the report and reporter confirmation.
- The backend generates the public reference.
- The backend creates the incident, initial report, initial event and audit record transactionally.
- A successful response means the incident was persisted, not that a hospital accepted or an ambulance was dispatched.
- Do not return the secure status credential in ordinary logs.
- If the response is lost after successful persistence, an idempotent retry must not create a duplicate incident.

---

## 6. Reporter incident status endpoints

### 6.1 Retrieve permitted status

`GET /public/incidents/{incident_reference}/status`

Requires a separate secure status credential, such as a short-lived token or one-time-code-verified session. The exact mechanism remains an open decision.

Response example:

```json
{
  "data": {
    "incident_reference": "GH-7K4M2Q",
    "status": "awaiting_review",
    "submitted_at": "2026-12-24T12:12:10Z",
    "timeline": [
      {
        "event": "submitted",
        "label": "Report submitted",
        "occurred_at": "2026-12-24T12:12:10Z"
      },
      {
        "event": "awaiting_review",
        "label": "Awaiting hospital review",
        "occurred_at": "2026-12-24T12:12:12Z"
      }
    ]
  }
}
```

Rules:
- Return only patient/reporter-approved status fields.
- Do not expose internal notes, staff personal information, other hospitals' decisions or sensitive operational inventory.
- Rate-limit attempts.
- Do not reveal whether an incident exists when secure access verification fails.

### 6.2 Request an incident update

`POST /public/incidents/{incident_reference}/updates`

Purpose:
- Submit a correction or new reporter information after submission.

Request example:

```json
{
  "update_type": "contact_or_location_update",
  "message": "The callback number has changed.",
  "reporter_confirmed": true
}
```

Rules:
- Record the update as a new event or report version.
- Do not overwrite the original submission.
- Require secure status access.
- Notify the relevant hospital workflow where appropriate.

### 6.3 Request destination change

`POST /public/incidents/{incident_reference}/destination-change-requests`

Request example:

```json
{
  "requested_destination_text": "Another facility",
  "reason": "The reporter states they are travelling elsewhere."
}
```

Response:
- Return request reference and `requested` status.
- Do not claim that the destination has changed until the authorized workflow records the outcome.

### 6.4 Request cancellation

`POST /public/incidents/{incident_reference}/cancellation-requests`

Request example:

```json
{
  "reason_code": "reporter_no_longer_requests_coordination",
  "note": "Please contact the reporter to confirm."
}
```

Rules:
- Create a request; do not directly set incident status to `cancelled`.
- Preserve the request and its outcome in history.
- A hospital or authorized coordinator may need to acknowledge or resolve it.
- Never infer cancellation from GPS inactivity or lack of movement.

---

## 7. Hospital operations endpoints

All endpoints in this section require authenticated staff access, active hospital context and the relevant role permission.

### 7.1 Retrieve hospital queue

`GET /hospitals/{hospital_id}/incidents`

Common filters:
- `status`
- `from`
- `to`
- `assigned_to`
- `limit`
- `cursor`

Response fields should include only what the user's role needs:
- Incident reference.
- Received time and elapsed time.
- Permitted patient label.
- Broad reported category or summary, clearly labelled as reported.
- Location freshness.
- Hospital routing status.
- Required next action.

Rules:
- Enforce membership and tenant scope.
- Do not sort by an AI-generated clinical urgency score.
- Clearly distinguish current data from delayed or stale queue data.

### 7.2 Retrieve incident workspace

`GET /hospitals/{hospital_id}/incidents/{incident_id}`

Returns the role-permitted incident details:
- Incident header and status.
- Reporter and patient information allowed for the role.
- Reported event and observations.
- Transcript and AI summary with provenance labels.
- Location source and freshness.
- Hospital decision state.
- Preparation tasks.
- Permitted timeline and audit context.

Do not return fields merely because they exist in the database.

### 7.3 Accept an incident

`POST /hospitals/{hospital_id}/incidents/{incident_id}/accept`

Request example:

```json
{
  "reason_code": "facility_accepts_coordination",
  "expected_version": 3
}
```

Rules:
- Requires an authorized role.
- Validate that the incident is in a state where acceptance is allowed.
- Save decision, state transition, incident event and audit event in one transaction.
- Return the saved state and new version.
- Acceptance means the hospital agreed to coordinate; it is not a clinical guarantee or ambulance dispatch.

### 7.4 Decline an incident

`POST /hospitals/{hospital_id}/incidents/{incident_id}/decline`

Request example:

```json
{
  "reason_code": "capability_not_available",
  "note": "Demo reason for the synthetic workflow.",
  "expected_version": 3
}
```

Rules:
- Require a reason code.
- Optional note must be limited and appropriate.
- Record the decision and actor.
- Do not imply that another hospital has accepted.
- Notify the coordination workflow as configured.

### 7.5 Request clarification

`POST /hospitals/{hospital_id}/incidents/{incident_id}/clarification-requests`

Request example:

```json
{
  "question": "Please confirm the best callback number.",
  "requested_fields": [
    "callback_phone"
  ],
  "expected_version": 3
}
```

Rules:
- Ask only for information needed to progress the workflow.
- Record the request and actor.
- Do not overwrite submitted information.
- Return the incident to the appropriate review state when a response arrives, according to the transition rules.

### 7.6 Record arrival

`POST /hospitals/{hospital_id}/incidents/{incident_id}/arrival-confirmations`

Request example:

```json
{
  "arrival_source": "authorized_staff",
  "note": "Arrival recorded by receiving staff.",
  "expected_version": 5
}
```

Rules:
- Only authorized staff or a future verified integration can confirm arrival.
- Record actor, source and timestamp.
- Do not infer arrival from GPS alone.

### 7.7 Close an incident

`POST /hospitals/{hospital_id}/incidents/{incident_id}/close`

Request example:

```json
{
  "closure_reason": "workflow_completed",
  "expected_version": 6
}
```

Rules:
- Require an authorized role and valid prior state.
- Preserve all earlier events.
- Do not use closure to erase unresolved referral, cancellation or non-arrival history.

---

## 8. Preparation task endpoints

### 8.1 List tasks

`GET /hospitals/{hospital_id}/incidents/{incident_id}/tasks`

Returns tasks permitted for the signed-in staff member, including:
- Title and description.
- Department/team.
- Assigned staff member or role.
- Status.
- Required-for-readiness flag.
- Created, acknowledged and completed timestamps.
- Version.

### 8.2 Create task

`POST /hospitals/{hospital_id}/incidents/{incident_id}/tasks`

Request example:

```json
{
  "title": "Prepare reception area",
  "description": "Operational preparation task.",
  "department": "patient_reception",
  "assigned_to_staff_user_id": "opaque-staff-id",
  "required_for_readiness": true
}
```

Rules:
- Requires permission to create tasks.
- Validate the assigned staff member belongs to the same hospital.
- Do not allow AI-generated clinical orders.
- Record task creation event and audit event.

### 8.3 Update task

`PATCH /hospitals/{hospital_id}/tasks/{task_id}`

Request example:

```json
{
  "status": "in_progress",
  "note": "Team has acknowledged the task.",
  "expected_version": 1
}
```

Rules:
- Validate hospital scope and task permission.
- Enforce valid transitions.
- Use optimistic concurrency.
- Record every status change in `task_events`.
- A task is complete only when an authorized user records completion.

### 8.4 Readiness summary

`GET /hospitals/{hospital_id}/incidents/{incident_id}/readiness`

Returns:
- Configured required task count.
- Completed required task count.
- Blocked required task count.
- Whether configured readiness conditions are met.
- Calculation timestamp.

Rules:
- “Ready for arrival” reflects configured operational tasks only.
- It must not imply clinical readiness or guaranteed capacity.
- The backend, not the client, calculates the result.

---

## 9. Facility capability endpoints

### 9.1 List facility capabilities

`GET /hospitals/{hospital_id}/capabilities`

Returns capability declarations with:
- Capability code.
- Value.
- Verification status.
- Source.
- Last-updated time.
- Effective time.
- Demo/unverified label where applicable.

### 9.2 Update facility capability

`PUT /hospitals/{hospital_id}/capabilities/{capability_code}`

Request example:

```json
{
  "value": {
    "declared_state": "available"
  },
  "source_type": "staff_declared",
  "effective_at": "2026-12-24T12:00:00Z"
}
```

Rules:
- Requires authorized facility-management role.
- Create a new time-stamped declaration or version; do not erase historical values.
- Do not allow a client to self-assign `verified` status unless the verification process explicitly authorizes it.
- Return source and freshness metadata.

### 9.3 List availability declarations

`GET /hospitals/{hospital_id}/availability`

Expired declarations must be returned or represented as stale where relevant, not silently converted to zero or unavailable.

### 9.4 Update availability declaration

`POST /hospitals/{hospital_id}/availability`

Request example:

```json
{
  "resource_code": "demo_resource_category",
  "declared_state": "available",
  "effective_at": "2026-12-24T12:00:00Z",
  "expires_at": "2026-12-24T13:00:00Z",
  "source_type": "staff_declared"
}
```

Rules:
- Validate units and permitted values.
- Record updater and timestamp.
- Clearly distinguish staff-declared, verified, integrated and demo data.

---

## 10. Referral endpoints

### 10.1 Create referral

`POST /hospitals/{hospital_id}/incidents/{incident_id}/referrals`

Request example:

```json
{
  "receiving_hospital_id": "opaque-receiving-hospital-id",
  "reason_code": "receiving_capability_required",
  "note": "Synthetic demonstration referral."
}
```

Rules:
- Requires authorized staff.
- Validate source hospital and receiving facility.
- Record referral request and event.
- A referral request is not a confirmed transfer.

### 10.2 Receiving facility decision

`POST /hospitals/{hospital_id}/referrals/{referral_id}/decision`

Request example:

```json
{
  "decision": "accepted",
  "reason_code": "referral_accepted"
}
```

Rules:
- The receiving hospital must be the facility associated with the referral.
- Require an authorized receiving-facility role.
- Record actor and timestamp.
- Acceptance does not imply transport dispatch.

### 10.3 Retrieve referral

`GET /hospitals/{hospital_id}/referrals/{referral_id}`

Returns only referral information permitted to the source or receiving hospital.

---

## 11. Non-arrival review endpoints

`POST /hospitals/{hospital_id}/incidents/{incident_id}/non-arrival-reviews`

Request example:

```json
{
  "reason_code": "arrival_not_confirmed",
  "follow_up_action": "contact_reporter",
  "note": "Follow-up required; no automatic cancellation."
}
```

Rules:
- Entering review does not cancel the incident.
- Record the staff member, timestamp and follow-up action.
- Follow-up attempts and outcomes should be represented as events.
- Lack of GPS movement or connectivity is not proof of non-arrival.

A future API may add dedicated follow-up attempt resources if the workflow requires them.

---

## 12. Operational reporting endpoints

### 12.1 Retrieve dashboard metrics

`GET /hospitals/{hospital_id}/reports/summary`

Query parameters:
- `from`
- `to`
- Optional permitted grouping such as day or week.

Potential metrics:
- Incident volume.
- Time to acknowledgement.
- Time to hospital decision.
- Time from acceptance to configured task readiness.
- Arrival confirmation rate.
- Referral counts and outcomes.
- Cancellation and non-arrival review counts.
- Task blocker patterns.
- Notification delivery failures.

Rules:
- Require reporting permission.
- Include date range, denominator and calculation metadata.
- Separate reported categories from confirmed diagnoses.
- Return insufficient-data indicators where a rate would be misleading.
- Export endpoints require a separate permission and audit event.

### 12.2 Export report

`POST /hospitals/{hospital_id}/reports/exports`

Export format and asynchronous job behaviour are implementation decisions. Exports must be restricted, logged and designed to minimize personal data.

---

## 13. Notification and integration endpoints

Notifications are primarily backend-triggered. The browser should not be able to mark a message delivered.

Potential staff endpoint:

`GET /hospitals/{hospital_id}/notifications`

Returns notification status and safe delivery metadata for authorized staff.

External provider callbacks, if enabled, must:
- Authenticate the provider request.
- Verify signatures or equivalent controls.
- Validate the provider event.
- Be idempotent.
- Avoid trusting callback payloads as business-state decisions.
- Record delivery outcome separately from incident status.

Speech, AI, maps and messaging providers must be accessed through backend adapters where sensitive information is involved. Provider credentials must never be sent to the browser.

---

## 14. Error response contract

Use appropriate HTTP status codes and a consistent JSON error shape.

Example:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Some information needs to be corrected.",
    "field_errors": {
      "callback_phone": "Enter a valid callback number."
    },
    "request_id": "request-correlation-id"
  }
}
```

Suggested HTTP status mapping:

| HTTP status | Meaning | Example |
|---|---|---|
| `400` | Malformed request | Invalid JSON |
| `401` | Authentication required or invalid | Staff session missing |
| `403` | Authenticated but not permitted | Role lacks task permission |
| `404` | Resource not found or not visible to caller | Out-of-scope incident |
| `409` | State or concurrency conflict | Incident version is stale |
| `410` | Expired temporary resource | Intake session expired |
| `422` | Valid JSON but invalid field or business rule | Invalid state transition |
| `429` | Rate limit exceeded | Repeated public status attempts |
| `500` | Unexpected server error | Unhandled internal failure |
| `502` / `503` | External dependency unavailable or service unavailable | Speech provider unavailable |

Error messages must not expose stack traces, database details, secrets or whether a protected resource exists when that would enable enumeration.

### 14.1 Suggested error codes

- `VALIDATION_ERROR`
- `AUTHENTICATION_REQUIRED`
- `ACCESS_DENIED`
- `RESOURCE_NOT_FOUND`
- `INTAKE_SESSION_EXPIRED`
- `INVALID_STATE_TRANSITION`
- `VERSION_CONFLICT`
- `IDEMPOTENCY_CONFLICT`
- `RATE_LIMITED`
- `DEPENDENCY_UNAVAILABLE`
- `NOTIFICATION_DELIVERY_FAILED`
- `INTERNAL_ERROR`

---

## 15. Idempotency and concurrency

### 15.1 Idempotency

For retry-prone `POST` operations, accept an `Idempotency-Key` header where appropriate.

Recommended operations:
- Incident submission.
- Hospital accept/decline.
- Task creation.
- Cancellation and destination-change requests.
- Referral creation.

Rules:
- Scope the key to the caller/session and operation.
- Store a request fingerprint.
- A repeated key with the same request returns the original result.
- A repeated key with a different request returns `409 IDEMPOTENCY_CONFLICT`.
- Expire keys according to a documented retry window.
- Never use idempotency to merge unrelated incidents.

### 15.2 Optimistic concurrency

For incident and task updates, use a version field or ETag/`If-Match` mechanism.

If the submitted version is stale:
- Return `409 VERSION_CONFLICT`.
- Include the latest permitted version or instruct the client to reload.
- Do not overwrite the newer state.
- Preserve the successful update and its event history.

---

## 16. Security and privacy requirements

- Enforce authentication and authorization on the backend.
- Validate all input, including IDs, status values and nested objects.
- Apply rate limiting to public intake, status access and verification endpoints.
- Do not expose sequential database IDs as public credentials.
- Keep secrets and provider keys server-side.
- Avoid sensitive information in URLs, logs, analytics and notification previews.
- Use secure status access separate from the public incident reference.
- Restrict cross-hospital access.
- Audit sensitive reads and all consequential writes where required by policy.
- Protect provider callbacks against spoofing and replay.
- Apply request size limits.
- Use HTTPS and secure session/token handling.
- Do not allow AI output to directly invoke consequential endpoints.
- Use synthetic data in demo and test environments.

A real-world pilot requires additional security, privacy, legal and regulatory review.

---

## 17. API observability

Every request should have a correlation/request ID.

Capture:
- Endpoint and method.
- Response status.
- Duration.
- Authenticated actor category and permitted hospital context, without unnecessary personal details.
- Dependency failure category.
- Retry and idempotency outcome.

Do not log:
- Passwords, OTPs, access tokens or session secrets.
- Full reporter narratives by default.
- Full phone numbers.
- Raw audio.
- Unnecessary precise coordinates.
- Full sensitive request/response bodies.

Logs must be access-controlled and have a defined retention policy.

---

## 18. API test scenarios

The API contract must be tested for at least the following cases:

### Reporter flow
- Create an intake session without an account.
- Submit a report with manual input.
- Submit after transcript review.
- Preserve reporter text when AI summary fails.
- Reject a submission missing required technical fields.
- Safely retry a submission without creating a duplicate incident.
- Prevent status access using only the public incident reference.
- Allow a reporter correction without overwriting history.
- Create destination-change and cancellation requests without automatically resolving them.

### Hospital flow
- Reject unauthenticated access.
- Reject staff access without active hospital membership.
- Prevent Hospital A from retrieving Hospital B incidents.
- Accept an incident only from a valid state and authorized role.
- Reject duplicate or stale decisions.
- Require a decline reason.
- Record clarification requests.
- Create and update tasks with correct role and hospital scope.
- Reject invalid task transitions.
- Calculate readiness from configured required tasks only.
- Record arrival through an authorized action.
- Keep notification failure separate from business-state success.

### Facility, referral and reporting
- Mark expired availability as stale.
- Prevent an ordinary user from marking a capability verified.
- Require receiving-facility authorization for referral acceptance.
- Prevent referral acceptance from implying transport dispatch.
- Restrict reports and exports to permitted roles.
- Include denominators and date ranges in KPI responses.

### Security and resilience
- Rate-limit repeated public access attempts.
- Reject malformed and oversized payloads.
- Prevent ID enumeration from exposing protected records.
- Reject invalid provider callbacks.
- Ensure provider failure does not corrupt incident state.
- Ensure sensitive data is absent from ordinary logs.

---

## 19. Open API decisions

1. **Authentication mechanism:** managed identity provider or application-managed staff authentication.
2. **Session strategy:** secure cookies or bearer tokens, based on the selected client and deployment model.
3. **Public status access:** time-limited secure link, one-time code or another verified mechanism.
4. **Intake drafts:** whether server-side draft persistence is required or the first prototype can keep the draft in the active client session.
5. **Speech processing:** browser transcription or backend provider adapter.
6. **AI provider and payload policy:** provider, data handling, timeout and fallback.
7. **Live queue updates:** polling initially or server-sent events/WebSockets if justified.
8. **Notification channels:** simulated only, or controlled test SMS/email.
9. **API schema publication:** OpenAPI generation and review workflow.
10. **Multiple active hospitals:** whether more than one hospital can coordinate the same incident concurrently.
11. **Report export:** whether export is required in the MVP.
12. **Rate limits:** exact thresholds after expected usage and abuse testing.

---

## 20. API approval checklist

- [ ] API versioning and JSON conventions are clear.
- [ ] Public intake does not require an account.
- [ ] Public incident reference is not a secure access credential.
- [ ] Hospital endpoints require authenticated, hospital-scoped access.
- [ ] Incident submission is idempotent and transactional.
- [ ] Transcript and AI summary endpoints preserve provenance and human review.
- [ ] AI cannot make clinical or consequential workflow decisions.
- [ ] Hospital acceptance, decline and clarification are explicit actions.
- [ ] Task creation and updates enforce role and hospital permissions.
- [ ] Readiness is calculated from configured operational tasks only.
- [ ] Facility capability and availability freshness is represented.
- [ ] Cancellation and destination changes are requests with separately recorded outcomes.
- [ ] Non-arrival review does not automatically cancel an incident.
- [ ] Referral acceptance is separate from transport dispatch.
- [ ] Errors, concurrency and retries are consistently handled.
- [ ] Sensitive data is minimized in responses, URLs and logs.
- [ ] No API implementation is authorized until the relevant API contract and a specific implementation task are approved; provider choices remain separately gated.

---

## 21. API summary

GoldenHours uses FastAPI-rendered HTML pages for the browser experiences, HTMX HTML-fragment routes for focused updates, and versioned JSON endpoints only where machine-to-machine integrations or explicitly documented client needs require them. Public reporter routes support intake and tightly scoped status access. Authenticated hospital routes support queue review, explicit decisions, preparation tasks, facility declarations, referrals and operational reports.

The backend owns authorization, state transitions, audit history, idempotency and concurrency. Speech, AI, maps and messaging are optional dependencies. Their failure must not silently discard incident data or create false workflow states.

**This document defines the proposed API contract only. It does not authorize endpoint implementation, backend code or production integrations.**
