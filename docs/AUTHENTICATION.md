# GoldenHours — Authentication and Authorization

**Document status:** Draft for founder approval  
**Version:** 0.1  
**Last updated:** 24 December 2026  
**Product:** GoldenHours — Emergency pre-arrival coordination and hospital readiness  
**Related documents:** `PRD.md`, `DESIGN.md`, `ARCHITECTURE.md`, `DATABASE.md`, `API.md`, `AGENTS.md`, `PLAN.md`, `FEATURES.md`  
**Implementation status:** Security and access specification only. No authentication code, provider configuration or live OTP service is authorized by this document.

---

## 1. Purpose

This document defines how GoldenHours identifies users, protects access to incident information and authorizes actions.

Authentication answers **"Who is making this request?"** Authorization answers **"What is this identified user allowed to see or do?"**

GoldenHours has two distinct access contexts:

1. **Reporter access:** A person must be able to start an emergency report without first creating a GoldenHours account. Any later access to incident details must use a separate, secure mechanism.
2. **Hospital and platform access:** Staff must authenticate before accessing protected operational data, and their permissions must be limited to their assigned organization and role.

The system must prioritize emergency access, patient privacy, least privilege and auditable decisions.

## 2. Core principles

1. **No account before emergency reporting:** The initial reporter intake must not require account registration or staff-style login.
2. **A reference is not a credential:** An incident reference alone must never reveal sensitive incident details.
3. **Separate authentication from authorization:** A valid login does not grant unrestricted access.
4. **Least privilege:** Give each role only the access required for its tasks.
5. **Hospital isolation:** A hospital user must not access another hospital's incidents by changing an identifier or URL.
6. **Backend enforcement:** Every protected operation must be authorized by the server.
7. **No secrets in logs:** Passwords, OTPs, session tokens and recovery secrets must not be logged.
8. **Human and emergency fallback:** Authentication failure must not be represented as emergency-service contact. Users must retain clear guidance to use existing emergency services.
9. **Auditability:** Privileged access and consequential authorization changes must be recorded.
10. **Data minimization:** Do not collect identity details solely because an authentication provider makes them available.

## 3. User categories and access model

| Category | Authentication requirement | Intended access |
|---|---|---|
| Reporter before submission | No GoldenHours account required | Create and review an incident draft. |
| Reporter after submission | Secure incident-specific access mechanism | Limited status and permitted update/request actions. |
| Hospital staff | Authenticated account | Hospital queue and actions allowed by role. |
| Hospital administrator | Authenticated account plus administrator role | Manage users, memberships and approved hospital configuration. |
| Platform administrator | Strongly protected privileged account | Restricted platform-level operations. |
| Demo reviewer | Synthetic demo account or read-only demo access | Clearly labelled synthetic demonstration data only. |

A patient and reporter may be the same person. A companion may submit information for a patient. The system must not assume that the reporter is the patient or that the reporter has legal authority to make clinical decisions.

## 4. Reporter access

### 4.1 Start and submit without account registration

The reporter must be able to:
- Open the intake flow without creating a username or password.
- Enter information manually.
- Review and correct the incident draft.
- Submit the incident using the approved API.
- Receive a non-secret incident reference and a clear submission result.

The incident reference is a locator for communication, not proof of identity. It must not function as a bearer credential.

### 4.2 Secure access to an existing incident

After submission, a reporter may need to view limited status or submit a destination-change or cancellation request.

The final access method must be selected and approved before implementation. Candidate approaches include:
- A short-lived, single-purpose verification code sent to the confirmed contact channel.
- A short-lived, high-entropy access link delivered through a verified channel.
- A combination of incident reference and an additional verification step.

The chosen mechanism must:
- Be bound to one incident and one permitted purpose.
- Expire after a defined period.
- Be revocable.
- Be rate-limited against guessing and abuse.
- Avoid exposing patient details in the URL or notification preview.
- Avoid granting hospital staff access.
- Support safe recovery when a reporter loses access.

**Open decision:** The precise reporter status-access mechanism, its expiry and its recovery procedure require approval. Do not implement an assumed mechanism.

### 4.3 Reporter contact verification

Contact capture and contact verification are different states.

The system must distinguish:
- `captured`: the number was entered or transcribed.
- `confirmed`: the reporter reviewed and confirmed the displayed number.
- `verified`: the approved verification challenge succeeded.

A confirmed number must not be labelled verified unless the verification process has actually succeeded.

Contact verification must not be presented as proof of patient identity, legal guardianship or clinical authority.

### 4.4 OTP requirements, if approved

If an OTP mechanism is selected:
- Generate codes using a cryptographically secure random source.
- Use a short, documented validity period.
- Limit attempts and resend frequency.
- Invalidate a code after successful use.
- Store only a secure verifier or equivalent protected representation, not a reusable plaintext code.
- Do not include codes in application logs, analytics, crash reports or support messages.
- Avoid revealing whether a phone number is already associated with an incident.
- Clearly distinguish test-mode codes from real provider-delivered codes.
- Do not make OTP completion a substitute for contacting emergency services.

For the simulation-first prototype, use a clearly labelled simulated verification flow unless a real provider is separately approved.

## 5. Hospital staff authentication

### 5.1 Account access

Hospital staff must authenticate before accessing protected hospital information.

The eventual implementation must use the authentication approach approved in the architecture and technology decisions. This document does not select a provider or prescribe a final token/session technology.

Minimum requirements:
- Unique staff identities; no shared generic staff account for consequential actions.
- Secure credential handling by the chosen authentication system.
- Protected session creation and termination.
- Account disablement and access revocation.
- Safe password reset or account recovery where passwords are used.
- Appropriate protection against repeated login attempts.
- No credentials embedded in source code or client bundles.

### 5.2 Multi-factor authentication

Multi-factor authentication (MFA) should be evaluated for hospital administrators and platform-level privileged accounts, and for other roles according to the threat model and operational feasibility.

MFA method, recovery and enforcement policy are open implementation decisions. Do not add an insecure home-grown MFA system.

### 5.3 Session management

The selected session approach must define:
- Session lifetime and inactivity timeout.
- Secure renewal and termination.
- Logout behaviour.
- Revocation after account disablement or role removal.
- Protection against session theft and cross-site request forgery where applicable.
- Secure cookie or token storage appropriate to the approved architecture.
- Re-authentication for sensitive administrative actions where justified.

Do not store long-lived secrets in browser local storage by default. The final storage approach must be reviewed against the chosen frontend and backend architecture.

## 6. Roles and permissions

Use role-based access control (RBAC) with organization scoping. A role grants a set of actions; hospital membership limits where those actions apply.

### 6.1 Proposed roles

| Role | Typical permissions | Restrictions |
|---|---|---|
| Reporter | Create an incident; access permitted status; submit permitted update requests. | No hospital queue or staff-only details. |
| Hospital intake staff | View routed incidents; request clarification; accept or decline where assigned. | No platform administration; no unrelated hospital data. |
| Hospital coordinator | View accepted incidents; coordinate preparation tasks; record permitted lifecycle events. | No access outside assigned hospital and role. |
| Hospital team member | View assigned task context; update assigned tasks. | No broad incident administration unless separately granted. |
| Hospital administrator | Manage hospital membership, roles and approved facility declarations. | Cannot administer another hospital or platform-wide settings. |
| Platform support | Limited support access under an approved support procedure. | No default unrestricted clinical-data access. |
| Platform administrator | Manage approved platform-level configuration and privileged support actions. | Highly restricted, audited and protected. |
| Demo reviewer | Read-only access to synthetic demonstration data. | No real patient data and no consequential live actions. |

These are proposed role names. The exact permission matrix must be confirmed before implementation.

### 6.2 Permission rules

- Deny access by default.
- Check permissions on every protected server-side operation.
- Scope hospital data queries by the authenticated user's active hospital membership.
- Do not trust a `hospital_id`, `user_id`, `role` or permission value supplied by the client without server-side validation.
- Re-check authorization when a user changes active hospital context.
- Prevent users from granting themselves roles.
- Restrict platform-wide support access and audit its use.
- Apply the same authorization rules to APIs, exports, background jobs and administrative tools.

### 6.3 Organization and tenant isolation

Every hospital-owned resource must be associated with the correct hospital or tenant context.

The backend must verify that:
- The authenticated user has active membership in the requested hospital.
- The requested incident belongs to that hospital or is otherwise explicitly shared under an approved workflow.
- Task, report, referral and facility records belong to the authorized organization.
- Identifiers cannot be manipulated to cross organization boundaries.

A frontend filter is not a security boundary. Tenant isolation must be tested at the API and data-access layers.

## 7. Sensitive actions and authorization

The following actions require explicit permission checks and appropriate audit records:

- Accepting or declining an incident.
- Changing an incident's destination or processing a cancellation request.
- Recording arrival or closure.
- Updating hospital preparation tasks.
- Creating or changing hospital capability/availability declarations.
- Adding, disabling or changing staff memberships and roles.
- Exporting reports containing sensitive or organization-specific information.
- Accessing privileged support or platform administration functions.

Where the approved workflow requires an action to be performed by a particular role, a more privileged role must not automatically bypass the business process unless that exception is explicitly documented.

## 8. Access lifecycle

### 8.1 Staff onboarding

A hospital administrator or approved onboarding process creates or invites a staff account.

The process must:
- Confirm the intended hospital membership.
- Assign the minimum required role.
- Use a secure account activation process.
- Record who granted access and when.
- Avoid creating shared accounts.

### 8.2 Role or hospital change

When a staff member changes team, role or hospital:
- Update the membership and permission records.
- Revoke or refresh affected sessions as required.
- Remove permissions that are no longer needed.
- Preserve audit history of the change.

### 8.3 Suspension and offboarding

When access is no longer appropriate:
- Disable or revoke the account/membership promptly.
- Revoke active sessions or tokens according to the chosen architecture.
- Preserve incident and audit history.
- Do not delete operational records merely because a staff account is disabled.

### 8.4 Reporter access expiry

Reporter access must be limited to the incident and purpose for which it was granted. Expiry and revocation must not delete the incident or its audit history.

The retention and access period must be determined through the approved privacy and operational policy; this document does not invent a legal retention duration.

## 9. Authorization and error behaviour

The API must return consistent, non-revealing errors.

- Unauthenticated access to a protected resource should be rejected.
- Authenticated but unauthorized actions should be rejected.
- A response must not reveal whether another hospital's incident exists.
- Invalid, expired or revoked reporter access must not reveal sensitive incident details.
- Repeated failed authentication or verification attempts must be rate-limited.
- Error messages must not disclose passwords, OTPs, tokens, internal secrets or sensitive record contents.

The precise HTTP status and error response structure must follow `API.md`.

## 10. Audit and security monitoring

Record security-relevant events such as:
- Successful and failed staff authentication events, subject to privacy-safe logging.
- Session revocation and account disablement.
- Role and hospital membership changes.
- Privileged support access.
- Sensitive report exports.
- Authorization failures and suspicious repeated attempts.
- Reporter verification outcomes without recording the OTP itself.

Audit records should include the minimum useful context, such as actor, action, target, timestamp, outcome and organization scope.

Do not log:
- Passwords.
- OTP values.
- Session cookies or bearer tokens.
- Secret keys or provider credentials.
- Raw audio or full medical narratives unless a separately approved, strictly necessary purpose exists.

Access to security logs must itself be restricted.

## 11. Privacy and data protection

Authentication data and incident information must be handled according to data minimization and purpose limitation.

Requirements:
- Collect only the identity/contact information needed for the workflow.
- Keep authentication secrets separate from incident content.
- Restrict incident details by role and organization.
- Avoid sensitive information in URLs, page titles, notification previews and analytics.
- Use encryption in transit and appropriate encryption at rest in the selected deployment.
- Define retention, deletion, backup and access-review procedures before real patient data is used.
- Use synthetic identities and phone numbers in development and demonstration.
- Review applicable Indian legal, privacy, healthcare and cybersecurity obligations with qualified professionals before a real pilot.

This document is a product security specification, not legal advice or a compliance certification.

## 12. Prototype authentication approach

For the first simulation-first prototype, the recommended scope is:

1. No reporter account is required to create a synthetic incident.
2. Reporter access to any post-submission detail is limited to a deliberately designed demo mechanism, not a guessable incident ID.
3. Hospital users sign in through a controlled synthetic demo account setup.
4. Hospital roles and tenant boundaries are enforced in the backend.
5. OTP, SMS, email, voice and external identity providers are simulated or omitted unless separately approved.
6. No real patient information, real phone number or production credential is used.
7. Demo-only shortcuts are visibly labelled and cannot be enabled in a production configuration.

**Important:** The exact demo login and reporter status-access mechanisms remain open decisions until the authentication approach and stack are approved.

## 13. Security test requirements

Before a relevant feature is accepted, test at least:

- Protected hospital route without authentication.
- Invalid or expired session.
- Disabled staff account.
- Staff member removed from a hospital.
- User attempting to access another hospital's incident by changing an identifier.
- User attempting an action outside their role.
- Reporter attempting to use an incident reference alone to view sensitive details.
- Expired, revoked, incorrect or repeatedly guessed verification challenge, if OTP/access links are implemented.
- Session revocation after role removal or account disablement.
- Unauthorized report export.
- Audit history for sensitive administrative and workflow actions.
- Logs and error messages for accidental secret or patient-data exposure.

Tests must use synthetic accounts and data.

## 14. Open decisions

The following require explicit approval before implementation:

1. Final authentication provider or self-managed approach for hospital staff.
2. Password, passwordless or federated login approach.
3. Whether MFA is required for each staff role.
4. Session strategy, lifetime, renewal and revocation rules.
5. Reporter post-submission access mechanism.
6. Whether reporter OTP verification is needed for the prototype or only a future live workflow.
7. OTP delivery provider and language/channel support, if applicable.
8. Exact role-permission matrix and whether users may belong to multiple hospitals.
9. Privileged support-access process.
10. Production retention, deletion and access-review policy.
11. Applicable legal and regulatory review requirements for a real pilot.

## 15. Approval checklist

- [ ] Reporter intake does not require account registration.
- [ ] An incident reference alone is never an access credential.
- [ ] Reporter status access is separately secured.
- [ ] Captured, confirmed and verified contact states are distinct.
- [ ] Hospital staff authenticate before protected access.
- [ ] Roles use least privilege and hospital-scoped authorization.
- [ ] Backend authorization is mandatory for every protected action.
- [ ] Sensitive workflow and administrative actions are auditable.
- [ ] Passwords, OTPs and session secrets are never logged.
- [ ] Prototype authentication uses synthetic users and clearly labelled simulation.
- [ ] Real patient data and live identity/OTP services require separate approval.
- [ ] Open authentication decisions remain unresolved until explicitly approved.

---

## 16. Final instruction

Do not implement an authentication provider, OTP flow, session strategy or reporter access mechanism based on assumption. The core technology stack is approved, but the identity/OTP provider and detailed authentication choices remain open. Resolve those choices and obtain explicit approval for the specific implementation task first.

Authentication must protect patient information without making the initial emergency reporting path unnecessarily difficult. Authorization must be enforced on the server, scoped to the correct hospital and verified through tests.

**Approving this document confirms the access requirements and proposed boundaries only. It does not authorize authentication code, provider setup, live OTP delivery or deployment.**
