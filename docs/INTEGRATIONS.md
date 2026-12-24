# GoldenHours — External Integrations

**Document:** `INTEGRATIONS.md`  
**Status:** Draft for review  
**Scope:** External services, providers and hospital systems that GoldenHours may connect to.

---

## 1. Purpose

This document defines how GoldenHours may integrate with external services while preserving safety, privacy, reliability and clear responsibility boundaries.

Potential integration categories include:

- Maps, geocoding and location services.
- SMS and OTP delivery.
- Voice capture and speech-to-text.
- AI-assisted summarization.
- Push and email notifications.
- Hospital information systems (HIS/HMIS), electronic medical records and operational systems.
- Ambulance and emergency-service information sources.
- Analytics, monitoring and error reporting.

An integration is not automatically approved because a provider offers an API. Each integration requires a documented purpose, owner, data-flow review, security assessment, failure behaviour and approval.

## 2. Integration principles

Implementation alignment: external provider adapters belong behind FastAPI backend interfaces. Jinja2/HTMX browser requests must not call privileged providers directly, and provider credentials must remain server-side.



1. **Core workflows remain independent:** reporter intake, incident submission, hospital acceptance and readiness tracking must continue when optional providers are unavailable.
2. **Minimum necessary data:** send only the information required for the specific integration purpose.
3. **No unsupported claims:** do not describe a hospital resource, ambulance, bed, medicine or service as available unless an authoritative source confirms it and the data is sufficiently current.
4. **Human review for consequential information:** AI-generated summaries and externally retrieved operational information must be visibly distinguished from verified information.
5. **Provider independence:** keep provider-specific code behind internal interfaces so providers can be replaced without rewriting business workflows.
6. **Secure by default:** use encrypted transport, managed secrets, scoped credentials, access controls and audit records.
7. **Graceful degradation:** every non-essential integration must have a documented fallback.
8. **Explicit responsibility:** GoldenHours complements existing emergency services and hospital systems; it does not become an emergency dispatch authority or ambulance operator.

## 3. Integration priority

### 3.1 Simulation-first MVP

The MVP should use synthetic data and local or mocked adapters wherever possible.

| Integration | MVP approach | Real-provider connection |
|---|---|---|
| Maps and geocoding | Simulated or approved development map service | Later, after provider and privacy review |
| GPS / browser location | Browser permission with manual location fallback | Device and deployment testing required |
| OTP / SMS | Clearly labelled simulated OTP in development | Later, after provider selection |
| Voice transcription | Manual text input first; optional local/mock transcription | Later, after accuracy and privacy review |
| AI summarization | Deterministic mock or explicitly labelled development integration | Later, with human review and safety testing |
| Notifications | In-app notifications and mock delivery | Later, provider-specific approval |
| Hospital systems | Synthetic hospital directory and capability data | Pilot-specific integration only |
| Ambulance services | No dispatch integration; illustrative status only if clearly labelled | Formal partnership and authorization required |
| Analytics | Internal metrics based on synthetic events | Production observability after privacy review |

Do not use real patient data in development, demonstrations, screenshots, seed files or public portfolio material.

## 4. Integration architecture

External providers must be accessed through a backend integration layer rather than directly from privileged frontend code.

Recommended logical flow:

1. A GoldenHours workflow requests a capability, such as geocoding or sending a notification.
2. The application validates the user, workflow and data-sharing purpose.
3. The integration adapter validates and minimizes the request.
4. The adapter calls the approved provider using server-managed credentials where applicable.
5. The response is validated, normalized and assigned provenance and freshness metadata.
6. The application stores only the information needed for the workflow.
7. The user interface displays the result with appropriate status, source and limitations.
8. Failures are logged safely and handled using the documented fallback.

Provider-specific request and response formats must not leak throughout the domain model. Use internal normalized contracts and versioned adapters.

## 5. Maps, geocoding and location

### 5.1 Purpose

Location services may help a reporter provide an incident location and help staff understand approximate distance or route context.

Potential capabilities:

- Browser/device location permission.
- Manual address, landmark or locality entry.
- Address geocoding and reverse geocoding.
- Map display and location pin adjustment.
- Approximate distance or route estimates.
- Hospital directory display relative to a reported location.

### 5.2 Location collection

- Ask for location permission at the point it is useful and explain why it is requested.
- Provide manual location entry if permission is denied, unavailable or inaccurate.
- Let the reporter review and correct the selected location.
- Store the source of the location, such as device GPS, manually entered address or staff correction.
- Record capture time and, where available, accuracy metadata.
- Do not imply that a location is live if it is only a one-time capture.
- Do not continuously track a person unless a separate, justified and explicitly approved feature requires it.

A location pin is not proof of the patient's identity or exact physical presence.

### 5.3 Hospital distance and route information

- Treat route and travel-time estimates as estimates, not guarantees.
- Show when an estimate was retrieved and avoid presenting stale results as current.
- Account for missing roads, traffic conditions, provider limitations and uncertain starting locations.
- Do not automatically select a hospital based only on straight-line distance.
- Hospital matching must also consider verified service capability, operational status and the explicit acceptance workflow.
- Do not claim an ambulance is en route merely because a route has been calculated.

### 5.4 Provider selection

The maps provider, geocoding provider, map display terms, pricing, data retention and geographic coverage are open decisions. Review licensing and terms before using map tiles, geocoding or route data in a public or commercial deployment.

## 6. SMS, OTP and contact verification

### 6.1 Purpose

An approved messaging provider may deliver verification codes and limited transactional messages.

### 6.2 Requirements

- Keep provider credentials on the backend.
- Use approved sender identities and comply with applicable Indian messaging and telecom requirements.
- Do not send patient symptoms, detailed history or sensitive incident summaries in ordinary SMS.
- Keep message content minimal; direct users to an authenticated or otherwise secure channel for sensitive details.
- Apply OTP expiry, attempt limits, resend cooldowns and abuse monitoring as specified in `AUTHENTICATION.md`.
- Track delivery status separately from verification status.
- A provider's delivery receipt does not prove that the intended person read the message.
- Do not treat phone verification as proof of patient identity or legal authority.

The selected provider, sender registration, pricing, delivery coverage and fallback must be reviewed before production use.

## 7. Voice capture and speech-to-text

### 7.1 Purpose

Voice may make emergency reporting easier when typing is difficult. It is an optional input method, not a requirement for submitting a report.

### 7.2 Requirements

- Provide a clear manual-input alternative at every important step.
- Tell the reporter when audio is being captured and when it is being sent to an external service.
- Request only the permissions needed for the current interaction.
- Confirm critical transcribed values, especially phone numbers, names and location details.
- Treat transcription as unverified reporter input until reviewed.
- Preserve uncertainty rather than silently guessing unclear words.
- Do not infer a diagnosis from speech or reported symptoms.
- Define audio retention and deletion behaviour before enabling a real provider.
- Avoid retaining raw audio when a reviewed text record is sufficient.

Speech recognition must not block incident submission. If transcription fails, the reporter can continue manually or submit the information already provided.

## 8. AI-assisted summarization

### 8.1 Permitted purpose

An AI service may help convert reporter-provided information into a concise, structured handover draft.

Potential outputs include:

- Reporter's account of what happened.
- Reported symptoms, preserving the reporter's wording.
- Relevant history explicitly provided by the reporter.
- Contact and location fields, clearly marked by their verification status.
- Missing or unclear information for a human to review.

### 8.2 Prohibited use

AI must not:

- Diagnose a patient.
- Recommend medication or treatment.
- Determine clinical triage priority.
- Invent symptoms, history, vital signs or other facts.
- Convert an uncertain statement into a confirmed fact.
- Automatically accept or decline a hospital incident.
- Claim that a hospital, bed, ambulance or clinical team is ready without authoritative confirmation.

### 8.3 Data and review controls

- Use synthetic data for development and testing.
- Before sending real information to an AI provider, complete privacy, security, legal and clinical review.
- Confirm the provider's data processing, retention, training-use, residency and deletion terms.
- Minimize or remove direct identifiers where feasible and consistent with the task.
- Label generated content as an AI-generated draft.
- Allow the reporter or authorized staff member to review and correct the summary.
- Preserve the original reporter-provided information and provenance.
- Record model/provider version and generation metadata where appropriate, without retaining unnecessary prompts or sensitive content.
- Provide a non-AI fallback.

The final handover must distinguish reporter statements, AI-generated wording and information verified by an authorized person.

## 9. Notifications

Potential channels include in-app notifications, SMS, email and approved push-notification services.

Notification categories may include:

- Reporter submission acknowledgement.
- Hospital incident alert.
- Hospital acceptance, decline or clarification request.
- Destination-change or cancellation update.
- Readiness-task assignment or update.
- Referral coordination update.
- Security and account notifications.

Requirements:

- Keep business state in GoldenHours, not in the notification provider.
- A notification being sent or delivered must not itself change incident status.
- Use an outbox or equivalent reliable delivery pattern for important events.
- Make delivery attempts idempotent where possible.
- Track queued, sent, delivered, failed and acknowledged states separately.
- Avoid sensitive patient information in lock-screen previews, email subjects and ordinary SMS.
- Provide retry, backoff and dead-letter handling for persistent failures.
- Do not repeatedly send alerts without limits or deduplication.
- Define escalation rules with hospital stakeholders; do not invent universal response deadlines.

## 10. Hospital information systems and operational data

### 10.1 Potential systems

Future integrations may include:

- Hospital Information Systems (HIS/HMIS).
- Electronic Medical Record (EMR/EHR) systems.
- Bed-management systems.
- Laboratory and radiology systems.
- Pharmacy and inventory systems.
- Blood-bank information systems.
- Hospital staff or duty-roster systems.
- Referral and transfer systems.

### 10.2 Integration boundaries

GoldenHours is not intended to replace a hospital's core clinical or administrative system.

A hospital integration must have a clearly defined system of record for each data item. For example, a hospital's authorized bed-management system may be authoritative for bed status, while GoldenHours records whether its own pre-arrival coordination tasks have been completed.

Do not create two competing sources of truth for the same operational state.

### 10.3 Data freshness and capability verification

- Record the source system and time of last successful synchronization.
- Distinguish live, recently synchronized, manually updated, stale and unknown information.
- Do not treat a missing value as zero or unavailable unless the source defines that meaning.
- Do not display stale capability or inventory data as confirmed current availability.
- Define how conflicts between GoldenHours and the hospital system are resolved.
- Require authorized hospital staff to confirm consequential changes where integration data is incomplete or ambiguous.

### 10.4 Standards and interoperability

Potential standards and ecosystems may include ABDM-related interoperability guidance and HL7 FHIR where supported by the participating organization. The exact standard, version, profiles, consent flow and implementation guide must be confirmed with the hospital and relevant authorities.

Do not claim ABDM or FHIR compliance merely because a system uses a related data format. Formal conformance and applicable onboarding requirements must be validated.

## 11. Ambulance and emergency-service coordination

GoldenHours complements existing emergency response and ambulance services, including India's 112 and state ambulance arrangements.

For the MVP:

- Do not dispatch ambulances.
- Do not represent that a 112 or 108 request has been created.
- Do not imply that GoldenHours is an official emergency response centre.
- Do not show a simulated ambulance status as a real dispatch.
- Provide clear guidance to use the appropriate official emergency channel when emergency assistance is needed.

A future integration requires a formal relationship, authorized technical interface, operational responsibility agreement, escalation process and clear user-facing wording. Data exchange must not interfere with the existing dispatch authority's decisions.

## 12. Analytics, monitoring and error reporting

Operational analytics may use internal event data to measure workflow performance, such as:

- Time from submission to hospital acknowledgement.
- Time to explicit hospital acceptance or decline.
- Time to readiness-task completion.
- Arrival confirmation and non-arrival review outcomes.
- Referral coordination status.
- Notification delivery failures.
- Integration availability and latency.

Requirements:

- Keep reported reasons separate from confirmed diagnoses.
- Use aggregate or de-identified data where possible.
- Restrict exports by role and purpose.
- Avoid sending patient-identifiable content to general analytics or error-reporting services.
- Scrub tokens, contact details and sensitive payloads from exception traces.
- Define retention, access and deletion policies.
- Document metric definitions so reports are not misleading.

## 13. Security and provider governance

Before approval, every provider must undergo a proportionate review covering:

- Provider identity, ownership and reputation.
- Data processing location and subprocessors.
- Encryption in transit and at rest.
- Authentication, credential scopes and rotation.
- Access logging and incident notification commitments.
- Retention, deletion and backup behaviour.
- Availability, support and service-level commitments.
- Pricing, quotas and rate limits.
- Licensing and acceptable-use terms.
- Contractual, privacy and regulatory obligations.
- Exit strategy and data portability.

Secrets must be stored outside source control and frontend bundles. Use separate credentials for development, staging and production. Restrict outbound network access to approved providers where feasible.

## 14. Reliability and fallback matrix

| Integration failure | Required fallback |
|---|---|
| GPS unavailable or denied | Manual location entry and correction |
| Geocoding unavailable | Retain user-entered location text; mark coordinates unavailable |
| Route provider unavailable | Show location information without an ETA; do not invent a route |
| SMS / OTP provider unavailable | Allow initial emergency submission; mark contact unverified and restrict sensitive follow-up access |
| Speech-to-text unavailable | Manual text or structured input |
| AI service unavailable | Use the reporter's original information and a non-AI summary layout |
| Notification provider unavailable | Preserve the business event and retry through the controlled delivery process |
| Hospital integration unavailable | Show last synchronization time and stale/unknown status; use authorized manual confirmation |
| Ambulance integration unavailable | Direct users to official channels; do not imply dispatch |
| Analytics service unavailable | Continue core operations and queue or omit non-critical analytics safely |

A provider timeout must not be interpreted as success. State-changing requests require idempotency and reconciliation before retry.

## 15. Testing and acceptance criteria

Before an integration is enabled, verify that:

1. The integration has an approved owner, purpose and data classification.
2. Only necessary data is sent to the provider.
3. Credentials are not present in source code, frontend bundles or logs.
4. Provider responses are schema-validated and treated as untrusted.
5. Provider failure does not block core emergency workflows.
6. Stale and unknown operational data is clearly distinguished from current verified data.
7. Notifications do not change business state by themselves.
8. AI-generated content is labelled and reviewed before being treated as confirmed.
9. Manual location and intake fallbacks work.
10. Retry behaviour cannot create duplicate state-changing actions.
11. Monitoring and audit events avoid unnecessary sensitive information.
12. Synthetic data is used in development and demonstration environments.
13. The integration can be disabled without breaking the core application.

## 16. Open decisions

The following must be decided only when a concrete integration is approved:

- Maps, geocoding and route provider.
- SMS/OTP provider and applicable Indian messaging requirements.
- Speech-to-text provider and audio retention policy.
- AI provider, model, processing location and data-use terms.
- Notification channels and delivery provider.
- Hospital system partners and supported interoperability standards.
- Whether any ambulance or emergency-service partnership is feasible.
- Monitoring and analytics providers.
- Integration owners, service levels, budgets and support arrangements.

No provider, API key, paid plan or production integration is selected by this document.

## 17. Acceptance criteria for this document

`INTEGRATIONS.md` is ready for implementation planning when:

- MVP mocks and future real-provider integrations are clearly separated.
- Every integration has a purpose, data boundary and fallback.
- Hospital and ambulance responsibilities are not misrepresented.
- AI and location limitations are explicit.
- Security, privacy, provenance and data-freshness requirements are defined.
- Provider choices remain open until separately reviewed and approved.
