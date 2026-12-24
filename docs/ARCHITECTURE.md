# GoldenHours — System Architecture

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Parent documents:** `PRD.md` (approved), `DESIGN.md` (approved)  
**Implementation status:** Architecture specification only; no application code is authorized.

---

## 1. Purpose

This document defines the proposed technical structure of GoldenHours: its logical components, trust boundaries, data flow, integration boundaries, security controls, deployment shape and major technical decisions.

It is intentionally written before implementation. It does not create source code, database migrations, API endpoints or infrastructure.

The architecture must support the approved MVP: a simulation-first emergency pre-arrival coordination platform with a patient/reporter experience and a secured hospital operations workspace.

## 2. Architecture goals

The system should:

1. Support a no-account patient/reporter intake flow while protecting submitted incident information.
2. Provide authenticated, hospital-scoped access for staff.
3. Preserve a reliable, auditable history of important incident events and decisions.
4. Separate reported information, transcription, AI-generated summaries and staff-verified information.
5. Support explicit hospital acceptance, preparation tasks, arrival confirmation, destination changes, cancellation, non-arrival review and referrals.
6. Make stale or simulated facility capability information visible.
7. Remain useful when optional services such as speech transcription, maps or notifications are unavailable.
8. Be simple enough for a small team to build, test and demonstrate.
9. Avoid premature microservices, complex infrastructure and unvalidated real-hospital integrations.
10. Provide a safe path from a synthetic-data prototype to a carefully governed pilot.

## 3. Architecture principles

- **Modular monolith first:** one deployable backend with clear internal modules is preferred for the MVP.
- **API-first boundaries:** browser clients communicate with the backend through documented APIs; they do not access the database directly.
- **Server-side authorization:** hiding a button in the UI is never an access-control mechanism.
- **Human authority:** consequential workflow decisions are made by authorized users.
- **Event history:** important state changes are recorded as append-only audit events.
- **Data provenance:** store the source and verification status of important facts.
- **Secure by default:** collect the minimum information needed and restrict access by hospital and role.
- **Degrade gracefully:** failure of AI, speech, maps or messaging must not silently corrupt the incident workflow.
- **Synthetic data for demos:** no real patient data is required for the MVP demonstration.
- **Integration-ready, not integration-dependent:** external services are behind adapters and are not prerequisites for the first demo.

---

## 4. System context

GoldenHours sits between a person reporting an emergency and participating hospital operations teams. It coordinates information and preparation; it does not replace emergency dispatch, ambulance services, hospital clinical systems or clinical judgement.

```mermaid
flowchart LR
    Reporter[Patient or Reporter]
    Staff[Hospital Staff]
    Admin[Hospital Administrator]
    GH[GoldenHours Platform]
    Emergency[Existing Emergency Services<br/>112 / 108 and local services]
    External[Optional External Services<br/>Maps, Speech, Messaging]
    Hospital[Hospital Systems<br/>Future integrations]

    Reporter -->|Incident information| GH
    GH -->|Permitted status updates| Reporter
    Staff -->|Review and operational decisions| GH
    Admin -->|Facility and access administration| GH
    GH -.->|Direct user action / referral guidance| Emergency
    GH <-->|Optional adapter interfaces| External
    GH -.->|Future approved integrations| Hospital
```

### 4.1 System boundary

**Inside the MVP boundary**
- Patient/reporter web experience.
- Hospital staff web workspace.
- Backend application and business rules.
- Persistent application database.
- Authentication and role enforcement for hospital users.
- Incident event history and operational audit trail.
- Simulated hospital capability data.
- Simulated or development-only notification delivery.
- Synthetic-data reporting and analytics.

**Outside the MVP boundary**
- Emergency call-centre or 112/108 dispatch systems.
- Ambulance dispatch, fleet management or live ambulance tracking.
- Clinical diagnosis, triage scoring or treatment recommendations.
- Production hospital EMR/HMIS integrations.
- Live bed, blood, medicine, oxygen or equipment inventory guarantees.
- Payment processing.
- Production-grade multi-region disaster recovery.
- Automated patient identity verification.

The platform must not claim that an ambulance has been dispatched unless an authorized external integration confirms that event.

---

## 5. Logical architecture

```mermaid
flowchart TB
    subgraph Clients["Client applications"]
        PatientUI[Patient / Reporter Web App]
        HospitalUI[Hospital Operations Web App]
    end

    subgraph Edge["Application entry"]
        WebEntry[HTTPS Entry / Reverse Proxy]
        API[Backend API]
    end

    subgraph Backend["Backend modular monolith"]
        Identity[Identity and Access]
        Incident[Incident Intake and Lifecycle]
        Intake[Speech / Transcript and Summary Orchestration]
        Matching[Facility Candidate Matching]
        HospitalOps[Hospital Decisions and Task Coordination]
        Facility[Facility Capability Registry]
        Notify[Notification Orchestration]
        Reports[Operational Reporting]
        Audit[Audit and Event History]
    end

    subgraph Data["Persistence"]
        DB[(Relational Database)]
        Object[(Optional Encrypted Object Storage)]
    end

    subgraph Adapters["External service adapters"]
        Speech[Speech Provider Adapter]
        Geo[Geolocation / Maps Adapter]
        Message[SMS / Email / Push Adapter]
    end

    PatientUI --> WebEntry
    HospitalUI --> WebEntry
    WebEntry --> API
    API --> Identity
    API --> Incident
    API --> Intake
    API --> Matching
    API --> HospitalOps
    API --> Facility
    API --> Notify
    API --> Reports
    API --> Audit
    Identity --> DB
    Incident --> DB
    Intake --> DB
    Intake -.-> Object
    Matching --> DB
    HospitalOps --> DB
    Facility --> DB
    Notify --> DB
    Reports --> DB
    Audit --> DB
    Intake -.-> Speech
    Matching -.-> Geo
    Notify -.-> Message
```

This is a logical view. It does not require every module to run as a separate service or process.

## 6. Proposed application components

### 6.1 Patient / reporter web client

Responsibilities:
- Render the no-account intake journey.
- Request microphone or location permission only when needed and after explanation.
- Provide voice and manual input.
- Display transcript and AI summary as unverified until reviewed.
- Submit confirmed incident information.
- Display a secure incident status view.
- Provide recovery and retry states.

The client must not:
- Make hospital acceptance decisions.
- calculate or assert clinical urgency.
- Store long-lived sensitive incident information in ordinary browser storage.
- Call AI or external service providers directly with patient information unless a separately approved privacy and security design explicitly permits it.

### 6.2 Hospital operations web client

Responsibilities:
- Authenticate hospital staff.
- Display only incidents the signed-in user is authorized to access.
- Present the live queue and incident workspace.
- Submit accept, decline and clarification decisions.
- Display and update preparation tasks.
- Display facility capability freshness.
- Provide authorized reporting and administration screens.

The client is a presentation layer. All access checks, state transitions and validation are enforced by the backend.

### 6.3 Backend API and application layer

Responsibilities:
- Validate requests and input.
- Enforce identity, role and hospital scope.
- Apply incident lifecycle rules.
- Coordinate module operations in transactions where required.
- Record audit events for consequential actions.
- Provide stable API contracts to both clients.
- Handle optional integrations through adapters.
- Return clear errors and current workflow state.

The MVP should use one backend deployment with internal module boundaries rather than independently deployed microservices.

### 6.4 Relational database

Stores:
- Hospital and facility configuration.
- Staff accounts, roles and hospital memberships.
- Incidents and reported information.
- Transcription and summary metadata.
- Incident status and event history.
- Preparation tasks and assignments.
- Facility capability declarations and freshness metadata.
- Notification attempts and delivery status.
- Audit events.
- Synthetic demonstration data.

The exact schema and relationships are defined in `DATABASE.md`, which must be prepared separately after this document is approved.

### 6.5 Optional object storage

Only needed if the approved design later stores audio recordings or uploaded documents. The MVP should prefer not to retain raw audio. If files are required:
- Use private storage, not public buckets.
- Encrypt in transit and at rest.
- Use short-lived authorized download links.
- Apply retention and deletion rules.
- Record access events.
- Never store files in a publicly served frontend directory.

### 6.6 Background processing

Some operations may take longer than a normal web request, such as sending notifications or processing a transcription. For the MVP:
- Start with a small background-job mechanism only where it is genuinely needed.
- Persist the job intent and outcome.
- Make jobs retryable and idempotent.
- Record failures and expose them to authorized operators.
- Do not make a successful incident submission depend on a nonessential notification being delivered.

A dedicated message broker is not required for the first prototype unless implementation testing demonstrates a real need.

---

## 7. Recommended MVP deployment shape

The simplest credible MVP is a server-rendered web application, one FastAPI backend application and one managed relational database. FastAPI serves HTML pages rendered with Jinja2; Bootstrap provides responsive styling; HTMX requests focused HTML fragments for dynamic interactions such as hospital queue updates. The browser does not connect directly to PostgreSQL.

```mermaid
flowchart TB
    User[Browser: Patient / Reporter]
    Operator[Browser: Hospital Staff]
    Hosting[Web Hosting / HTTPS]
    Backend[FastAPI Application<br/>Jinja2 Templates + HTMX Endpoints]
    Database[(Managed PostgreSQL Database)]
    Optional[Optional Providers<br/>Speech / Maps / Messaging]

    User -->|HTTPS page and form requests| Hosting
    Operator -->|HTTPS page and HTMX requests| Hosting
    Hosting -->|Page, HTML fragment and API routes| Backend
    Backend -->|SQLAlchemy / private connection| Database
    Backend -.->|Only when configured| Optional
```

### 7.1 Environments

Maintain separate environments:

| Environment | Purpose | Data |
|---|---|---|
| Local development | Developer workflow and automated tests | Synthetic fixtures |
| Demo / staging | Portfolio demonstration and review | Synthetic data only |
| Production pilot | Only after formal approval and readiness review | Governed real data, if approved |

Never copy real patient data into local development or public demo environments.

### 7.2 Deployment requirements

- HTTPS for all environments exposed beyond localhost.
- Secrets supplied through environment configuration or a managed secret store.
- Database not publicly exposed.
- Separate credentials for each environment.
- Automated database backups for any environment holding important data.
- Health checks for the backend and database connectivity.
- Centralized application logs without unnecessary patient details.
- A documented rollback procedure.
- Dependency and container image updates through a controlled process.

The actual hosting provider, deployment platform and infrastructure configuration remain undecided. The application architecture is server-rendered through FastAPI and Jinja2, with HTMX for focused dynamic page updates.

---

## 8. Approved technology stack

**Decision status:** Approved by the project owner on 24 December 2026.

The MVP will use a Python-first, server-rendered web approach. React, TypeScript and Tailwind CSS are not part of the approved stack. The aim is to keep the frontend approachable while still supporting a responsive reporter experience and a dynamic hospital operations dashboard.

| Layer | Approved technology | Role | Decision |
|---|---|---|---|
| Page structure | HTML | Semantic page content and forms | Approved |
| Styling | CSS + Bootstrap | Responsive layout and reusable UI patterns | Approved |
| Server-side templates | Jinja2 | Render HTML pages using FastAPI | Approved |
| Dynamic interactions | HTMX | Request and replace focused HTML fragments without a large frontend framework | Approved |
| Backend | Python + FastAPI | Routing, validation, authorization and business workflows | Approved |
| Database | PostgreSQL | Relational integrity, transactions and auditability | Approved |
| ORM | SQLAlchemy | Database access through Python models and queries | Approved |
| Migrations | Alembic | Version and apply database schema changes | Approved |
| API description | OpenAPI (FastAPI-generated) | Document and inspect JSON API contracts | Approved |
| Backend testing | Pytest | Unit, service, API and integration tests | Approved |
| Browser testing | Playwright | End-to-end checks of reporter and hospital workflows | Approved |
| Hosting | Managed web hosting + managed PostgreSQL | Hosting direction; provider remains undecided | Direction approved; provider pending |

### 8.1 How the web interface works

1. A browser requests a page from the FastAPI application.
2. FastAPI loads the required data through the application/service layer.
3. Jinja2 renders an HTML template and returns it to the browser.
4. Bootstrap classes and project CSS control responsive presentation.
5. When a user performs a dynamic action, HTMX sends a normal HTTP request to a FastAPI route.
6. FastAPI validates permissions and business rules, updates data when authorized, and returns a small HTML fragment or an appropriate response.
7. HTMX replaces the relevant part of the page.

The backend remains responsible for all authorization, validation and incident lifecycle decisions. HTMX is a user-interface convenience, not a security boundary. JSON API routes may still be provided where required by documented integrations or clients.

### 8.2 Stack selection criteria

The approved stack was selected to prioritize:
- User ability to learn, understand and maintain the project.
- A Python-first implementation with FastAPI.
- Server-rendered pages to avoid requiring a separate React application.
- Dynamic interactions with limited client-side JavaScript through HTMX.
- Responsive UI patterns through Bootstrap and semantic HTML.
- Relational integrity and auditable workflows through PostgreSQL.
- Clear database models and versioned schema changes through SQLAlchemy and Alembic.
- Automated backend and browser testing through Pytest and Playwright.
- A small-team local setup and a credible path to a hosted demo.

Do not add Redis, Kafka, Kubernetes, a vector database, a separate AI microservice or a complex cloud architecture unless a demonstrated requirement justifies it. Do not introduce React, a frontend build pipeline or another frontend framework without a new explicit architecture decision.

---

## 9. Core workflows and data flow

### 9.1 Incident intake

1. Reporter opens the public start page.
2. Client explains the service boundary and keeps emergency-service access visible.
3. Reporter enters information through voice or manual input.
4. Backend validates and stores only the fields needed for the draft workflow.
5. Optional transcription service returns a transcript.
6. Optional summarization service may create a structured draft summary.
7. Client labels transcript and summary as unverified and asks the reporter to review.
8. Reporter confirms and submits.
9. Backend creates the incident and its initial event in a database transaction.
10. Backend returns a non-sequential public incident reference and a separate secure status-access mechanism.
11. Matching workflow identifies candidate participating facilities using only available, timestamped facility data.
12. Hospital notification is attempted; delivery outcome is recorded separately from incident submission.

**Important:** failure of speech, AI, maps or notifications must not silently discard the incident. Manual input and human coordination remain available.

### 9.2 Hospital review and acceptance

1. Authorized staff sign in.
2. Backend scopes queue results to the active hospital and user's permissions.
3. Staff open an incident and review reported information and its provenance.
4. Staff explicitly accept, decline or request clarification.
5. Backend validates the user's permission and the current incident state.
6. Backend saves the decision and audit event atomically.
7. If accepted, the preparation workflow becomes available.
8. Relevant notification attempts are recorded.

### 9.3 Preparation and arrival

1. Authorized staff create or assign configured preparation tasks.
2. Assigned teams acknowledge, start, block or complete tasks.
3. Every consequential update records actor and timestamp.
4. Backend evaluates the hospital's configured readiness rule.
5. “Ready for arrival” is shown only when the configured required tasks have been completed by authorized users.
6. Arrival is recorded by an authorized hospital user or a future verified integration.
7. The incident is closed only through an authorized workflow.

### 9.4 Destination change, cancellation and non-arrival

These are separate lifecycle events, not automatic side effects of GPS movement.

- A reporter can submit a destination-change or cancellation request.
- Backend records the request and its source.
- Hospital staff are notified through the configured workflow.
- Authorized staff record acknowledgement and the final outcome.
- Lack of location updates or movement never causes automatic cancellation.
- If arrival is not confirmed, the incident enters a non-arrival review state according to a configurable operational policy.
- Follow-up attempts and outcomes are recorded.
- Historical events are retained according to the approved retention policy.

### 9.5 Referral / transfer

- A referral request is created by an authorized user.
- Receiving facility is selected from known participating facilities or recorded as an external destination with clear status.
- The receiving facility must explicitly accept where the workflow supports acceptance.
- A referral request is not the same as a confirmed transfer.
- The source hospital, receiving hospital and status changes are recorded.
- No ambulance or transport dispatch is implied unless a verified integration confirms it.

---

## 10. Incident lifecycle and state management

The incident lifecycle must be controlled by backend state-transition rules, not by arbitrary frontend updates.

Suggested high-level lifecycle:

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted: Reporter confirms
    Submitted --> AwaitingReview
    AwaitingReview --> Accepted: Hospital accepts
    AwaitingReview --> Declined: Hospital declines
    AwaitingReview --> ClarificationRequested
    ClarificationRequested --> AwaitingReview: Information received
    Accepted --> Preparing
    Preparing --> ReadyForArrival: Required tasks complete
    ReadyForArrival --> ArrivalConfirmed
    Accepted --> ArrivalConfirmed: Arrival recorded
    Preparing --> DestinationChangeRequested
    ReadyForArrival --> DestinationChangeRequested
    DestinationChangeRequested --> Preparing: Destination retained
    DestinationChangeRequested --> Referred: Referral workflow
    Accepted --> CancellationRequested
    Preparing --> CancellationRequested
    CancellationRequested --> Cancelled: Authorized outcome
    Accepted --> NonArrivalReview
    Preparing --> NonArrivalReview
    ReadyForArrival --> NonArrivalReview
    NonArrivalReview --> ArrivalConfirmed: Arrival verified
    NonArrivalReview --> Referred: Referral confirmed
    NonArrivalReview --> Closed: Authorized closure
    ArrivalConfirmed --> Closed
    Declined --> Closed
    Cancelled --> Closed
```

This diagram is a conceptual starting point. The final state model must handle repeated updates, late arrival, duplicate events, multiple candidate hospitals and referral edge cases. `DATABASE.md` and `API.md` must specify the authoritative transition rules and concurrency handling.

### 10.1 State-transition rules

- Validate every transition on the backend.
- Check the actor's role and hospital scope.
- Reject invalid or stale transitions with a clear conflict response.
- Use idempotency keys for retryable submissions and actions where appropriate.
- Record previous state, new state, actor, timestamp and reason.
- Never overwrite the event history to make an incident appear to have followed a different path.
- Treat notification delivery as a separate state from the incident's business state.

---

## 11. AI, speech and data provenance architecture

AI is an optional assistance layer, not the authority for emergency decisions.

### 11.1 Permitted MVP use

- Speech-to-text transcription, if a suitable provider is approved.
- Converting reporter-provided text into a structured draft summary.
- Identifying missing or ambiguous fields for human review.
- Supporting language normalization, if tested and approved.

### 11.2 Prohibited use

- Diagnosing a patient.
- Predicting clinical deterioration or assigning a definitive severity score.
- Recommending treatment, medication or procedures.
- Selecting or accepting a hospital on behalf of staff.
- Automatically cancelling an incident.
- Marking information as verified without an authorized human action.

### 11.3 Provenance model

For every AI-assisted field, preserve enough metadata to distinguish:
- Original reporter input.
- Speech transcript.
- AI-generated draft.
- Reporter-confirmed value.
- Hospital staff-verified value.
- Unknown / not provided.

Store provider/model metadata and processing timestamps only where necessary and approved. Avoid retaining full prompts or sensitive payloads in ordinary application logs.

### 11.4 Failure behaviour

- If speech transcription fails, show manual entry.
- If AI summarization fails, retain the reporter's original text.
- If confidence is low or content is ambiguous, mark it for human correction.
- Do not invent values to fill missing fields.
- Never block access to established emergency services while an AI process runs.

---

## 12. Facility matching architecture

For the MVP, matching is a transparent operational filter over synthetic facility data.

Potential inputs:
- Facility participation status.
- Declared service capabilities.
- Declared availability and its timestamp.
- Approximate geographic distance, where location is available.
- Hospital-defined routing constraints, if validated.

Outputs:
- Candidate facility list.
- Reasons a facility appears in the list.
- Data freshness and source.
- Explicit warning that availability is not guaranteed.
- Hospital acceptance status, which remains a separate human decision.

Do not create a clinical suitability score. Do not present a stale bed count or unverified capability as live truth. Matching rules should be deterministic, documented and testable.

---

## 13. Security and privacy architecture

This section establishes design requirements; it is not a substitute for a formal security, privacy or legal review before a real-world pilot.

### 13.1 Trust boundaries

1. Public, unauthenticated reporter browser.
2. Authenticated hospital staff browser.
3. Backend application.
4. Database and private file storage.
5. External service providers.
6. Hospital-specific tenant / data boundary.

Treat all client input and all external provider responses as untrusted.

### 13.2 Authentication and authorization

- Patient/reporter intake does not require a user account.
- Hospital staff must authenticate.
- Enforce role-based access and hospital-level scoping on every protected request.
- Use least privilege.
- Restrict staff administration and reporting exports to authorized roles.
- Use secure session handling, expiration and revocation.
- Protect sensitive status access with an unguessable, time-limited or otherwise secure mechanism; an incident reference alone must not grant access.
- Do not expose secrets or authorization tokens in URLs, logs or analytics.

### 13.3 Data protection

- HTTPS in transit.
- Encryption at rest through the selected hosting/database services.
- Minimize collection and display.
- Avoid raw audio retention unless a clear approved need exists.
- Avoid sensitive content in application logs, analytics and notification previews.
- Define retention, deletion, backup and incident-response procedures before real patient data is introduced.
- Separate synthetic demo data from any future pilot data.
- Review external providers' data handling and contractual terms before sending sensitive information.

### 13.4 Auditability

Record at minimum:
- Staff sign-in and relevant access events.
- Incident creation and submission.
- Hospital acceptance, decline and clarification.
- Task assignment and status changes.
- Capability updates.
- Destination-change and cancellation requests and outcomes.
- Referral creation and acceptance.
- Arrival and closure.
- Role and permission changes.
- Sensitive exports and administrative actions.

Audit records should be append-only from the application perspective and protected from ordinary user editing.

### 13.5 Security controls to validate

- Input validation and output encoding.
- Protection against cross-site scripting and request forgery as applicable to the chosen session model.
- Rate limiting and abuse protection on public endpoints.
- Secure password storage or approved identity provider.
- Session cookie security if cookie-based sessions are selected.
- CORS restricted to known application origins.
- Dependency vulnerability review.
- Backup access controls.
- Secrets management.
- Access-control tests for cross-hospital data leakage.
- Security review before any real-world pilot.

---

## 14. Reliability, concurrency and failure handling

### 14.1 Data consistency

Use database transactions for related critical writes, such as:
- Creating an incident and its initial event.
- Recording a hospital decision and its audit event.
- Updating a task and its task-history event.
- Recording a cancellation outcome and its audit event.

If an external notification fails after the transaction commits, keep the incident state and record the failed notification separately.

### 14.2 Duplicate requests

- Use idempotency controls for incident submission and other retry-prone operations.
- Prevent duplicate hospital decisions caused by repeated clicks or network retries.
- Return the existing result when a safe idempotent retry is recognized.
- Do not silently merge two incidents merely because their details look similar.

### 14.3 Concurrent updates

- Use version checks or equivalent concurrency controls for incidents and tasks.
- If another staff member updates a record, return a conflict response and ask the client to refresh.
- Do not let a stale browser overwrite a newer hospital decision.
- Record the actor and timestamp of each accepted update.

### 14.4 Degraded operation

| Failure | Expected behaviour |
|---|---|
| Speech provider unavailable | Manual text entry remains available |
| AI summarization unavailable | Original reporter text is retained |
| Maps / geocoding unavailable | Manual location entry remains available |
| Notification provider unavailable | Record delivery failure; show it to authorized staff |
| Database unavailable | Do not claim submission succeeded; show a safe retry path |
| Browser loses connection | Show disconnected state and last successful update time |
| Hospital queue updates delayed | Mark data delayed; do not imply it is live |
| External hospital integration unavailable | Continue with the approved manual workflow |
| Background job fails | Persist failure, retry safely and expose operational status |

The MVP must not promise uninterrupted emergency-grade availability. Its demonstration environment should clearly identify itself as a prototype.

---

## 15. Observability and operational monitoring

Capture technical health without collecting unnecessary patient details.

### 15.1 Technical metrics

- API request volume and latency.
- API error rates.
- Database connection and query health.
- Background job queue depth and failures, if a queue is used.
- Notification provider success/failure rates.
- Speech / AI provider latency and error rates.
- Frontend error rates.
- Application availability and health-check results.

### 15.2 Operational metrics

Operational KPIs are defined in the PRD and displayed in the hospital reporting experience. They must use clear event timestamps and denominators.

Examples:
- Time from submission to first hospital acknowledgement.
- Time from submission to hospital decision.
- Time from acceptance to configured task readiness.
- Arrival confirmation rate.
- Referral counts and outcomes.
- Cancellation and non-arrival review counts.
- Task blockers and completion patterns.

Do not confuse technical processing time with hospital operational response time.

### 15.3 Logging rules

- Use structured logs.
- Include correlation/request IDs.
- Avoid full patient narratives, phone numbers, tokens and precise location in ordinary logs.
- Restrict log access.
- Define log retention.
- Ensure error messages shown to users do not reveal stack traces or secrets.

---

## 16. Testing strategy

The architecture must support automated tests at several levels.

### 16.1 Unit tests

Test:
- Incident state-transition rules.
- Role and hospital-scope authorization rules.
- Task readiness calculation.
- Facility capability freshness rules.
- Matching logic.
- Idempotency behaviour.
- Data validation and provenance rules.

### 16.2 Integration tests

Test:
- API and database transactions.
- Incident creation and audit-event creation.
- Hospital decision and event recording.
- Task updates and concurrency conflicts.
- Notification adapter success/failure.
- Speech/AI adapter success/failure using mocks.
- Secure incident status access.
- Hospital data isolation.

### 16.3 End-to-end tests

Test complete synthetic journeys:
1. Reporter submits an incident manually.
2. Reporter submits using simulated transcription and reviews the result.
3. Hospital accepts and assigns tasks.
4. Tasks reach configured readiness.
5. Arrival is confirmed.
6. Hospital declines and records a reason.
7. Reporter requests a destination change.
8. Cancellation is requested and resolved.
9. Incident enters non-arrival review.
10. Referral is created and receiving facility acceptance is recorded.

### 16.4 Safety and security tests

- Unauthorized user cannot access hospital workspace.
- Staff from Hospital A cannot access Hospital B's incidents.
- Patient status access cannot be guessed from the public incident reference.
- AI-generated content cannot directly trigger a consequential state transition.
- Stale location does not cause cancellation.
- Stale facility capability is visibly labelled.
- Notification failure does not reverse a saved incident.
- Audit events cannot be edited through ordinary application functions.

The detailed test cases and test data strategy will be specified in `TESTING.md`.

---

## 17. Architecture decisions and trade-offs

| Decision | Proposed direction | Reason | Status |
|---|---|---|---|
| Deployment style | Modular monolith | Small-team simplicity and clear boundaries | Proposed |
| Client structure | Two web experiences sharing API contracts | Different user needs and access levels | Proposed |
| Backend structure | One API application with internal modules | Avoid premature service complexity | Proposed |
| Database | PostgreSQL | Transactions, relationships and auditability | Approved; exact server version to verify |
| Incident history | Append-only event/audit records | Traceability of consequential actions | Proposed |
| AI | Optional adapter, human-reviewed output | Keeps AI non-authoritative | Proposed |
| Matching | Transparent deterministic operational filtering | Explainability and testability | Proposed |
| Notifications | Adapter-based, non-blocking | Provider can change; delivery is not submission | Proposed |
| Real hospital integrations | Deferred | Requires partnerships and security review | Deferred |
| Raw audio storage | Avoid by default | Data minimization | Proposed |
| Demo data | Synthetic only | Safe portfolio demonstration | Required |

---

## 18. Key risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Scope expands into a full HMIS or ambulance platform | Delivery becomes unrealistic | Keep the MVP focused on pre-arrival coordination |
| Hospital data is stale | Misleading facility matching | Show source and freshness; require explicit acceptance |
| AI summary changes reported meaning | Incorrect handover | Preserve original input, label draft, require human review |
| Cross-hospital data exposure | Serious privacy breach | Server-side tenant scoping and automated isolation tests |
| Notification failure is mistaken for incident failure | Missed workflow | Separate business state from delivery state |
| Network loss causes duplicate incidents | Confusing queue | Idempotency and safe retry behaviour |
| GPS inactivity is treated as non-arrival | Incorrect cancellation | Human follow-up; no automatic cancellation |
| Unvalidated clinical workflow | Unsafe operational assumptions | Validate with qualified hospital personnel before pilot |
| Real data enters demo environment | Privacy risk | Synthetic-only demo and environment separation |
| Over-engineering | Slower learning and delivery | Modular monolith and managed services |

---

## 19. Open architecture decisions

These decisions require founder review or later technical discovery:

1. **Technology stack:** the Python-first stack (FastAPI, Jinja2, HTMX, Bootstrap, PostgreSQL, SQLAlchemy, Alembic, Pytest and Playwright) is approved. Exact compatible dependency versions and package commands will be recorded in `SETUP.md` after verification.
2. **Hosting:** choose a low-cost managed deployment after comparing cost, region, security and operational requirements.
3. **Authentication:** choose managed identity or application-managed staff authentication.
4. **Live queue updates:** begin with polling or adopt server-sent events / WebSockets if the UX requires them.
5. **Speech service:** select only after evaluating English, Hindi and Odia performance, privacy, cost and fallback behaviour.
6. **AI provider:** select only after evaluating data handling, quality, cost and human-review controls.
7. **Location/maps provider:** determine whether the MVP needs geocoding or only browser location plus manual text.
8. **Notification channel:** decide whether the demo simulates notifications or sends messages to controlled test accounts.
9. **Secure patient status access:** choose a time-limited secure link, one-time code or another reviewed method.
10. **Retention policy:** define retention and deletion before any real patient data is processed.
11. **Hospital tenancy model:** confirm whether the first demo has one hospital or multiple synthetic hospitals.
12. **Real-time service expectations:** define only after workflow validation with participating hospitals.

---

## 20. Architecture approval checklist

- [ ] System boundary is understood: coordination platform, not emergency dispatch or clinical decision support.
- [ ] Patient and hospital experiences are separate clients using a shared backend.
- [ ] Modular monolith is accepted as the MVP deployment approach.
- [ ] Hospital access is authenticated and scoped by hospital and role.
- [ ] Incident lifecycle transitions are backend-controlled and auditable.
- [ ] Reporter input, transcript, AI summary and staff-verified information remain distinguishable.
- [ ] AI is optional and cannot make clinical or consequential workflow decisions.
- [ ] Facility matching uses timestamped declarations and never guarantees availability.
- [ ] Notification delivery is separate from incident submission state.
- [ ] Cancellation, destination change and non-arrival are distinct human-reviewed workflows.
- [ ] Synthetic data is used for development and demonstration.
- [ ] Security, privacy, retention and pilot-readiness work is required before real patient data.
- [x] Approved technology stack is recorded: FastAPI, Jinja2, HTMX, Bootstrap, PostgreSQL, SQLAlchemy, Alembic, Pytest and Playwright.
- [ ] Exact supported dependency versions and setup commands are verified and recorded in `SETUP.md`.
- [ ] Open decisions are understood and will not be silently assumed during implementation.

---

## 21. Architecture summary

GoldenHours should begin as a **modular monolith** with two web experiences, one backend API and a relational database. The backend owns identity enforcement, hospital scoping, incident lifecycle rules, task coordination, facility declarations and audit history.

Speech, AI, maps and messaging are optional integrations behind adapters. Their failure must not silently discard reporter input or create false workflow states. AI output remains a human-reviewed draft. Hospital acceptance and operational readiness remain explicit human actions.

The MVP uses synthetic data and does not integrate with live emergency dispatch or hospital clinical systems. Real-world pilot use requires further workflow validation, security and privacy review, legal/regulatory assessment, and formal participation by qualified healthcare organizations.

**This document defines the proposed system architecture only. It does not authorize application code, database implementation or production deployment.**
