# GoldenHours — Feature Catalogue

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Product:** GoldenHours — Emergency pre-arrival coordination and hospital readiness  
**Related documents:** `PRD.md`, `DESIGN.md`, `ARCHITECTURE.md`, `DATABASE.md`, `API.md`, `AGENTS.md`, `PLAN.md`  
**Implementation status:** Feature specification only. This document does not authorize application implementation.

---

## 1. Purpose

This document provides a structured catalogue of GoldenHours features. It describes what the product should do, who uses each feature, its priority, important rules and how its completion can be checked.

The catalogue supports:
- Product scope control.
- Requirements traceability.
- Development task planning.
- Acceptance testing.
- Clear separation between the initial simulated prototype and future live-service capabilities.

The approved PRD and API contract remain authoritative if a feature description here appears inconsistent with them. Any inconsistency must be raised and resolved rather than silently choosing one interpretation.

## 2. Product definition and boundaries

GoldenHours is an **emergency pre-arrival coordination and hospital-readiness platform**.

It aims to help a reporter share structured information with a participating hospital and help authorized hospital staff coordinate preparation before a patient's arrival.

GoldenHours complements existing emergency services and hospital systems. It is not:
- A replacement for India's 112 or 108 emergency services.
- An ambulance operator or dispatch authority.
- A replacement for emergency department assessment.
- A clinical diagnosis, triage or treatment system.
- A guarantee of hospital acceptance, bed availability, staffing or resource availability.

The first release is a simulation-first prototype using synthetic data. Any simulated status, facility capability, notification, ETA or readiness information must be visibly identified as simulated.

## 3. Users and roles

| User or role | Main purpose | Access boundary |
|---|---|---|
| Reporter | Provide information about an emergency and follow the incident status where permitted. | Can access only the incident using the approved secure access mechanism. |
| Patient | Person receiving or needing care; may also be the reporter. | No account is required for the initial reporter journey. |
| Hospital intake staff | Review incoming incidents and record an authorized hospital response. | Limited to their hospital and assigned permissions. |
| Hospital coordination staff | Coordinate operational preparation and incident progress. | Limited to their hospital and assigned permissions. |
| Hospital team member | Update assigned preparation tasks. | Limited to permitted tasks and incident information. |
| Hospital administrator | Manage hospital users, roles and approved facility information. | Administrative access only within the assigned hospital. |
| Platform administrator | Maintain platform-level configuration and support. | Privileged access must be restricted, justified and audited. |
| Demonstration reviewer | Observe the prototype using synthetic data. | Read-only or explicitly designated demo permissions. |

A user may hold more than one role only where the approved authorization model permits it. The backend must enforce permissions; hiding interface controls is not sufficient.

## 4. Priority definitions

- **P0 — Core prototype:** Required to demonstrate the central reporter-to-hospital coordination workflow.
- **P1 — Optional prototype enhancement:** Valuable, but only after the P0 workflow is complete and approved.
- **P2 — Future capability:** Deferred until separately validated, funded and approved.
- **Excluded:** Not a GoldenHours responsibility or not permitted within the product's stated boundaries.

Priorities describe product importance, not implementation order. The approved `PLAN.md` defines the proposed delivery sequence.

## 5. Reporter features

### F-REP-01 — Start an emergency report

**Priority:** P0  
**User:** Reporter

**Description:** Allow a person to begin an incident report without first creating a GoldenHours account.

**Expected behaviour**
- Provide a clear entry point to the reporting flow.
- Explain that GoldenHours does not replace emergency services.
- Keep access to existing emergency-service guidance prominent.
- Avoid unnecessary onboarding or account creation before the report can begin.
- Offer a manual reporting path.

**Acceptance criteria**
- A reporter can begin the simulated flow without creating an account.
- Emergency-service guidance is visible and understandable.
- The interface does not claim that starting a report has contacted an ambulance or emergency authority.

### F-REP-02 — Identify reporter and patient

**Priority:** P0  
**User:** Reporter

**Description:** Capture who is providing the information and who needs assistance, including when they are the same person.

**Expected behaviour**
- Allow reporter and patient to be the same or different people.
- Capture only the contact and identity details required by the approved intake workflow.
- Allow an appropriate companion to report when the patient cannot do so.
- Avoid requiring the patient to interact when they are unable.

**Acceptance criteria**
- The relationship between reporter and patient is represented clearly.
- The flow supports a companion-reported incident.
- Missing optional identity details do not block emergency-service access.

### F-REP-03 — Capture contact information

**Priority:** P0  
**User:** Reporter

**Description:** Capture a contact number for appropriate incident coordination.

**Expected behaviour**
- Validate the number format.
- Show the captured number for confirmation or correction.
- Do not expose the number to unauthorized users.
- Do not treat possession of an incident reference as proof of identity.

**Acceptance criteria**
- Invalid contact formats are handled clearly.
- The reporter can correct an incorrectly captured number.
- Contact information is returned only to authorized roles and approved views.

### F-REP-04 — Capture what happened and reported symptoms

**Priority:** P0  
**User:** Reporter

**Description:** Collect a plain-language description of what happened and the reported symptoms required by the approved intake specification.

**Expected behaviour**
- Ask what happened without asking the reporter to diagnose the patient.
- Capture at least the required number of major reported symptoms as specified in the approved PRD.
- Permit additional relevant symptoms up to the approved limit.
- Allow the reporter to indicate uncertainty or inability to answer.
- Preserve the reporter's wording or a faithful source representation.

**Acceptance criteria**
- The reporter can describe the event in their own words.
- Reported symptoms remain labelled as reported information.
- The system does not convert symptoms into a confirmed diagnosis.
- The flow does not force optional questions when the reporter cannot answer.

### F-REP-05 — Capture relevant medical history

**Priority:** P0  
**User:** Reporter

**Description:** Allow the reporter to share relevant known history, such as a previously disclosed condition, when they know it.

**Expected behaviour**
- Make it clear that the information is based on what the reporter knows.
- Allow unknown or unavailable answers.
- Avoid inferring medical history from age, symptoms or other fields.
- Keep this information restricted to authorized incident users.

**Acceptance criteria**
- Unknown history can be recorded as unknown or not provided.
- Supplied history is distinguished from clinician-verified information.
- No diagnosis or treatment recommendation is generated from this feature.

### F-REP-06 — Review and correct the incident summary

**Priority:** P0  
**User:** Reporter

**Description:** Present the information collected so the reporter can check it before submission.

**Expected behaviour**
- Show a readable summary of entered information.
- Clearly distinguish source-provided information from any machine-generated draft.
- Allow correction before final submission.
- Avoid adding facts that the reporter did not provide.

**Acceptance criteria**
- The reporter can review the summary before submission.
- The reporter can correct relevant fields.
- The final submitted information preserves its source and review status.

### F-REP-07 — Submit incident and receive reference

**Priority:** P0  
**User:** Reporter

**Description:** Submit the report and create a temporary incident record and public-facing reference.

**Expected behaviour**
- Validate required fields.
- Handle duplicate taps, retries and uncertain network outcomes safely.
- Return a reference that is not itself an access credential.
- Communicate the submission status accurately.
- Make clear that submission does not equal hospital acceptance or ambulance dispatch.

**Acceptance criteria**
- A successful submission creates one incident despite safe retries.
- The reporter receives a clear confirmation and reference.
- The interface does not imply that a hospital has accepted the case unless that event has occurred.

### F-REP-08 — View permitted incident status

**Priority:** P0  
**User:** Reporter

**Description:** Allow the reporter to see a limited, appropriately protected view of incident progress.

**Expected behaviour**
- Use the secure access method defined by the approved API and security design.
- Show only reporter-appropriate information.
- Distinguish submitted, hospital response, destination update and closure states.
- Explain when status information is delayed or unavailable.

**Acceptance criteria**
- A reference alone cannot grant access to sensitive incident details.
- Unauthorized status requests are denied.
- Status labels match the actual recorded workflow state.

### F-REP-09 — Request destination change or cancellation

**Priority:** P0  
**User:** Reporter or authorized coordinator

**Description:** Record a request to change the intended destination or cancel the coordination request.

**Expected behaviour**
- Treat the action as a request requiring the approved workflow's handling.
- Notify relevant authorized parties through the simulated or approved notification path.
- Preserve the request, decision and event history.
- Avoid silently deleting the incident.

**Acceptance criteria**
- The request and its outcome are auditable.
- The system does not imply that a destination change is complete before it is processed.
- Cancellation does not erase historical events.

## 6. Voice and AI-assisted features

### F-VA-01 — Voice-assisted intake

**Priority:** P1  
**User:** Reporter

**Description:** Offer voice as an alternative input method for supported intake fields.

**Expected behaviour**
- Voice must not be the only way to report.
- Provide a clear manual alternative.
- Show or read back captured information where appropriate.
- Handle noisy environments, unsupported languages, silence and recognition failure without inventing content.
- Do not delay urgent help while attempting repeated voice capture.

**Acceptance criteria**
- The reporter can switch to manual entry.
- Recognition failure is clearly communicated.
- Uncertain transcription is not silently treated as verified information.

### F-VA-02 — Confirm captured contact number

**Priority:** P1  
**User:** Reporter

**Description:** Ask the reporter to confirm a voice-captured contact number or correct it manually.

**Expected behaviour**
- Read or display the captured number in a usable format.
- Allow correction.
- Do not treat an automatically detected OTP or number as verified until the approved verification process succeeds.

**Acceptance criteria**
- The reporter can correct a misheard number.
- The system distinguishes captured, confirmed and verified contact details.

### F-VA-03 — AI-assisted information structuring

**Priority:** P1  
**User:** Reporter and authorized hospital staff

**Description:** Convert reporter-provided text or supported transcription into a structured draft for human review.

**Expected behaviour**
- Use only information supplied in the incident interaction.
- Preserve provenance between original input and generated draft.
- Mark generated content as AI-assisted and unverified.
- Allow a human to edit or reject the draft.
- Do not generate diagnosis, clinical urgency, prescription or treatment advice.
- Do not autonomously make workflow decisions.

**Acceptance criteria**
- AI output is visibly labelled as a draft.
- Original reporter information remains available according to access policy.
- A human review step occurs before the draft is treated as accepted incident information.
- AI failure does not prevent the manual reporting path.

### F-VA-04 — Optional OTP verification

**Priority:** P1, subject to the approved authentication and privacy design  
**User:** Reporter

**Description:** Verify a contact channel where this is required by the approved workflow.

**Expected behaviour**
- Use an approved verification provider or a clearly labelled simulation.
- Do not store or log OTP values in plaintext.
- Apply expiry, retry and rate-limit controls.
- Do not make OTP verification a barrier to reaching emergency services.

**Acceptance criteria**
- Expired or incorrect codes are rejected.
- Verification outcomes are recorded without exposing the code.
- The prototype clearly identifies simulated verification.

## 7. Hospital features

### F-HOS-01 — Hospital staff authentication and role access

**Priority:** P0  
**User:** Hospital staff

**Description:** Authenticate hospital users and enforce hospital-specific roles.

**Expected behaviour**
- Follow the approved authentication design.
- Restrict each staff member to authorized hospital data and actions.
- Apply least-privilege permissions.
- Audit privileged administrative changes.

**Acceptance criteria**
- Unauthenticated users cannot access protected hospital views.
- A user from one hospital cannot access another hospital's incidents without explicit approved authorization.
- Backend checks enforce every protected action.

### F-HOS-02 — Incoming incident queue

**Priority:** P0  
**User:** Hospital intake staff

**Description:** Display incoming simulated incidents for the relevant hospital.

**Expected behaviour**
- Show a concise operational summary and relevant timestamps.
- Clearly distinguish new, awaiting response, accepted, declined and other approved states.
- Identify stale or incomplete information.
- Avoid presenting simulated data as a live emergency feed.

**Acceptance criteria**
- The queue displays only incidents routed to the authorized hospital.
- Status and timestamps match the recorded incident state.
- Empty, loading and error states are handled.

### F-HOS-03 — Incident detail and information provenance

**Priority:** P0  
**User:** Authorized hospital staff

**Description:** Display the information needed to review and coordinate an incident.

**Expected behaviour**
- Show reporter-provided information with its source.
- Distinguish reported, transcribed, AI-drafted and verified information.
- Restrict sensitive fields according to role.
- Show relevant incident history.

**Acceptance criteria**
- Staff can identify the source and status of important information.
- Unauthorized fields are not returned by the backend.
- The detail view does not label unverified symptoms as a diagnosis.

### F-HOS-04 — Explicit accept or decline

**Priority:** P0  
**User:** Authorized hospital intake staff

**Description:** Allow an authorized hospital user to record a clear response to an incident.

**Expected behaviour**
- Require an explicit accept or decline action.
- Record actor, hospital, timestamp and any permitted reason.
- Support clarification where specified in the API.
- Do not imply ambulance dispatch or guaranteed resource availability.

**Acceptance criteria**
- No incident becomes accepted merely because it was submitted or viewed.
- Unauthorized users cannot accept or decline.
- The response is recorded in event history.
- The reporter-facing status reflects the recorded decision.

### F-HOS-05 — Preparation task coordination

**Priority:** P0  
**User:** Authorized hospital coordination staff and assigned team members

**Description:** Coordinate the operational tasks selected for the prototype after hospital acceptance.

**Expected behaviour**
- Display the configured tasks and their owners or teams.
- Allow authorized staff to update task status.
- Record who changed a task and when.
- Use hospital-defined task configuration rather than inventing clinical instructions.
- Avoid unrealistic universal countdown targets.

**Acceptance criteria**
- Task changes require appropriate authorization.
- Each change is auditable.
- Task states are consistent across the incident workspace and dashboard.

### F-HOS-06 — Readiness summary

**Priority:** P0  
**User:** Hospital coordination staff

**Description:** Summarize preparation task progress for an accepted incident.

**Expected behaviour**
- Derive the summary from recorded task states.
- Show incomplete, blocked or unknown tasks.
- Show relevant timestamps and stale information warnings.
- Avoid presenting readiness as a clinical guarantee or proof of capacity.

**Acceptance criteria**
- Summary values correspond to underlying task records.
- Unknown or stale information is not shown as confirmed ready.
- The interface explains that readiness is operational coordination information only.

### F-HOS-07 — Arrival confirmation and closure

**Priority:** P0  
**User:** Authorized hospital staff

**Description:** Record when the patient arrives and when the coordination incident is closed.

**Expected behaviour**
- Require an explicit authorized arrival confirmation.
- Record closure separately from arrival.
- Preserve timestamps and actor identity.
- Allow only approved closure reasons and transitions.

**Acceptance criteria**
- GPS movement alone cannot confirm arrival.
- Arrival and closure are separate recorded events.
- Closed incidents retain their history.

### F-HOS-08 — Non-arrival review

**Priority:** P0  
**User:** Authorized hospital coordination staff

**Description:** Provide a controlled process for reviewing an incident where the patient is not confirmed to have arrived.

**Expected behaviour**
- Allow staff to record that arrival has not been confirmed.
- Support contact or follow-up actions according to the approved operating procedure.
- Keep the incident open or move it to an approved review state until an authorized decision is made.
- Never infer non-arrival solely from GPS silence or lack of movement.

**Acceptance criteria**
- Non-arrival is a reviewable state or event, not an automatic GPS-triggered cancellation.
- Review actions and outcomes are auditable.
- The incident history is preserved.

### F-HOS-09 — Referral coordination

**Priority:** P1  
**User:** Authorized hospital coordination staff

**Description:** Record a referral or transfer coordination event when the receiving facility is not the final care destination.

**Expected behaviour**
- Keep referral decision separate from transport dispatch.
- Record referring and receiving facility details only as permitted.
- Track referral status and relevant timestamps.
- Avoid implying that a transport vehicle has been arranged unless confirmed by the responsible service.

**Acceptance criteria**
- Referral and transport states are distinct.
- Referral decisions are auditable.
- The system does not claim a transfer is complete without confirmation.

### F-HOS-10 — Hospital capability and availability declarations

**Priority:** P1 for simulated declarations; P2 for live integrations  
**User:** Authorized hospital administrator or designated staff

**Description:** Maintain capability and availability information used for coordination.

**Expected behaviour**
- Identify the source, updater and timestamp of each declaration.
- Distinguish configured capability from current availability.
- Mark stale information.
- Do not infer that a resource is available merely because a hospital generally provides that service.

**Acceptance criteria**
- Capability and availability are represented separately.
- Each update has provenance and a timestamp.
- Stale data is not presented as live confirmed availability.

## 8. Notifications and integrations

### F-INT-01 — Simulated incident notifications

**Priority:** P1  
**User:** Reporter and hospital staff

**Description:** Demonstrate notification events without contacting real people or emergency services.

**Expected behaviour**
- Use synthetic recipient identities and clearly labelled simulation.
- Record notification attempts and outcomes separately from incident state.
- Handle failure without changing the underlying business state.
- Avoid sending real SMS, email or push notifications in the prototype.

**Acceptance criteria**
- Demo notifications are visibly simulated.
- A notification failure does not falsely change hospital acceptance or incident status.
- Notification history is separately inspectable.

### F-INT-02 — External service integration framework

**Priority:** P2  
**User:** Platform operators and integration partners

**Description:** Support future approved integrations with emergency services, hospital systems, ambulance operators, maps, speech, AI or notification providers.

**Expected behaviour**
- Integrate only after a documented use case, partner approval and security review.
- Define ownership, authentication, data minimization and failure handling.
- Use sandbox or test environments first.
- Preserve manual fallback workflows.

**Acceptance criteria**
- No live integration is enabled without explicit approval.
- Integration failures are observable and do not fabricate successful business actions.
- Data exchanged is limited to the approved purpose.

### F-INT-03 — Location and ETA support

**Priority:** P1 for simulated/manual location display; P2 for live tracking  
**User:** Reporter and authorized hospital staff

**Description:** Display location information relevant to coordination where the reporter has provided it and the approved design permits its use.

**Expected behaviour**
- Explain why location is requested.
- Permit manual location entry if GPS is unavailable.
- Show when location was last updated.
- Treat ETA as an estimate with a source and timestamp.
- Never use GPS silence as proof of cancellation, non-arrival or patient safety.

**Acceptance criteria**
- Location permission denial does not block manual reporting.
- Stale location is visibly identified.
- No unverified ETA is presented as guaranteed.

## 9. Analytics and reporting

### F-ANA-01 — Operational overview

**Priority:** P0  
**User:** Authorized hospital staff

**Description:** Summarize synthetic incident activity and workflow progress.

**Expected behaviour**
- Display counts by approved incident and workflow categories.
- Define the reporting time period.
- Respect hospital access boundaries.
- Identify incomplete or unavailable data.

**Acceptance criteria**
- Displayed values can be traced to synthetic incident records.
- The dashboard does not mix simulated and real data.
- Users cannot view another hospital's reports without permission.

### F-ANA-02 — Coordination timing metrics

**Priority:** P1  
**User:** Authorized hospital administrators and coordination leads

**Description:** Calculate operational timing measures where reliable event timestamps exist.

**Potential measures**
- Time to hospital acknowledgement.
- Time to hospital acceptance or decline.
- Time between acceptance and task readiness declaration.
- Time from recorded arrival to closure.

**Expected behaviour**
- Define start and end events for each metric.
- Handle missing, reversed or inconsistent timestamps explicitly.
- Avoid implying that a timing metric measures clinical outcome or care quality by itself.

**Acceptance criteria**
- Each metric has a documented definition.
- Missing data is not silently converted to zero.
- Reports distinguish operational timing from clinical outcomes.

### F-ANA-03 — Referral, cancellation and non-arrival summaries

**Priority:** P1  
**User:** Authorized hospital administrators and coordination leads

**Description:** Summarize workflow outcomes that may identify operational bottlenecks.

**Expected behaviour**
- Use recorded and approved event categories.
- Keep reporter-stated reasons separate from confirmed findings.
- Avoid unsupported conclusions about why an event occurred.

**Acceptance criteria**
- Counts are traceable to underlying records.
- Categories are consistently defined.
- The report does not infer a clinical diagnosis or cause.

### F-ANA-04 — Report export

**Priority:** P2  
**User:** Authorized hospital administrators

**Description:** Export approved operational summaries for permitted purposes.

**Expected behaviour**
- Enforce role and hospital boundaries.
- Minimize personal and sensitive data.
- Record export events where required.
- Use only approved formats and retention practices.

**Acceptance criteria**
- Unauthorized exports are denied.
- Exports contain only approved fields.
- Export activity is auditable where required by the approved security design.

## 10. Platform administration and governance

### F-ADM-01 — Hospital and staff administration

**Priority:** P1 for the prototype's minimal demo setup; P2 for production-grade administration  
**User:** Authorized platform or hospital administrator

**Description:** Configure demonstration hospitals and staff access.

**Expected behaviour**
- Restrict administrative actions to authorized roles.
- Record role and membership changes.
- Use synthetic users in the prototype.
- Avoid self-granting privileged access.

**Acceptance criteria**
- Unauthorized users cannot create or elevate roles.
- Membership changes are auditable.
- Demo accounts are clearly identified.

### F-ADM-02 — Audit history

**Priority:** P0  
**User:** Authorized hospital staff and platform administrators

**Description:** Preserve important actions and state changes for accountability.

**Expected behaviour**
- Record actor, action, target, timestamp and relevant outcome.
- Preserve consequential event history.
- Restrict access to audit records.
- Avoid logging secrets or unnecessary sensitive content.

**Acceptance criteria**
- Important incident and task transitions have corresponding history records.
- Ordinary users cannot rewrite or delete protected history.
- Audit views respect authorization boundaries.

### F-ADM-03 — Data retention and deletion controls

**Priority:** P2 for production policy; prototype must still use synthetic data  
**User:** Authorized platform administrators

**Description:** Apply an approved retention and deletion policy appropriate to the data and applicable obligations.

**Expected behaviour**
- Do not invent retention periods.
- Obtain legal, privacy and operational review for real patient data.
- Support approved retention controls without corrupting required audit history.
- Document data export, deletion and backup implications.

**Acceptance criteria**
- No real patient data is used in the prototype.
- Production retention policy is not enabled based on an unreviewed assumption.
- Deletion and audit requirements are reconciled before a real pilot.

## 11. Excluded features and non-goals

The following are not part of the initial product scope:

- Automated medical diagnosis.
- AI-generated treatment or medication recommendations.
- Autonomous clinical triage or urgency ranking.
- Autonomous hospital acceptance, rejection or cancellation.
- Ambulance ownership, dispatch or fleet operations.
- Guaranteed real-time bed, blood, oxygen, staff or equipment inventory.
- Automatic cancellation based only on GPS inactivity.
- A full hospital information management system.
- A replacement for 112, 108 or hospital emergency services.
- Public exposure of patient identity or medical details.
- Production use with real patient data before required approvals.

## 12. Feature dependencies

| Feature group | Important dependencies |
|---|---|
| Reporter intake | Approved intake fields, privacy rules, incident draft model and API. |
| Incident submission | Validation, idempotency, incident creation and secure reference design. |
| Reporter status | Secure status access and authorization design. |
| Hospital queue | Authentication, hospital membership, routing and tenant isolation. |
| Accept/decline | Approved state transitions, authorization and event history. |
| Preparation tasks | Task model, hospital roles and task transition rules. |
| Arrival and closure | Incident lifecycle and event history. |
| Voice and AI | Provider choice, language support, privacy review, provenance and human review. |
| Notifications | Recipient permissions, notification state model and provider approval. |
| Location/ETA | Consent/permission approach, timestamping and source reliability. |
| Analytics | Stable event definitions, timestamps, data quality and role restrictions. |
| Live integrations | Partner agreement, technical validation, security review and fallback procedures. |

## 13. Feature-to-phase mapping

| Feature group | Proposed plan phase |
|---|---|
| Documentation and decisions | Phase 0 |
| Repository foundation | Phase 1 |
| Core domain, synthetic data and audit history | Phase 2 |
| Reporter intake and submission | Phase 3 |
| Hospital authentication, queue and response | Phase 4 |
| Preparation tasks, arrival, cancellation and non-arrival | Phase 5 |
| Operational overview and reports | Phase 6 |
| Security, accessibility and quality hardening | Phase 7 |
| Demonstration and portfolio materials | Phase 8 |
| Live integrations and real-world pilot discovery | Separate Phase 9 approval |

## 14. Cross-feature acceptance rules

A feature cannot be marked complete unless all relevant rules below are satisfied:

1. It matches an approved requirement and does not contradict another approved document.
2. It has a defined user role and authorization boundary.
3. It handles invalid input and expected failure cases.
4. It preserves data provenance where information may be reported, transcribed, generated or verified.
5. It records consequential workflow changes in the approved history model.
6. It does not expose unnecessary sensitive information.
7. It uses synthetic data in the prototype.
8. It does not imply a clinical or operational guarantee that the system cannot substantiate.
9. Its acceptance criteria have been tested or the unverified parts are clearly reported.
10. The user has reviewed the task report and approved the task.

## 15. Open decisions

These items must be resolved through the documentation or implementation approval process rather than assumed:

- Exact compatible dependency versions and supported runtime versions (to be verified and recorded in `SETUP.md`).
- Initial prototype language and localization scope.
- Exact minimum reporter fields and which are optional.
- Authentication and secure reporter status-access mechanism.
- Hospital routing rules for the simulation.
- Demo hospital roles and preparation task templates.
- Exact incident state-transition model and permitted reasons.
- Metric definitions and reporting periods.
- Whether voice, AI, maps and simulated notifications fit the first demonstration deadline.
- Hosting, deployment and repository publication approach.

## 16. Approval checklist

- [ ] Feature priorities are understood: P0, P1, P2 and Excluded.
- [ ] Reporter features reflect the approved intake and submission workflow.
- [ ] Hospital features require explicit authorized actions.
- [ ] Voice and AI remain optional enhancements, not blockers for manual intake.
- [ ] AI is limited to human-reviewed information structuring/summarization.
- [ ] Preparation readiness is operational information, not a clinical guarantee.
- [ ] Cancellation, destination change and non-arrival preserve event history.
- [ ] Analytics distinguish reported information from confirmed diagnoses.
- [ ] Live integrations and real-world use remain separately approval-gated.
- [ ] This catalogue does not itself authorize implementation.

---

## 17. Final instruction

Use this catalogue to keep GoldenHours focused on emergency pre-arrival coordination and hospital readiness. Build only approved features, in the sequence defined by `PLAN.md`, and verify each feature against its acceptance criteria.

**Approving this document confirms feature scope and priorities only. It does not authorize coding, dependency installation, live integrations or deployment.**


## Technology implementation alignment

Feature implementation follows the approved server-rendered stack: FastAPI routes and server-side business rules; Jinja2 full-page templates and reusable partials; HTMX for focused HTML fragment updates; Bootstrap and project CSS for responsive accessible presentation; PostgreSQL through SQLAlchemy; Alembic migrations; Pytest backend tests; and Playwright browser tests. Feature requirements do not authorize a separate React/SPA frontend or move authorization into the browser.
