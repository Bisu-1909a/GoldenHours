# GoldenHours — Database Design

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Parent documents:** `PRD.md` (approved), `DESIGN.md` (approved), `ARCHITECTURE.md` (approved)  
**Implementation status:** Database specification only; no SQL, migrations or application code are authorized.

---

## 1. Purpose and scope

This document defines the proposed data model for the GoldenHours MVP. It identifies the core entities, their relationships, important fields, integrity rules, access boundaries, audit requirements and example lifecycle handling.

The design supports:
- A no-account patient/reporter intake flow.
- Hospital-scoped staff access.
- Incidents and their reported information.
- Human-reviewed transcripts and AI-generated draft summaries.
- Hospital review and explicit decisions.
- Preparation tasks and task history.
- Facility capability declarations with freshness information.
- Destination changes, cancellation, non-arrival and referral workflows.
- Notifications and operational reporting.
- Synthetic data for development and demonstration.

This is a logical relational design. PostgreSQL is the approved database. SQLAlchemy is the approved Python ORM/data-access layer and Alembic is the approved schema migration tool. Concrete SQL types, indexes, constraints and migration scripts will be defined during separately approved implementation tasks.

## 2. Database design principles

1. **Minimize sensitive data.** Store only information needed for the approved coordination workflow.
2. **Separate identity from incident access.** A public incident reference must not grant access to an incident.
3. **Preserve provenance.** Distinguish reporter input, transcript, AI draft, reporter-confirmed information and staff-verified information.
4. **Keep history.** Consequential state changes are recorded as append-only events; do not rewrite history to hide earlier decisions.
5. **Enforce hospital boundaries.** Hospital data access is scoped by membership, role and incident routing.
6. **Use explicit relationships.** Avoid duplicating hospital, staff or incident facts across unrelated records.
7. **Use transactions for critical writes.** Related business-state and audit-event changes must succeed or fail together.
8. **Make freshness visible.** Facility capabilities and availability declarations have source and update timestamps.
9. **Support safe retries.** Retry-prone requests can be recognized without creating duplicate incidents or actions.
10. **Keep the MVP understandable.** Avoid unnecessary event-sourcing infrastructure, microservices or speculative tables.

---

## 3. High-level entity relationship diagram

The following diagram shows the main logical relationships. It is a conceptual ERD; exact foreign-key names and cardinalities will be finalized during implementation planning.

```mermaid
erDiagram
    HOSPITAL ||--o{ HOSPITAL_MEMBERSHIP : has
    STAFF_USER ||--o{ HOSPITAL_MEMBERSHIP : belongs_to
    ROLE ||--o{ MEMBERSHIP_ROLE : assigned
    HOSPITAL_MEMBERSHIP ||--o{ MEMBERSHIP_ROLE : has

    INCIDENT ||--o{ INCIDENT_REPORT : contains
    INCIDENT ||--o{ INCIDENT_EVENT : records
    INCIDENT ||--o{ INCIDENT_HOSPITAL : routed_to
    HOSPITAL ||--o{ INCIDENT_HOSPITAL : receives

    INCIDENT ||--o{ INCIDENT_TASK : has
    HOSPITAL ||--o{ INCIDENT_TASK : owns
    STAFF_USER ||--o{ INCIDENT_TASK : assigned_to
    INCIDENT_TASK ||--o{ TASK_EVENT : records

    HOSPITAL ||--o{ FACILITY_CAPABILITY : declares
    HOSPITAL ||--o{ FACILITY_AVAILABILITY : reports

    INCIDENT ||--o{ INCIDENT_REQUEST : receives
    INCIDENT ||--o{ REFERRAL : may_have
    REFERRAL ||--o{ REFERRAL_EVENT : records

    INCIDENT ||--o{ NOTIFICATION : triggers
    STAFF_USER ||--o{ AUDIT_EVENT : performs
    INCIDENT ||--o{ AUDIT_EVENT : relates_to

    INCIDENT {
        uuid id PK
        string public_reference UK
        string status
        datetime submitted_at
        datetime created_at
        datetime updated_at
    }
    HOSPITAL {
        uuid id PK
        string name
        string status
        datetime created_at
    }
    STAFF_USER {
        uuid id PK
        string email UK
        string account_status
        datetime created_at
    }
```

The ERD omits some supporting entities and join tables to remain readable. The detailed inventory below is authoritative for the proposed MVP scope.

---

## 4. Entity inventory

### 4.1 Organization and access entities

| Entity | Purpose | Sensitive? |
|---|---|---|
| `hospitals` | Participating hospital/facility identity and configuration | Operational |
| `staff_users` | Hospital staff account identity | Personal |
| `roles` | Defined permission groups | No |
| `hospital_memberships` | Links a staff user to a hospital and membership status | Personal / access control |
| `membership_roles` | Assigns one or more roles to a hospital membership | Access control |

### 4.2 Incident entities

| Entity | Purpose | Sensitive? |
|---|---|---|
| `incidents` | Main incident record and current workflow state | Yes |
| `incident_reports` | Reporter, patient and reported information associated with an incident | Yes |
| `incident_events` | Business timeline of incident state changes and updates | Yes |
| `incident_hospitals` | Records candidate, notified and decision states for each hospital considered | Yes |
| `incident_requests` | Destination-change and cancellation requests | Yes |

### 4.3 Coordination entities

| Entity | Purpose | Sensitive? |
|---|---|---|
| `incident_tasks` | Hospital preparation tasks | Operational / incident-linked |
| `task_events` | Task acknowledgement, progress, blockers and completion history | Operational / incident-linked |
| `referrals` | Referral or transfer coordination record | Yes |
| `referral_events` | Referral status history | Yes |

### 4.4 Facility and integration entities

| Entity | Purpose | Sensitive? |
|---|---|---|
| `facility_capabilities` | Declared services and capability information | Operational |
| `facility_availability` | Time-stamped availability declarations | Operational |
| `notifications` | Notification intent, delivery attempts and outcomes | May contain sensitive metadata |
| `idempotency_records` | Safe recognition of retryable requests | Technical |
| `audit_events` | Security and administrative audit history | Sensitive |

### 4.5 Optional / deferred entities

The following are not required for the first synthetic-data MVP unless a validated feature requires them:
- `audio_assets` — metadata for retained audio; default is not to retain raw recordings.
- `attachments` — metadata for uploaded documents or images.
- `external_integrations` — configuration for approved hospital or emergency-service integrations.
- `consent_records` — a formal consent ledger if a validated legal and product requirement calls for it.
- `patient_profiles` — persistent patient identity across incidents; avoid in MVP unless necessary and properly governed.
- `ambulances`, `ambulance_trips`, `dispatches` — out of scope because GoldenHours is not an ambulance dispatch platform.

---

## 5. Core entity definitions

Field names below are logical names, not final SQL definitions. `id` fields are proposed as opaque internal identifiers. Timestamps should be stored consistently in UTC and displayed in the user's local time zone.

### 5.1 `hospitals`

Represents a participating facility.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `name` | Display name |
| `facility_code` | Optional code from an approved source; unique within its issuing authority if used |
| `address_text` | Facility address |
| `latitude`, `longitude` | Optional coordinates; access and precision should be limited as appropriate |
| `timezone` | Facility time zone for operational display |
| `participation_status` | Draft / Active / Suspended / Inactive |
| `is_demo` | Identifies synthetic/demo facility data |
| `created_at`, `updated_at` | Record timestamps |

Rules:
- A hospital must be active before it receives live workflow routing.
- Demo facilities must be visibly marked in the UI.
- A hospital's name or address change must not rewrite historical event descriptions.

### 5.2 `staff_users`

Represents a staff login identity, not a patient.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `display_name` | Staff display name |
| `email` | Login identifier where email login is selected |
| `phone` | Optional contact detail; protect as personal data |
| `identity_provider_subject` | Optional external identity-provider subject |
| `account_status` | Invited / Active / Disabled / Locked |
| `last_login_at` | Optional operational metadata |
| `created_at`, `updated_at` | Record timestamps |

Rules:
- Password hashes, if application-managed authentication is chosen, belong in a secure authentication implementation and must never be returned through ordinary APIs.
- Do not store plaintext passwords or OTP values.
- One staff user may have memberships at multiple hospitals, but each action must occur in an explicit active hospital context.

### 5.3 `roles`

Suggested MVP roles:
- `hospital_admin`
- `emergency_coordinator`
- `clinical_reviewer`
- `department_lead`
- `task_member`
- `report_viewer`

Role names are not enough by themselves; a permission matrix in `AUTHENTICATION.md` must define exact allowed actions.

### 5.4 `hospital_memberships` and `membership_roles`

`hospital_memberships` links a staff user to a hospital.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `hospital_id` | Hospital foreign key |
| `staff_user_id` | Staff user foreign key |
| `membership_status` | Invited / Active / Suspended / Revoked |
| `created_at`, `updated_at` | Record timestamps |

`membership_roles` assigns roles to a membership:
- `id`
- `hospital_membership_id`
- `role_id`
- `assigned_by_staff_user_id`
- `assigned_at`

A membership should be unique for a given staff user and hospital. Role assignment and removal must be audited.

### 5.5 `incidents`

The central workflow record.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key; never expose as an authorization secret |
| `public_reference` | Random, non-sequential, human-readable reference; unique |
| `status` | Current authoritative incident state |
| `submitted_at` | Time the report was accepted by the backend |
| `created_at`, `updated_at` | Record timestamps |
| `closed_at` | Set only when an authorized closure occurs |
| `is_demo` | Identifies synthetic/demo incident |
| `version` | Concurrency/version field for stale-update detection |

Rules:
- Current status is a convenient snapshot; `incident_events` preserves the history.
- Do not use the public reference alone to authorize access.
- Do not put patient name, phone number or symptoms in the public reference.
- A draft may be held transiently during intake; long-lived draft persistence needs a retention and security decision.

### 5.6 `incident_reports`

Stores the report information supplied for one incident. For the MVP, one primary report per incident is expected; amendments can be represented as new report versions or structured update events.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `incident_id` | Parent incident |
| `report_version` | Monotonically increasing version |
| `reporter_type` | Patient / Companion / Other |
| `reporter_name` | Optional, only if needed |
| `reporter_relationship` | Optional relationship description |
| `callback_phone` | Contact number supplied for coordination |
| `patient_name` | Optional; allow unknown |
| `patient_age_band` | Optional coarse age band if validated as necessary; avoid full date of birth by default |
| `reported_event_text` | Original reporter wording |
| `reported_observations` | Structured reported observations; not a diagnosis |
| `reported_history` | Optional reported history; only collect necessary information |
| `location_text` | Human-readable location supplied or resolved |
| `location_latitude`, `location_longitude` | Optional coordinates, subject to permission and retention rules |
| `location_source` | Browser GPS / Manual / Other |
| `location_accuracy_m` | Optional reported accuracy |
| `location_captured_at` | When location was obtained |
| `location_status` | Current / Stale / Unavailable / Unconfirmed |
| `reporter_confirmed_at` | When reporter confirmed the displayed report |
| `created_at` | Record creation time |

Rules:
- Avoid collecting a full medical history in the MVP.
- Do not store a diagnosis in `reported_observations`.
- Preserve original reporter wording when creating a normalized summary.
- Do not silently replace earlier report versions; retain version history according to the approved retention policy.
- A phone number is contact data, not proof of patient identity.

### 5.7 `incident_events`

Business timeline for incident changes.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `incident_id` | Parent incident |
| `event_type` | Controlled event name |
| `previous_status` | Optional prior status |
| `new_status` | Optional new status |
| `actor_type` | Reporter / Staff / System / Integration |
| `actor_staff_user_id` | Optional staff actor |
| `hospital_id` | Optional hospital context |
| `reason_code` | Optional controlled reason |
| `summary` | Short safe event description |
| `occurred_at` | Event time |
| `recorded_at` | Time backend persisted the event |
| `correlation_id` | Optional request/workflow correlation ID |

Rules:
- Events are append-only from normal application functions.
- Do not store unrestricted sensitive narratives in event summaries.
- A system-generated event must identify the system as actor, not impersonate a staff user.
- Keep event time and record time distinct where delayed integrations are possible.

### 5.8 `incident_hospitals`

Associates an incident with a candidate or participating hospital.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `incident_id` | Incident |
| `hospital_id` | Hospital |
| `routing_status` | Candidate / Notified / Reviewing / Accepted / Declined / Withdrawn / Superseded |
| `match_reasons` | Explainable operational reasons, not clinical score |
| `capability_snapshot_at` | Time of capability data used |
| `decision_by_staff_user_id` | Staff decision actor, if any |
| `decision_at` | Decision timestamp |
| `decision_reason_code` | Controlled reason where applicable |
| `created_at`, `updated_at` | Record timestamps |

Rules:
- A candidate match is not an acceptance.
- An acceptance must be an explicit authorized staff action.
- Multiple candidate hospitals may be recorded, but the MVP must define whether more than one can be actively coordinating at a time.
- The capability snapshot records what information was used at matching time; it does not guarantee the facility's current capacity.

### 5.9 `incident_requests`

Captures reporter or staff requests that change the coordination path.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `incident_id` | Related incident |
| `request_type` | Destination Change / Cancellation |
| `requested_by_type` | Reporter / Staff / System Integration |
| `requested_by_staff_user_id` | Optional staff actor |
| `requested_destination_text` | Optional destination description |
| `reason_code` | Optional reason |
| `request_note` | Short optional note; minimize sensitive content |
| `request_status` | Requested / Acknowledged / Approved / Declined / Superseded |
| `reviewed_by_staff_user_id` | Optional reviewer |
| `reviewed_at` | Review time |
| `created_at`, `updated_at` | Record timestamps |

Rules:
- A request is not automatically an approved outcome.
- The previous destination and decision history remain available.
- No GPS inactivity rule may create a cancellation request or outcome.

### 5.10 `incident_tasks`

Operational preparation tasks configured by hospital staff.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `incident_id` | Related incident |
| `hospital_id` | Owning hospital |
| `title` | Task title |
| `description` | Operational instruction; must not be AI-generated clinical advice |
| `department` | Configurable team or department |
| `task_status` | Pending / In Progress / Blocked / Complete / Cancelled |
| `assigned_to_staff_user_id` | Optional assigned staff member |
| `created_by_staff_user_id` | Creating staff member |
| `required_for_readiness` | Whether this task is part of the hospital's configured readiness rule |
| `due_at` | Optional locally configured target; not a universal promise |
| `created_at`, `updated_at`, `completed_at` | Timestamps |
| `version` | Concurrency field |

Rules:
- Tasks belong to the hospital coordinating the incident.
- Only authorized staff can create, assign or update tasks.
- A task completion must be recorded by an authorized user.
- Task readiness is based on hospital configuration, not a universal hard-coded department list.
- Task text must not be interpreted as a clinical order.

### 5.11 `task_events`

Records task history:
- `id`
- `incident_task_id`
- `event_type` — Created / Assigned / Acknowledged / Started / Blocked / Unblocked / Completed / Reopened / Cancelled
- `previous_status`
- `new_status`
- `actor_staff_user_id`
- `note` — optional, limited operational note
- `occurred_at`
- `recorded_at`

Task history should be append-only. Reopening a completed task creates a new event; it does not erase the earlier completion.

### 5.12 `facility_capabilities`

Time-stamped declared capabilities for a hospital.

| Field | Purpose / rule |
|---|---|
| `id` | Internal primary key |
| `hospital_id` | Facility |
| `capability_code` | Controlled capability key |
| `capability_value` | Structured value or controlled declaration |
| `verification_status` | Unverified / Staff Declared / Verified |
| `source_type` | Staff / Approved Integration / Demo Seed |
| `source_reference` | Optional source reference |
| `effective_at` | When the declaration is intended to apply |
| `last_updated_at` | Last update time |
| `updated_by_staff_user_id` | Optional staff updater |
| `is_active` | Whether this declaration is current |

Rules:
- Keep a history of updates rather than overwriting the only record.
- A capability must not be labelled verified without an approved verification process.
- The UI must show freshness and verification state.
- Capability values must not be interpreted as guaranteed live inventory.

### 5.13 `facility_availability`

Stores time-bounded operational availability declarations where the hospital chooses to provide them.

Fields:
- `id`
- `hospital_id`
- `resource_code` or `service_code`
- `declared_state` or `declared_quantity`, as appropriate
- `unit`, if quantity is meaningful
- `verification_status`
- `source_type`
- `effective_at`
- `expires_at`
- `last_updated_at`
- `updated_by_staff_user_id`
- `is_demo`

Rules:
- Do not mix incompatible quantity units.
- An expired declaration is stale, not zero.
- Absence of a record means unknown, not unavailable.
- Do not expose sensitive operational inventory beyond authorized roles.
- Do not use unverified or stale declarations as a guarantee in patient-facing copy.

### 5.14 `referrals` and `referral_events`

`referrals` represents a referral or transfer coordination workflow.

Fields:
- `id`
- `incident_id`
- `source_hospital_id`
- `receiving_hospital_id`, nullable when destination is external or not yet known
- `external_destination_text`, optional
- `referral_status` — Draft / Requested / Sent / Accepted / Declined / Cancelled / Completed
- `reason_code`
- `created_by_staff_user_id`
- `accepted_by_staff_user_id`
- `requested_at`
- `decision_at`
- `created_at`, `updated_at`

`referral_events` stores status transitions, actors, timestamps and safe notes.

Rules:
- A sent referral is not an accepted referral.
- Acceptance by the receiving facility must be explicit.
- Referral does not imply ambulance or transport dispatch.
- Preserve the source and receiving facility history.

### 5.15 `notifications`

Stores notification intent and delivery outcomes.

Fields:
- `id`
- `incident_id`, optional for non-incident notifications
- `recipient_type` — Reporter / Staff / Hospital Channel
- `recipient_reference` — protected internal reference; avoid raw contact details in ordinary logs
- `channel` — In App / SMS / Email / Push / Demo
- `template_code`
- `delivery_status` — Queued / Sent / Delivered / Failed / Unknown
- `provider_reference`, optional
- `attempt_count`
- `last_attempt_at`
- `delivered_at`
- `failure_code`, optional
- `created_at`, `updated_at`

Rules:
- Notification delivery is separate from the incident's business status.
- Do not store sensitive health details in message previews.
- Provider responses are untrusted input.
- Retries must be idempotent where the provider supports it.

### 5.16 `idempotency_records`

Supports safe retry behaviour for selected API operations.

Fields:
- `id`
- `idempotency_key_hash`
- `scope` — operation and authenticated/public workflow scope
- `request_fingerprint`
- `result_reference`
- `response_status`
- `created_at`
- `expires_at`

Rules:
- Store a hash of the key rather than the raw key where practical.
- Scope keys to the relevant operation and caller context.
- Do not use idempotency as a way to merge unrelated emergency reports.
- Retention duration is an implementation decision and must be long enough for the supported retry window.

### 5.17 `audit_events`

Security and administrative audit history.

Fields:
- `id`
- `actor_type` — Staff / Reporter / System / Integration
- `actor_staff_user_id`, optional
- `hospital_id`, optional
- `action`
- `resource_type`
- `resource_id`
- `outcome` — Success / Denied / Failure
- `reason_code`, optional
- `request_id` or `correlation_id`
- `occurred_at`
- `recorded_at`
- `metadata`, restricted to safe, non-secret attributes

Rules:
- Append-only from ordinary application operations.
- Do not place passwords, OTPs, access tokens, full symptom narratives or unnecessary precise location in audit metadata.
- Audit access is restricted.
- Audit records are not a substitute for the incident business timeline; both serve different purposes.

---

## 6. Relationship and cardinality rules

1. One hospital can have many staff memberships.
2. One staff user can belong to multiple hospitals through separate memberships.
3. One hospital membership can have multiple roles.
4. One incident has one current primary report version and may have earlier versions.
5. One incident has many timeline events.
6. One incident may be associated with multiple candidate hospitals.
7. One accepted hospital coordination record owns the preparation tasks for that coordination path, subject to the final single-active-hospital rule.
8. One incident has many tasks and each task has many task events.
9. One incident may have multiple destination-change or cancellation requests over time.
10. One incident may have one or more referral records as the workflow evolves.
11. One hospital has many capability and availability declarations over time.
12. One incident may trigger many notification attempts.
13. One staff action may create both a business event and an audit event.

---

## 7. Status and integrity rules

### 7.1 Incident status

Suggested controlled values:
- `draft`
- `submitted`
- `awaiting_review`
- `clarification_requested`
- `accepted`
- `preparing`
- `ready_for_arrival`
- `destination_change_requested`
- `cancellation_requested`
- `cancelled`
- `declined`
- `non_arrival_review`
- `referred`
- `arrival_confirmed`
- `closed`

The final transition graph must be defined in backend business rules and `API.md`. Do not allow arbitrary status strings from clients.

### 7.2 Task status

- `pending`
- `in_progress`
- `blocked`
- `complete`
- `cancelled`

Only valid transitions are accepted. For example, a completed task may be reopened only through an authorized action that creates a new task event.

### 7.3 Data integrity

- Use foreign keys for relational integrity.
- Use unique constraints for public references, staff login identifiers where applicable, and membership uniqueness.
- Use check constraints for bounded values and valid ranges.
- Use controlled enumerations or lookup tables for status and event types.
- Use non-null constraints only where a value is truly mandatory.
- Prefer nullable/unknown values over fabricated defaults.
- Store timestamps consistently in UTC.
- Use explicit units for measurements and quantities.
- Use optimistic concurrency/version checks for incidents and tasks.
- Do not hard-delete records with consequential workflow history through ordinary application operations.

---

## 8. Tenant isolation and access boundaries

Hospital data must be isolated by hospital membership and permission.

### 8.1 Access rules

- A hospital staff user may access an incident only when the incident is routed to their active hospital and their role permits the requested action.
- A staff member with access to multiple hospitals must select an active hospital context.
- A task member may update only tasks they are permitted to act on.
- A hospital administrator may manage memberships and facility declarations only for their own hospital unless a separately authorized platform role exists.
- Reporter status access must use a secure token or equivalent mechanism separate from `public_reference`.
- Public endpoints must return only fields explicitly approved for reporter access.
- Platform-level administrative access must be separately defined and audited.

### 8.2 Enforcement

Tenant isolation must be enforced in backend query and authorization logic. With PostgreSQL, row-level security may be evaluated as an additional defense, but it does not replace correct application authorization and tests.

Required tests include:
- Hospital A cannot retrieve Hospital B incidents by changing an identifier.
- Hospital A cannot update Hospital B tasks.
- A disabled or revoked membership cannot access protected records.
- A role without reporting permission cannot export reports.
- A public incident reference alone cannot retrieve sensitive incident details.

---

## 9. Sensitive data classification

| Data class | Examples | Handling direction |
|---|---|---|
| Public product information | Product name, help content | May be public |
| Facility operational information | Hospital name, declared services | Public only if approved; freshness must be shown |
| Staff personal/access data | Name, email, role, membership | Restricted to authorized administration |
| Incident personal data | Patient/reporter names, callback number | Strict role-based access |
| Reported health information | Symptoms, history, narrative | Strictly restricted; collect minimum necessary |
| Precise location | Coordinates, location history | Strictly restricted; minimize precision and retention |
| Security credentials | Password hashes, session tokens, OTPs | Never expose; protect using approved authentication controls |
| Audit metadata | Actor, action, timestamp | Restricted and retained under policy |
| Synthetic demo data | Clearly fabricated test records | Must be visibly marked and never confused with real cases |

This classification is a design aid, not a legal determination. Before real patient data is used, complete a formal privacy, security and regulatory review.

---

## 10. Retention, deletion and backup considerations

Exact retention periods are intentionally not invented in this document. They require legal, operational and hospital-partner review.

Before a real pilot, define:
- Retention period for submitted incident records.
- Retention period for unsubmitted drafts.
- Whether audio is retained at all; default proposal is no raw audio retention.
- Retention of transcript and AI summary metadata.
- Retention of location coordinates and precision.
- Retention of notifications and delivery metadata.
- Audit log retention and restricted access.
- Backup retention and secure disposal.
- Correction and deletion request handling.
- Legal hold and incident investigation exceptions.

Deletion must not silently destroy required audit history or conflict with applicable legal obligations. A documented retention policy must explain what is deleted, anonymized, retained and why.

---

## 11. Indexing and query patterns

Final indexes depend on measured query patterns. Likely access paths include:

| Query pattern | Candidate index |
|---|---|
| Find incident by public reference | Unique index on `incidents.public_reference` |
| Load incident by internal ID | Primary key |
| Load hospital queue by hospital and status/time | Composite index on `incident_hospitals` and/or incident status fields |
| Load timeline for an incident | `incident_events(incident_id, occurred_at)` |
| Load tasks for an incident | `incident_tasks(incident_id, task_status)` |
| Load tasks assigned to a staff member | `incident_tasks(assigned_to_staff_user_id, task_status)` |
| Find active hospital membership | Unique/composite index on user and hospital |
| Load current facility capabilities | `facility_capabilities(hospital_id, capability_code, is_active)` |
| Find expired availability declarations | Index on `facility_availability(expires_at)` |
| Load notifications awaiting retry | Index on delivery status and next-attempt time if a retry scheduler is used |
| Review audit activity by resource | `audit_events(resource_type, resource_id, occurred_at)` |

Do not add every possible index before measurement. Indexes increase write cost and should match actual queries.

---

## 12. Transactions and concurrency

The following operations should be atomic:

### 12.1 Incident submission
- Create incident.
- Create initial report version.
- Create initial incident event.
- Create relevant audit event.
- Save idempotency result.

If any required database write fails, the submission must not be reported as successful.

### 12.2 Hospital decision
- Validate active membership and role.
- Validate current incident/hospital state and version.
- Save decision.
- Update authoritative workflow state.
- Create incident event.
- Create audit event.

Notification delivery occurs separately and must not roll back a saved decision.

### 12.3 Task update
- Validate hospital scope and permission.
- Check task version.
- Update task status/assignment.
- Create task event.
- Create audit event.

### 12.4 Cancellation or destination change
- Create request.
- Record incident event.
- Record audit event.
- Queue relevant notification separately.

The request remains pending until the configured authorized workflow records an outcome.

### 12.5 Concurrency handling

Use a version field or equivalent optimistic concurrency mechanism for incidents and tasks. When a stale update is submitted:
- Reject the stale write.
- Return a conflict response.
- Let the client reload the current state.
- Preserve the successful update and its event history.

---

## 13. Synthetic seed data

The demo environment should contain fabricated records only.

Suggested seed set:
- Three to five fictional hospitals in a clearly labelled demo network.
- A small number of fictional staff accounts with different roles.
- Facility capabilities with varied freshness and verification states.
- Synthetic incidents in different workflow states.
- Tasks assigned to fictional departments.
- Example cancellation, destination-change, referral and non-arrival histories.
- Example notification success and failure records.

Do not use real patient names, phone numbers, medical narratives or identifiable location trails in demo fixtures. Use obviously fictional values and mark records with `is_demo = true`.

---

## 14. Migration and implementation approach

After this document is approved and the implementation task is authorized:

1. Confirm final entity names and field requirements.
2. Define the role/permission matrix.
3. Implement SQLAlchemy models and database constraints from this logical model.
4. Create the first Alembic migration for organizations, users, memberships and roles.
5. Add incident and report entities.
6. Add event history and hospital routing.
7. Add tasks and task history.
8. Add facility declarations.
9. Add referrals, requests and notifications.
10. Add indexes and constraints based on implemented query patterns.
11. Create synthetic seed data.
12. Add automated integrity, authorization and tenant-isolation tests.
13. Review schema changes before each migration is applied.

Do not create all future integration tables just because they appear in this document. Implement only approved MVP scope.

---

## 15. Open database decisions

1. **Database technology:** PostgreSQL is approved; exact supported server version and local/hosted operating mode must be selected in `SETUP.md`.
2. **Patient identity:** whether any persistent patient profile is needed; default MVP proposal is incident-scoped identity only.
3. **Reporter contact verification:** whether OTP is required, optional or deferred; OTP values must never be stored in plaintext.
4. **Report versioning:** full version snapshots versus structured amendment events.
5. **Active hospital rule:** whether one hospital may actively coordinate an incident at a time or whether a controlled multi-hospital workflow is required.
6. **Location retention:** precision, access and retention period.
7. **Audio retention:** default proposal is no raw audio storage.
8. **Availability data:** which capability/availability declarations are realistic for the prototype and how their freshness is represented.
9. **Public status access:** secure-link or one-time-code mechanism.
10. **Retention and deletion:** exact policy after legal and partner review.
11. **Platform administrator role:** whether the MVP needs a platform-wide support role and what it may access.
12. **Reporting model:** live transactional queries initially or a separate reporting projection later.

---

## 16. Database approval checklist

- [ ] Core entities and relationships are understandable.
- [ ] Patient/reporter data is incident-scoped by default; persistent patient profiles are deferred.
- [ ] Public incident reference is not an access credential.
- [ ] Reporter input, transcript, AI draft and verified values remain distinguishable.
- [ ] Incident and task history are append-only from normal application operations.
- [ ] Hospital membership and role relationships support hospital-level isolation.
- [ ] Hospital routing and explicit acceptance are represented separately.
- [ ] Facility capabilities and availability include source, verification and freshness.
- [ ] Cancellation and destination change are requests with separately recorded outcomes.
- [ ] Referral is distinct from confirmed transport.
- [ ] Notification delivery is separate from business workflow state.
- [ ] Critical multi-record operations are transactional.
- [ ] Concurrency and idempotency are addressed.
- [ ] Sensitive data classification and retention questions are understood.
- [ ] Demo data is synthetic and visibly marked.
- [ ] No SQL, migrations or application code are authorized until the relevant database design and a specific implementation task are approved.

---

## 17. Database design summary

The GoldenHours MVP should use a relational model centered on incidents, with separate records for reporter-submitted information, hospital routing and decisions, task coordination, facility declarations, requests, referrals, notifications and audit history.

Hospital membership and roles define access boundaries. The public incident reference is not a credential. Reporter input, transcription, AI drafts and staff verification remain distinguishable. Important state changes are preserved as events, and critical updates are transactional.

The model deliberately avoids persistent patient profiles, raw audio retention, ambulance dispatch entities and broad hospital inventory management in the first MVP. Those features require separate justification and approval.

**This document defines the proposed database model only. It does not authorize SQL, migrations, database setup or application code.**
