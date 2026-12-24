# GoldenHours — Product and User Experience Design

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Parent document:** `PRD.md` (approved)  
**Implementation status:** Design specification only; no application code is authorized.

---

## 1. Purpose and design principles

This document translates the approved PRD into a practical product experience: the screens, navigation, interaction patterns, information hierarchy, status language and key states required for the GoldenHours MVP.

It is a product and UX design specification, not a technical architecture or visual brand guide. Technology choices remain open until confirmed.

### 1.1 Core design principles

1. **Emergency access comes first.** Access to established emergency services must remain prominent and must never be hidden behind account creation, intake questions or app permissions.
2. **Fast, calm and understandable.** Use short sentences, one primary action per step and clear progress. Avoid visual clutter, alarming animation and unnecessary confirmation dialogs.
3. **Voice-first, never voice-only.** Speech is an optional low-friction input method. Manual entry and companion-assisted reporting must always be available.
4. **Human decisions remain explicit.** Hospital acceptance, clinical decisions, task completion and cancellation are performed by authorized people, not inferred by AI.
5. **Show provenance.** Users must be able to distinguish what a reporter said, what speech recognition captured, what AI summarized and what hospital staff verified.
6. **Make uncertainty visible.** Missing, stale, unverified or unavailable information must be labelled. Do not imply certainty where the system has none.
7. **Accessible under stress.** Use readable typography, strong contrast, large touch targets, keyboard support and simple language.
8. **Protect sensitive information.** Display only the information needed by the current user and workflow.
9. **Design for failure.** Network loss, microphone denial, location denial, transcription errors and notification failures must have understandable fallback states.
10. **Do not imitate a clinical device.** The interface coordinates information and operational tasks; it does not diagnose, prescribe or make clinical triage decisions.

---

## 2. Product experience structure

GoldenHours has two separate experience areas with different access rules.

### 2.1 Patient / reporter experience

- Public entry point; no account required to begin reporting.
- Designed primarily for a mobile browser.
- Short, guided, voice-first incident intake with manual fallback.
- Clear emergency-service shortcut at entry and during intake.
- Review and correction before submission.
- Secure incident-status access after submission.
- No patient-facing hospital clinical recommendation or diagnosis.

### 2.2 Hospital operations experience

- Authenticated staff workspace.
- Designed primarily for desktop/tablet use at an emergency coordination counter.
- Hospital-scoped incident queue and incident workspace.
- Explicit accept, decline and clarification actions.
- Preparation task assignment and tracking.
- Arrival, destination-change, cancellation, non-arrival and referral workflows.
- Operational reporting for authorized users.

### 2.3 Shared coordination concepts

Both areas use a common incident record and a shared event history. They do not expose the same information to every user.

A patient/reporter sees permitted status updates and their own submitted information. Hospital users see only incidents routed to their hospital and permitted by their role. Platform administrators do not automatically receive unrestricted access to clinical details.

---

## 3. Information architecture and navigation

### 3.1 Patient / reporter navigation

Keep the patient interface deliberately shallow:

1. **Emergency access / Start**
2. **Report an emergency**
3. **Incident review**
4. **Submission confirmation**
5. **Track incident**
6. **Help and privacy information**

The emergency-service action remains visible on the Start and intake screens. It should remain accessible without completing the GoldenHours flow.

### 3.2 Hospital workspace navigation

Primary navigation:

- **Live Queue** — incoming and active incidents.
- **My Tasks** — tasks assigned to the signed-in staff member or their team.
- **Hospitals & Capabilities** — authorized facility capability and availability settings.
- **Reports** — operational metrics and trends.
- **Staff & Roles** — restricted administration area.
- **Activity / Audit** — authorized event history.
- **Help** — workflow guidance and support.

The selected hospital and signed-in user's role must be visible in the workspace header. If a user has access to more than one hospital, changing the active hospital must be explicit and auditable.

### 3.3 Suggested route map

The exact URL structure is an implementation decision for `ARCHITECTURE.md` and `API.md`. At the product level, the experience should provide these destinations:

| Area | Screen | Purpose |
|---|---|---|
| Patient | Start | Explain service boundary and show emergency access |
| Patient | Intake | Capture reporter, patient and incident information |
| Patient | Review | Confirm transcription and structured summary |
| Patient | Submitted | Show incident reference and next steps |
| Patient | Status | Show permitted incident status and updates |
| Hospital | Sign in | Authenticate staff |
| Hospital | Live Queue | Review incoming and active incidents |
| Hospital | Incident Workspace | Review details and coordinate response |
| Hospital | Task Board | Assign and update preparation tasks |
| Hospital | Facility Settings | Update capability and availability |
| Hospital | Reports | View operational KPIs |
| Hospital | Staff & Roles | Manage authorized staff access |

---

## 4. Visual design direction

### 4.1 Overall tone

The product should feel calm, dependable, professional and operational. It should not resemble a consumer social app, a gaming dashboard or a dramatic emergency-alert application.

Use a restrained visual system:
- Neutral light surfaces for most working areas.
- Dark, high-contrast text.
- One consistent primary brand colour, to be selected during visual branding.
- Red only for genuinely urgent or destructive states.
- Amber for attention, pending review or stale information.
- Green for confirmed/complete states, never as a substitute for textual confirmation.
- Blue or neutral accents for informational and in-progress states.

Do not communicate status by colour alone. Pair every status colour with a text label and, where useful, an icon.

### 4.2 Typography and spacing

- Use a highly legible sans-serif typeface.
- Establish a clear hierarchy: page title, section title, field label, helper text.
- Use short paragraphs and plain-language labels.
- Prefer generous spacing between unrelated actions.
- Use consistent alignment and spacing across dashboard panels.
- Avoid dense tables on small screens; use stacked cards or a responsive table pattern.

### 4.3 Interaction sizing

- Primary patient actions should be large and easy to tap.
- Voice and manual-entry controls must have clear labels.
- Hospital queue actions should be keyboard accessible and usable with a mouse or touch.
- Important actions must not depend on hover.
- Destructive or consequential actions require a clear explanation and confirmation where appropriate.

### 4.4 Status language

Use plain, unambiguous labels. Suggested shared vocabulary:

| Status | Meaning |
|---|---|
| Draft | Intake has started but has not been submitted |
| Submitted | Incident information was sent successfully |
| Awaiting hospital review | A hospital decision has not yet been recorded |
| Accepted | An authorized hospital user accepted coordination |
| Declined | An authorized hospital user declined; a reason should be recorded |
| Clarification requested | Hospital needs additional information |
| Preparing | Accepted hospital has one or more active preparation tasks |
| Ready for arrival | Required coordination tasks have been marked complete by authorized staff |
| Arrival confirmed | Hospital staff recorded that the patient arrived |
| Destination changed | Reporter or authorized staff recorded a destination change |
| Cancellation requested | A cancellation request was submitted but may need review |
| Cancelled | An authorized workflow recorded cancellation |
| Non-arrival review | Arrival has not been confirmed and follow-up is required |
| Referred | A referral workflow was initiated |
| Transfer accepted | Receiving facility explicitly accepted the referral |
| Closed | Workflow was closed by an authorized user |

Do not display “Ready for arrival” as a clinical readiness guarantee. It means only that the configured coordination tasks were marked complete.

---

## 5. Patient / reporter experience

### 5.1 Screen P1 — Start / emergency access

**Purpose:** Give the user a safe, immediate choice without creating friction.

**Content hierarchy:**
1. GoldenHours name and a short explanation: “Share information with participating hospitals before arrival.”
2. A prominent emergency-service notice and direct action: “Need immediate emergency help? Contact your local emergency service now.”
3. Primary action: “Start emergency report”.
4. Secondary explanation: “You can report for yourself or someone else. No account is needed to begin.”
5. Short privacy note explaining that information is shared with participating hospitals for coordination.

**Behaviour:**
- Do not request login.
- Do not request location or microphone permission on initial page load.
- Explain why a permission is needed immediately before requesting it.
- Keep the emergency-service action visible throughout the reporting flow.

### 5.2 Screen P2 — Reporter and patient

**Purpose:** Establish who is providing the information and who needs help.

**Fields:**
- “Who are you reporting for?” — Myself / Someone else.
- Patient name or “Unknown” where not known.
- Reporter name, optional where appropriate.
- Relationship to patient, optional.
- Callback phone number.
- A clear note that the callback number is used for coordination.

**Interaction:**
- If reporting for someone else, show patient and reporter fields separately.
- Do not assume the reporter is the patient.
- Phone-number transcription must be read back or displayed for correction.
- OTP verification may be offered where supported, but it must not block the initial emergency report.

### 5.3 Screen P3 — What happened?

**Purpose:** Capture the event in the reporter's own words without attempting diagnosis.

**Interaction pattern:**
- Ask one short question at a time.
- Provide a large “Speak” control and a visible “Type instead” option.
- Use neutral wording such as “What happened?” and “What are you noticing?”
- Ask about observed symptoms and relevant known history only as optional reported information.
- Avoid diagnostic suggestions, severity labels or leading questions.

**Data presentation:**
- Display captured text as “You told us”.
- Mark uncertain speech recognition with “Please check”.
- Allow the reporter to edit or remove a field.
- Never invent missing information to make the summary look complete.

### 5.4 Screen P4 — Location

**Purpose:** Collect a useful location only with permission.

**Content:**
- Explain why location is requested and who may receive it.
- Provide “Share current location” and “Enter location manually”.
- Show whether location was obtained, manually entered, unavailable or permission-denied.
- Allow the user to correct an inaccurate location.
- Show the timestamp of the last location update.

**Failure behaviour:**
- If permission is denied, continue with manual location entry.
- If GPS is unavailable, state that clearly.
- If location becomes stale, label it stale; do not silently reuse it as current.
- Never cancel an incident because GPS stops moving or updates stop arriving.

### 5.5 Screen P5 — Review and confirm

**Purpose:** Give the reporter a chance to correct the information before submission.

**Sections:**
- Patient and reporter.
- Callback number.
- What happened / reported observations.
- Optional reported medical history.
- Location and last-updated time.
- Any fields requiring confirmation.

**Labels:**
- “Reported by you”
- “Transcribed from speech”
- “AI-generated summary — review this”
- “Not provided”
- “Location unavailable” or “Location not confirmed”

**Actions:**
- Primary: “Confirm and submit”.
- Secondary: “Edit details”.
- Persistent emergency-service action.

Submission must not be enabled if a required technical field is missing, but the product must not force optional clinical details. The exact minimum submission schema is an API/data-design decision.

### 5.6 Screen P6 — Submission confirmation

**Purpose:** Confirm the system received the report and set expectations.

Show:
- Temporary incident reference.
- Submission time.
- Current coordination status.
- A clear statement that submission does not itself dispatch an ambulance or guarantee hospital acceptance.
- What the reporter should do next, including contacting established emergency services when immediate help is needed.
- A secure way to return to incident status.

Do not expose a sequential incident ID as an access credential. The visible reference and secure access mechanism must be separate.

### 5.7 Screen P7 — Incident status

Show a concise timeline:
- Report submitted.
- Hospital review pending / decision recorded.
- Preparation updates, if shared with the reporter.
- Destination change or referral updates, if applicable.
- Arrival confirmation, if recorded.

Patient-facing status must not expose internal hospital notes, staff personal information, sensitive resource details or unapproved clinical information.

Provide:
- “Update information”
- “Report destination change”
- “Request cancellation”
- “Call emergency services” (where applicable)

Cancellation must be described as a request until the workflow records an authorized cancellation. The interface should explain that a hospital may contact the reporter to verify a destination change or cancellation.

---

## 6. Hospital operations experience

### 6.1 Screen H1 — Staff sign-in

**Purpose:** Restrict operational information to authorized staff.

**Design requirements:**
- Hospital identity is clear.
- Sign-in errors do not reveal whether a particular account exists.
- Session state and sign-out are visible.
- Sensitive incident information is not shown on the sign-in page.
- Authentication and role enforcement are server-side requirements, not merely UI controls.

### 6.2 Screen H2 — Live Queue

**Purpose:** Let the emergency coordination team quickly identify incidents needing action.

**Suggested layout:**
- Header: active hospital, signed-in user, role, connection state.
- Summary strip: New, Awaiting decision, Accepted / Preparing, Needs follow-up.
- Main queue: one row/card per incident.
- Filters: status, received time, location area, assigned coordinator.
- Search: incident reference or permitted patient identifier.
- Side panel or detail preview for the selected incident.

**Queue columns / card content:**
- Incident reference.
- Time received and elapsed time.
- Patient label (or unknown).
- Broad reported reason/category, clearly labelled as reported.
- Location freshness indicator.
- Current status.
- Assigned coordinator, if any.
- Required next action.

**Queue behaviour:**
- New alerts are visually noticeable without flashing or continuous animation.
- New arrivals are announced accessibly where supported.
- A sound alert is configurable and must not be the only notification.
- A visible connection indicator shows whether updates are live, delayed or disconnected.
- Queue ordering prioritizes actionable workflow state and elapsed waiting time; do not imply clinical severity ranking.
- Do not rank patients by an AI-generated urgency score.

### 6.3 Screen H3 — Incident Workspace

**Purpose:** Provide a single operational view for a selected incident.

**Suggested sections:**

**A. Incident header**
- Incident reference.
- Current workflow status.
- Received time and elapsed time.
- Current hospital.
- Assigned coordinator.
- Connection / update freshness.

**B. Reported information**
- Patient and reporter details permitted for this role.
- Callback number.
- Reported event and observations.
- Optional reported medical history.
- Location, accuracy/freshness and source.
- Speech transcript and AI summary, visibly distinguished.

**C. Provenance and verification**
- Source label for each key field.
- Whether the reporter confirmed it.
- Whether a hospital staff member verified it.
- Last-updated time.

**D. Hospital decision**
- Accept.
- Decline.
- Request clarification.

Each decision records actor, timestamp and reason where applicable. The interface should prevent accidental double submission and show the saved result after the server confirms it.

**E. Preparation**
- Task list grouped by department/team.
- Task owner.
- Status.
- Created / acknowledged / completed timestamps.
- Blocker or note.
- “Add task” action for authorized roles.

**F. Timeline**
- Chronological audit-friendly event history.
- Distinguish system events from staff actions and reporter updates.

### 6.4 Accept / decline / clarification interaction

**Accept:**
- Confirmation dialog or clear confirmation panel.
- Explain that acceptance means the hospital has agreed to coordinate the incoming incident; it is not a clinical guarantee.
- Record accepting user and time.
- After server confirmation, show the preparation workflow.

**Decline:**
- Require a reason category and optional note.
- Where policy permits, allow an authorized user to identify another facility for consideration; do not imply that the alternative has accepted.
- Notify the relevant coordination workflow.

**Request clarification:**
- Ask for the specific missing information.
- Avoid asking the reporter to repeat information already captured.
- Show the request as pending until a response is received.

### 6.5 Screen H4 — Preparation task board

**Purpose:** Coordinate operational tasks determined by authorized hospital personnel.

Suggested groups may include:
- Emergency department.
- Nursing.
- Bed management.
- Stretcher / patient reception.
- Respiratory support.
- Laboratory.
- Imaging / radiology.
- Pharmacy.
- Blood bank.
- Referral / transfer coordination.

These are configurable examples, not mandatory departments for every hospital.

**Task fields:**
- Task title and short description.
- Department/team.
- Assigned role or staff member.
- Status: Pending / In progress / Blocked / Complete.
- Created time.
- Acknowledged time.
- Completed time.
- Optional blocker / comment.
- Actor for each status change.

**Rules:**
- Only authorized staff can create, assign or complete tasks.
- A task is not complete until an authorized user records completion.
- A blocked task must have a visible blocker state.
- “Ready for arrival” is derived only from the hospital-configured required tasks and authorized updates.
- The system must not generate clinical tasks or treatment instructions from AI.

### 6.6 Screen H5 — Capability and availability

**Purpose:** Maintain the facility information used by the prototype's matching workflow.

Display capability categories such as:
- Emergency department.
- Bed categories and declared capacity.
- ICU / HDU.
- Specialty coverage.
- Imaging.
- Laboratory.
- Blood-bank service.
- Respiratory support.
- Pharmacy support.
- Transport arrangements.

Every value must show:
- Current declared state or quantity.
- Last-updated time.
- Updating user or source.
- Whether the value is simulated, verified or unverified.

Use clear stale-data treatment. The matching interface must not represent stale values as live guarantees. Hospital acceptance remains explicit regardless of a match result.

### 6.7 Screen H6 — Reports

**Purpose:** Help authorized administrators understand operational performance.

Suggested dashboard sections:
- Incident volume over time.
- Time to acknowledgement.
- Time to hospital decision.
- Time from acceptance to configured task readiness.
- Arrival confirmation rate.
- Referral and transfer workflow counts.
- Cancellation and non-arrival review counts.
- Task completion and blocker patterns.
- Notification failures.

**Reporting rules:**
- Show date range and denominator for every rate.
- Show “insufficient data” where sample size is too small.
- Separate reported categories from clinician-confirmed diagnoses.
- Do not infer diagnoses from symptom descriptions.
- Use aggregate or de-identified data where possible.
- Allow export only to authorized roles and record export events.

### 6.8 Screen H7 — Staff and roles

**Purpose:** Let authorized hospital administrators manage staff access.

Show:
- Staff member.
- Hospital.
- Assigned role(s).
- Account status.
- Last sign-in where appropriate.
- Actions to invite, disable or change roles.

Role changes must be confirmed and audited. The UI must not suggest that hiding a control is sufficient security; backend authorization is mandatory.

---

## 7. Matching and hospital choice presentation

The prototype may show candidate hospitals using synthetic capability and availability data.

The patient-facing experience must not present the algorithm as a diagnosis or clinical recommendation. Avoid labels such as “best hospital for your condition” or “AI recommends”.

For the MVP:
- Use an operational phrase such as “Participating facilities available for coordination”.
- Show why a facility appears, such as a declared service capability or geographic proximity, only where the data is available and clearly labelled.
- Show when the facility information was last updated.
- State that availability is not guaranteed until the hospital explicitly accepts.
- Do not auto-select a hospital or imply an ambulance has been dispatched.
- If no suitable participating facility is available, state that clearly and direct the user to established emergency services / human coordination rather than inventing an option.

The exact matching rules and data model belong in `ARCHITECTURE.md` and `DATABASE.md`, after discovery and founder decisions.

---

## 8. Notifications and time-sensitive feedback

Notifications should support the workflow, not replace it.

### 8.1 Hospital notifications

- New incident alert.
- Incident updated by reporter.
- Clarification response received.
- Cancellation or destination-change request.
- Task assigned or blocked.
- Non-arrival follow-up due.
- Referral accepted or declined.
- Notification delivery failure.

Each alert should deep-link to the relevant authorized incident view. Access must still be checked by the server.

### 8.2 Patient / reporter notifications

Where a verified contact channel is available and consent/permissions allow:
- Submission acknowledgement.
- Hospital decision.
- Clarification request.
- Destination-change acknowledgement.
- Cancellation status.
- Relevant coordination update.

Do not send sensitive health details in notification previews by default. Use a minimal message and secure status link.

### 8.3 Timing and escalation

Do not hard-code unrealistic countdowns such as universal 30-second or 90-second service promises. Any service-level target must be configurable, validated with participating hospitals and clearly distinguished from actual elapsed time.

---

## 9. Empty, error, loading and degraded states

These states are part of the design, not optional polish.

| Situation | Required user experience |
|---|---|
| No incidents in queue | Calm empty state explaining that no incidents currently need review |
| Queue loading | Skeleton/loading indicator; do not show stale data as current |
| Network disconnected | Persistent offline/disconnected banner with last successful update time |
| Update delayed | Label the data as delayed and provide retry / refresh |
| Microphone permission denied | Offer manual text entry immediately |
| Speech not understood | Preserve captured text where possible and allow correction or retry |
| Location permission denied | Offer manual location entry |
| Location unavailable | State unavailable; do not block the whole report |
| OTP unavailable | Continue with allowed unverified callback workflow; explain limitations |
| Submission failed | Preserve entered information locally only as safely permitted; show retry and emergency-service shortcut |
| Duplicate submission suspected | Explain the possibility and offer safe review; do not silently discard a legitimate emergency report |
| Hospital notification failed | Show delivery failure and configured fallback state to authorized staff |
| Stale capability data | Mark stale and prevent it from appearing as guaranteed current availability |
| Task update conflict | Explain that another user updated the task; reload latest state before retry |
| Session expired | Explain that sign-in is required again; do not reveal protected incident content |
| No matching facility | Say no participating facility match is currently available; provide a human/emergency-service fallback |

A future technical design must decide how much patient-entered data can be safely retained during interruptions, for how long and on which device. Do not assume unrestricted browser storage of health information.

---

## 10. Accessibility and localization

### 10.1 Accessibility

Target practical WCAG 2.2 AA-aligned design practices, subject to later testing:
- Semantic headings and form labels.
- Keyboard navigation and visible focus.
- Sufficient text and control contrast.
- Screen-reader names for icon-only controls.
- Status changes announced accessibly.
- No colour-only status communication.
- Large touch targets for patient-facing controls.
- Captions or text alternatives for audio interactions.
- Reduced-motion support.
- Clear timeout warnings and recovery where sessions are involved.

### 10.2 Language and voice

The initial language set is not yet approved. Design components should support localization without embedding long text in images or relying on English-only layout assumptions.

Potential discovery languages include English, Hindi and Odia. Before selecting them for MVP, validate:
- Actual user language needs in the target region.
- Speech recognition and text-to-speech quality.
- Medical vocabulary handling.
- Mixed-language speech and code-switching.
- Human correction path when transcription confidence is low.

The interface must never silently convert an uncertain transcription into a verified fact.

---

## 11. Design system component inventory

The following reusable components are expected. Their exact implementation is deferred.

### Patient-facing components
- Emergency-service action panel.
- Primary and secondary action buttons.
- Voice capture control with recording state.
- Manual text-entry field.
- Phone-number confirmation field.
- Location permission / location status panel.
- Transcript review card.
- AI summary card with explicit label.
- Field confidence / needs-review indicator.
- Incident reference panel.
- Status timeline.
- Offline / delayed update banner.

### Hospital-facing components
- Workspace header and hospital selector.
- Queue summary counters.
- Incident queue row/card.
- Status badge with text label.
- Incident detail section.
- Provenance label.
- Accept / decline / clarification action group.
- Preparation task row/card.
- Department/team grouping.
- Capability availability row.
- Stale-data warning.
- Audit timeline.
- KPI summary card and chart.
- Empty, loading, error and disconnected states.

Components must use consistent labels and behaviour across screens.

---

## 12. UX safety and privacy rules

1. Never place the emergency-service shortcut behind a login, modal or required intake step.
2. Never use AI to diagnose, prescribe, determine clinical severity conclusively, accept a hospital or cancel an incident.
3. Never label reporter statements or AI summaries as clinician-verified.
4. Never imply that a hospital has accepted until an authorized acceptance is saved.
5. Never imply that an ambulance has been dispatched unless a verified external integration confirms it.
6. Never present stale capacity as live availability.
7. Never automatically cancel because of GPS inactivity, lost connectivity or lack of movement.
8. Never erase cancellation, destination-change or referral history.
9. Never expose another hospital's incidents through navigation, search, filters or guessed identifiers.
10. Avoid sensitive details in push/SMS previews and public-facing screens.
11. Provide manual alternatives to voice and location permissions.
12. Keep user-entered information and correction opportunities visible before submission.
13. Explain what information is shared, with whom and for what coordination purpose.
14. Make prototype/simulation status obvious in all demonstration environments.

---

## 13. MVP screen acceptance checklist

The design is ready to move into technical architecture when the founder can review and approve these outcomes:

- [ ] Patient can reach the start screen and see emergency-service access immediately.
- [ ] Patient can begin reporting without account creation.
- [ ] Reporter and patient can be represented separately.
- [ ] Voice and manual entry are both available.
- [ ] Location permission is requested only after explanation and manual entry is available.
- [ ] Transcribed and AI-generated information is clearly labelled and editable.
- [ ] Patient can review information before submission.
- [ ] Confirmation screen separates visible incident reference from secure access.
- [ ] Patient status screen does not expose internal hospital notes.
- [ ] Hospital staff must sign in before seeing operational information.
- [ ] Queue makes new, pending and follow-up incidents easy to distinguish without implying clinical triage.
- [ ] Hospital accept, decline and clarification actions are explicit and auditable.
- [ ] Preparation tasks show owner, status and timestamps.
- [ ] Capability information shows source and last-updated time.
- [ ] Arrival, cancellation, destination change, non-arrival and referral are represented as distinct workflows.
- [ ] Network, voice, location and notification failures have clear states.
- [ ] Reports distinguish reported information from verified diagnoses.
- [ ] Responsive, keyboard and screen-reader behaviour is considered.
- [ ] Synthetic/demo data is visibly identified.

---

## 14. Open design decisions

These items remain open and must not be silently treated as approved:

1. **Brand identity:** final logo, colours and typography.
2. **Language scope:** English only or English plus Hindi and Odia for the first prototype.
3. **Hospital network size:** one synthetic hospital first or a small network of three to five.
4. **Voice interaction:** browser-native capture/transcription, hosted service or local model; technical feasibility belongs in later architecture research.
5. **Patient access after submission:** exact secure-link / one-time-code experience.
6. **Notification channels:** in-app only for prototype, or simulated SMS/email as well.
7. **Dashboard density:** single-screen emergency-counter layout versus separate queue and task board pages.
8. **Facility matching explanation:** which synthetic capability and distance factors should be visible in the prototype.
9. **Localization and accessibility testing:** who can review the wording and usability.
10. **Workflow validation:** which hospital roles can review the proposed screen flows.

---

## 15. Design decisions summary

The GoldenHours MVP will use two distinct experiences:

- A mobile-first, no-account patient/reporter flow that is voice-first but always offers manual alternatives, keeps emergency-service access prominent and requires review before submission.
- A secured hospital operations workspace with a live queue, explicit human acceptance, role-appropriate incident details, department task tracking, facility capability freshness, auditable status changes and operational reports.

The interface will communicate uncertainty and data provenance, avoid AI-driven clinical decisions, and provide clear degraded states. It will use synthetic data for the demonstration.

**This document defines product and UX behaviour; it does not authorize application code.** The approved implementation uses semantic HTML, Jinja2 templates and reusable partials, Bootstrap plus project CSS for responsive components, and HTMX for focused server-rendered fragment updates. FastAPI remains authoritative for validation, permissions and workflow state. Keep JavaScript minimal and progressive-enhancement friendly; never make a critical reporter path depend exclusively on browser scripting. The stack is finalized in `ARCHITECTURE.md`; exact dependency versions belong in `SETUP.md`.

---

## Appendix A — Screen inventory at a glance

| ID | Screen | Primary user | Main purpose |
|---|---|---|---|
| P1 | Start / emergency access | Patient / reporter | Safe entry and emergency-service shortcut |
| P2 | Reporter and patient | Patient / reporter | Identify reporter and patient |
| P3 | What happened? | Patient / reporter | Capture reported event and observations |
| P4 | Location | Patient / reporter | Obtain permitted location or manual alternative |
| P5 | Review and confirm | Patient / reporter | Correct and confirm information |
| P6 | Submission confirmation | Patient / reporter | Confirm receipt and explain next steps |
| P7 | Incident status | Patient / reporter | View permitted coordination updates |
| H1 | Staff sign-in | Hospital staff | Authenticate |
| H2 | Live Queue | Emergency coordinator | Review incoming incidents |
| H3 | Incident Workspace | Authorized hospital staff | Decide and coordinate |
| H4 | Preparation task board | Hospital teams | Track operational readiness tasks |
| H5 | Capability and availability | Authorized hospital staff | Maintain facility declarations |
| H6 | Reports | Hospital administrator | Review operational KPIs |
| H7 | Staff and roles | Hospital administrator | Manage staff permissions |
