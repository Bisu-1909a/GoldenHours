# GoldenHours — Project Plan

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Product:** GoldenHours — Emergency pre-arrival coordination and hospital readiness  
**Related documents:** `PRD.md`, `DESIGN.md`, `ARCHITECTURE.md`, `DATABASE.md`, `API.md`, `AGENTS.md`  
**Implementation status:** Planning only. No application code or infrastructure is authorized by this document.

---

## 1. Purpose

This plan turns the approved GoldenHours product and technical documentation into a sequence of manageable, reviewable project phases.

The project will proceed one approved task at a time. Each phase has a goal, deliverables, dependencies, acceptance criteria and an approval gate. The plan is a roadmap, not permission to start implementation.

The initial target is a **simulation-first demonstrable prototype** using synthetic patient, incident and hospital data. A real-world hospital pilot is a separate programme requiring partnerships and clinical, operational, legal, privacy and security approvals.

## 2. Planning principles

1. **Safety before speed:** emergency-service access, clinical boundaries and privacy must be respected throughout.
2. **Validate before building:** unresolved product, workflow and technology decisions must be confirmed before they become implementation assumptions.
3. **One task at a time:** complete, verify, report and obtain approval before moving to the next task.
4. **Simulation before live integration:** demonstrate the workflow without sending real emergency alerts or handling real patient records.
5. **End-to-end value early:** prioritize a small complete workflow over many disconnected screens.
6. **Traceability:** connect each implemented feature to an approved requirement and acceptance criterion.
7. **No false operational claims:** simulated hospital capability, availability, acceptance and readiness must be visibly identified as simulated.

## 3. Project outcome

The first demonstrable release should allow a reviewer to understand and test the complete coordination concept:

- A reporter can create a simulated emergency incident without creating an account.
- The reporter can provide structured information, review it and submit it.
- The system creates a temporary incident reference.
- A simulated hospital can receive the incident, review it and explicitly accept or decline it.
- Authorized hospital staff can update operational preparation tasks.
- The incident can progress through arrival and closure, or through controlled cancellation, destination-change or non-arrival review.
- The system preserves an auditable history of important actions.
- A basic operational report can summarize synthetic demonstration activity.

This prototype demonstrates a coordination workflow. It does not prove clinical effectiveness, hospital capacity, ambulance dispatch, reduced mortality or real-time integration.

## 4. Delivery phases

### Phase 0 — Documentation and product decisions

**Goal:** Finish and approve the project documentation before implementation.

**Deliverables**
- Approved PRD, design, architecture, database and API specifications.
- Approved agent working rules.
- Approved project plan.
- Decisions register for unresolved questions.
- Confirmed initial prototype scope.

**Key activities**
1. Review each document for consistency and conflicting assumptions.
2. Confirm the first release's user journeys and excluded features.
3. Decide the initial demonstration geography or keep the prototype geography-neutral.
4. Confirm the approved stack is reflected in the repository setup guide and verify the local development environment before installation.
5. Define the initial synthetic-data scenario and demo roles.
6. Record decisions and update affected documents.

**Acceptance criteria**
- All required documentation is approved.
- No critical contradiction remains between the product, architecture, database and API documents.
- The approved stack is reflected consistently across documents, and exact versions and setup commands are verified before installation.
- The first implementation task has a clear scope and acceptance criteria.

**Approval gate:** Founder approves documentation closure and authorizes Phase 1.

### Phase 1 — Repository and development foundation

**Goal:** Establish a clean, reproducible project workspace.

**Deliverables**
- Agreed repository structure.
- Approved frontend/backend/database project scaffolding, if those components are part of the confirmed stack.
- Environment configuration example with no secrets.
- Formatting, linting and test commands.
- Basic health/status check for the local development environment.
- Updated setup instructions.

**Key activities**
1. Inspect the existing repository and preserve existing work.
2. Confirm or create the agreed folder structure.
3. Initialize only the approved technology components.
4. Add environment-variable examples and safe configuration handling.
5. Configure basic quality checks and a minimal test harness.
6. Verify that a new developer can follow the setup guide.

**Acceptance criteria**
- The project starts locally using documented steps.
- No credentials or real patient data are stored in the repository.
- Agreed quality checks run and their results are documented.
- No live third-party service is required for the initial local setup.

**Approval gate:** Founder reviews the foundation and approves Phase 2.

### Phase 2 — Core domain and synthetic demonstration data

**Goal:** Implement the minimum domain foundation needed for the simulated workflow.

**Deliverables**
- Approved core entities and relationships implemented in the selected persistence layer.
- Synthetic reporter, incident, hospital, staff-role and capability records.
- Controlled status and event-history handling.
- Repeatable local demo-data setup.

**Key activities**
1. Translate the approved database model into the chosen implementation.
2. Add validation for required fields and permitted state transitions.
3. Implement incident-scoped data access.
4. Implement hospital membership and role boundaries.
5. Record important actions in event history.
6. Create synthetic records clearly marked as demo data.

**Acceptance criteria**
- The implemented data model matches the approved database document.
- Synthetic demo data can be created repeatably.
- Hospital-scoped access is enforced by the backend.
- Invalid transitions and unauthorized access are rejected.
- Event history preserves consequential actions.

**Approval gate:** Founder reviews the domain foundation and approves Phase 3.

### Phase 3 — Reporter intake and incident submission

**Goal:** Deliver the reporter-facing simulated intake journey.

**Deliverables**
- Reporter intake interface.
- Structured incident draft.
- Input validation and review-before-submit step.
- Temporary incident reference.
- Safe simulated status view or confirmation.

**Key activities**
1. Implement the basic manual intake path first.
2. Capture who is reporting and who the patient is, where applicable.
3. Capture what happened and the reported symptoms/history fields defined in the approved requirements.
4. Clearly distinguish reported information from confirmed medical information.
5. Allow the reporter to review and correct the summary.
6. Submit the incident with retry-safe behaviour.
7. Provide a clear confirmation and emergency-service reminder.

**Acceptance criteria**
- A reporter can complete the core simulated journey without creating an account.
- Required fields are validated without forcing optional questions.
- The reporter can review and correct information before submission.
- Duplicate submissions are handled safely.
- The interface does not provide a diagnosis or treatment recommendation.
- The user is not led to believe that an ambulance has been dispatched or a hospital has accepted the incident.

**Approval gate:** Founder reviews the reporter journey and approves Phase 4.

### Phase 4 — Hospital queue and explicit response

**Goal:** Let a simulated hospital review incoming incidents and make an explicit response.

**Deliverables**
- Hospital staff sign-in/role boundary, according to the approved authentication design.
- Hospital incident queue.
- Incident detail view.
- Explicit accept, decline and clarification actions.
- Audit trail for hospital decisions.

**Key activities**
1. Implement hospital-specific queue access.
2. Display only the information required for the authorized hospital role.
3. Show incident details and source/provenance clearly.
4. Implement explicit accept and decline actions.
5. Implement clarification or information-request handling if included in the approved API.
6. Display clear status and timestamps.
7. Ensure submitted, accepted and dispatched states are never conflated.

**Acceptance criteria**
- Hospital users can access only their authorized hospital's records.
- A hospital response requires an authorized explicit action.
- The reporter submission alone never changes the hospital acceptance state.
- Decisions and changes are recorded in event history.
- Queue and detail views handle empty, loading and error states.

**Approval gate:** Founder reviews the hospital response journey and approves Phase 5.

### Phase 5 — Readiness tasks and arrival lifecycle

**Goal:** Demonstrate operational preparation after hospital acceptance.

**Deliverables**
- Hospital-defined preparation task list.
- Task ownership and status updates.
- Readiness summary with clear limitations.
- Arrival confirmation and incident closure.
- Cancellation, destination-change and non-arrival review paths.

**Key activities**
1. Implement only the preparation tasks agreed for the prototype.
2. Assign tasks to authorized hospital roles or teams.
3. Record task status changes and timestamps.
4. Derive a readiness summary from task states without presenting it as a clinical guarantee.
5. Implement arrival confirmation and closure.
6. Implement cancellation and destination-change requests with explicit handling.
7. Implement non-arrival review without automatic GPS-based cancellation.
8. Preserve the complete incident history.

**Acceptance criteria**
- Task updates are restricted to authorized users.
- Readiness is derived from recorded task states and is not a promise of capacity.
- Arrival and closure are explicit recorded events.
- Cancellation, destination change and non-arrival are handled without deleting history.
- GPS loss or lack of movement does not automatically cancel an incident.

**Approval gate:** Founder reviews the complete incident lifecycle and approves Phase 6.

### Phase 6 — Operational dashboard and reports

**Goal:** Show useful operational information from synthetic incidents.

**Deliverables**
- Basic hospital operations dashboard.
- Filterable incident list or summary.
- Basic report using approved definitions.
- Clear distinction between reported categories and confirmed diagnoses.

**Key activities**
1. Confirm metric definitions and date/time handling.
2. Display incident volume and workflow status.
3. Display acknowledgement, acceptance and readiness timing where timestamps support valid calculations.
4. Display referrals, cancellations and non-arrival review counts where available.
5. Identify missing or incomplete data rather than silently excluding it.
6. Add export only if included in the approved scope and access rules.

**Acceptance criteria**
- Metrics are calculated from recorded synthetic events.
- Each metric has a clear definition.
- Reported reasons are not labelled as confirmed diagnoses.
- No unsupported clinical outcome or mortality-reduction claim is displayed.
- Reports respect hospital data boundaries.

**Approval gate:** Founder reviews the dashboard and approves Phase 7.

### Phase 7 — Quality, accessibility and security hardening

**Goal:** Improve reliability and demonstrate responsible handling of the prototype.

**Deliverables**
- Core automated test coverage for critical workflows.
- Authorization and tenant-isolation tests.
- Input validation and error-handling checks.
- Responsive and accessibility review.
- Privacy and security review checklist.
- Known-limitations register.

**Key activities**
1. Test normal, invalid, duplicate and concurrent request paths.
2. Test unauthorized and cross-hospital access.
3. Test dependency failures and retry behaviour.
4. Test destination changes, cancellation and non-arrival edge cases.
5. Review keyboard navigation, focus, labels and status communication.
6. Review logs, configuration and synthetic-data handling.
7. Fix prioritized defects and document unresolved risks.

**Acceptance criteria**
- Critical workflow tests pass.
- No known critical authorization or tenant-isolation defect remains open.
- Important error and offline states are handled clearly.
- Accessibility checks and limitations are documented.
- The prototype is labelled as a simulation and its limitations are visible.

**Approval gate:** Founder approves the prototype for demonstration.

### Phase 8 — Portfolio presentation and demonstration

**Goal:** Package the prototype as a clear Business Analyst and software project portfolio case study.

**Deliverables**
- Demonstration scenario and test accounts using synthetic data.
- Short demo walkthrough.
- Architecture and workflow diagrams.
- Requirements-to-feature traceability summary.
- README and setup guide.
- Screenshots or a short recorded demonstration, using synthetic information only.
- LinkedIn/GitHub case-study material, if separately approved.

**Key activities**
1. Prepare a repeatable end-to-end demonstration.
2. Explain the problem, stakeholders and current/future workflow.
3. Show the reporter and hospital journeys.
4. Explain key requirements, data decisions, risks and trade-offs.
5. Present operational metrics with definitions and caveats.
6. Document what remains outside the prototype.

**Acceptance criteria**
- A reviewer can understand the problem and the prototype's boundaries.
- The demonstration can be repeated without real patient data or live emergency services.
- Claims are supported by implemented features or clearly labelled as future plans.
- Repository documentation is complete enough for a reviewer to follow.

**Approval gate:** Founder approves the portfolio release.

### Phase 9 — Real-world pilot discovery (separate from prototype delivery)

**Goal:** Determine whether a controlled pilot is feasible with real healthcare partners.

**This phase is not automatically included in the prototype.** It requires a separate explicit decision and approvals.

**Potential deliverables**
- Hospital and ambulance stakeholder discovery.
- Validated current-state workflow and operating procedures.
- Clinical governance and responsibility model.
- Data-protection and security assessment.
- Legal and regulatory review.
- Integration feasibility assessment.
- Pilot success measures and evaluation plan.
- Written partner approvals and operational escalation plan.

**Acceptance criteria**
- A qualified healthcare partner has agreed to participate.
- Clinical and operational responsibilities are documented.
- Privacy, security, legal and regulatory requirements have been reviewed by appropriate professionals.
- Integrations and fallback procedures have been validated.
- A controlled pilot plan has separate written approval.

**Approval gate:** No live pilot, real patient data or real emergency notification until all required approvals are obtained.

## 5. Cross-phase requirements

The following requirements apply to every phase:

| Area | Required practice |
|---|---|
| Safety | Preserve access to existing emergency services; no diagnosis or treatment automation. |
| Privacy | Synthetic data for development and demonstrations; minimize access to sensitive information. |
| Security | Backend authorization, role checks and hospital/tenant isolation. |
| Auditability | Preserve consequential workflow events and actor/timestamp provenance. |
| Reliability | Validate inputs, handle retries and prevent invalid state transitions. |
| Accessibility | Plain language, keyboard access, non-colour status cues and responsive layouts. |
| Transparency | Distinguish simulated, reported, AI-drafted, verified and confirmed information. |
| Evidence | Do not present unverified statistics or product impact claims as facts. |
| Approval | No phase or task starts without the required user approval. |

## 6. Priority order for the first demonstrable release

The following is the proposed priority order. It is not a commitment to build every listed feature if validation changes the scope.

**P0 — Required for the core demonstration**
- Synthetic-data environment.
- Reporter manual intake and review.
- Incident submission and temporary reference.
- Hospital queue and explicit accept/decline.
- Hospital preparation tasks and status history.
- Arrival and closure.
- Safe cancellation, destination-change and non-arrival handling.
- Basic operational summary.
- Role-based access and hospital data isolation.

**P1 — Add only if time, validation and approved scope allow**
- Voice capture and transcription.
- AI-assisted structuring/summarization with human review.
- Location capture and map display.
- Simulated notifications.
- Additional operational filters and report exports.

**P2 — Deferred until a separate validated decision**
- Live ambulance dispatch or tracking.
- Live hospital-system integrations.
- Real-time bed, blood, oxygen, staff or equipment availability.
- Real patient data and live emergency workflows.
- Clinical decision support or automated triage.
- Multi-region production rollout.
- Predictive analytics or outcome claims.

The manual reporter path is prioritized before voice and AI so that the core workflow remains testable when speech, network or AI services are unavailable.

## 7. Dependencies and decision gates

| Decision or dependency | Needed before |
|---|---|
| Documentation consistency review | Closing Phase 0 |
| Approved stack recorded in architecture and PRD; exact compatible versions and setup commands verified | Phase 1 setup |
| Repository inspection and preservation plan | First file changes |
| Authentication and role model confirmation | Hospital-facing implementation |
| Approved incident state transitions | Incident workflow implementation |
| Metric definitions | Phase 6 |
| Synthetic-data scenario and demo roles | Phase 2 |
| Provider selection and privacy review | Any external speech, AI, maps or notification integration |
| Clinical/operational partner and formal review | Any real-world pilot |

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Scope grows into a full hospital information system | Keep the product focused on pre-arrival coordination and readiness. |
| Users mistake the prototype for a live emergency service | Label simulation clearly and keep emergency-service guidance visible. |
| Inaccurate or stale hospital capability data | Use synthetic data in the prototype; timestamp and verify any future live data. |
| AI summary changes the meaning of reported information | Preserve source text, mark AI output as a draft and require human review. |
| Voice or network failure blocks intake | Keep manual entry and clear retry/fallback paths. |
| GPS errors cause incorrect cancellation | Never infer cancellation or non-arrival solely from movement data. |
| Hospital data becomes visible across organizations | Enforce backend tenant isolation and test it. |
| Unclear metric definitions produce misleading reports | Define each metric before dashboard implementation. |
| Early integration work consumes time before core workflow is validated | Simulate external services first; integrate only after approval. |
| Unverified public statistics weaken credibility | Use authoritative sources and clearly label uncertainty. |

## 9. Progress tracking

Maintain a task tracker with, at minimum, these fields:

- Task ID.
- Phase.
- Task name.
- Requirement or document reference.
- Priority.
- Dependencies.
- Acceptance criteria.
- Status: `Not Started`, `Planned`, `In Progress`, `Blocked`, `In Review`, `Approved`, or `Done`.
- Files affected.
- Verification result.
- Decision or approval reference.

A task is not `Done` merely because code was written. It must meet its acceptance criteria, pass the relevant verification, be reported to the user and receive the required approval.

Update the project task tracker and memory/continuity notes after each approved implementation task, if those project files have been established.

## 10. Proposed immediate next steps

After this plan is approved:

1. Complete a consistency review across the documentation set.
2. Resolve remaining product, security, provider and prototype-scope decisions (the core technology stack is already approved).
3. Verify exact dependency versions and local setup commands in `SETUP.md`.
4. Ask for explicit approval to close documentation and begin Phase 1.
5. Inspect the repository before changing any files.

No setup, dependency installation, application code, database migration or external integration is authorized merely by approving this plan.

## 11. Approval checklist

- [ ] Phase-based roadmap is understood and approved.
- [ ] Simulation-first prototype is the initial delivery target.
- [ ] Core reporter-to-hospital workflow is prioritized.
- [ ] Manual intake precedes optional voice/AI enhancements.
- [ ] Clinical and emergency-service boundaries apply across all phases.
- [ ] Privacy, security, auditability and accessibility are cross-phase requirements.
- [ ] Real-world pilot is a separate approval-gated programme.
- [x] Core technology stack is approved; exact compatible versions and setup commands must be verified before installation.
- [ ] Each task requires scope, acceptance criteria, verification and user approval.
- [ ] Approving this plan does not itself authorize implementation.

---

## 12. Final instruction

Treat this plan as a sequence of approval gates, not a race to feature completion. Finish and verify one task at a time. If a requirement, dependency or safety issue is unclear, stop and ask rather than guessing.

**The next action after approval is to continue the documentation sequence, not to start coding.**
