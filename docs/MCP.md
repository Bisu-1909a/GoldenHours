# GoldenHours — Model Context Protocol (MCP)

**Document:** `MCP.md`  
**Status:** Draft for review  
**Scope:** Whether and how GoldenHours may connect to Model Context Protocol (MCP) servers and tools.

---

## 1. Purpose

This document defines the boundaries for using the Model Context Protocol (MCP) in GoldenHours.

MCP is a standard way for an AI application to discover and use tools or contextual resources exposed by an MCP server. It is an integration mechanism, not a requirement for building GoldenHours and not an authorization system for patient or hospital data.

The MVP must work without MCP. MCP may be introduced later where it provides a clear, controlled benefit.

## 2. Product principles

- **MCP is optional:** core emergency reporting, hospital acceptance, readiness tasks and incident lifecycle must work without an MCP server.
- **No AI dependency for emergency submission:** an MCP outage must not prevent the basic reporter workflow or core hospital operations.
- **Human oversight:** MCP tools must not make clinical diagnoses, prescribe treatment, determine clinical priority or autonomously accept an incident for a hospital.
- **Least privilege:** expose only the minimum tools and data required for a specific approved workflow.
- **Explicit authorization:** every tool invocation must be authorized by GoldenHours, not merely because an MCP server advertises a tool.
- **Traceability:** record tool calls, outcomes and the user or system workflow that initiated them, without logging unnecessary sensitive content.
- **Untrusted output:** treat tool descriptions, returned text, files and other MCP results as untrusted input.
- **Fail safely:** if a tool is unavailable, returns invalid data or exceeds its permissions, stop that tool action and use a safe fallback.

## 3. MVP decision

MCP is **out of scope for the first simulation-first MVP** unless a later approved requirement demonstrates that it is necessary.

The first prototype should implement its core workflows through the application's own API and controlled service layer. This avoids adding an external tool protocol, additional credentials and another operational dependency before the product's basic workflow has been validated.

The documentation includes MCP rules now so that a future integration does not introduce unsafe or inconsistent behaviour.

## 4. Potential future use cases

Potential MCP use cases may include:

| Potential use | Example | Boundary |
|---|---|---|
| Approved knowledge lookup | Retrieve approved hospital process guidance | Must use curated, versioned sources; not a substitute for clinician judgment |
| Operational reporting | Prepare a summary of synthetic or authorized aggregate metrics | Apply role permissions and data minimization |
| Development assistance | Help developers inspect approved project documentation or test data | Must not expose production secrets or patient data |
| Approved directory lookup | Retrieve hospital capability information from an authorized source | Data must be timestamped, attributable and validated |
| Administrative support | Help an authorized administrator locate configuration information | Read-only by default; changes require explicit approval and audit |

These are candidate use cases, not committed MVP features.

## 5. Architecture and trust boundaries

If MCP is adopted, it must sit behind a controlled GoldenHours integration layer.

Conceptual flow:

1. An authorized user or approved application workflow requests an operation.
2. GoldenHours authenticates the user or service and checks permissions.
3. GoldenHours validates the requested operation and the data that may be shared.
4. The integration layer invokes an allowlisted MCP server and tool.
5. The returned content is treated as untrusted and validated against the expected schema and business rules.
6. GoldenHours presents the result or uses it in an approved workflow.
7. Sensitive or consequential changes require explicit user confirmation and are recorded in the audit trail.

The browser must not connect directly to a privileged MCP server or receive its private credentials. MCP credentials and server configuration must remain in a trusted backend or approved integration environment.

MCP must not bypass the application's API authorization, tenant isolation, audit logging or domain rules.

## 6. Tool approval and allowlisting

Only explicitly reviewed and approved MCP servers and tools may be enabled.

For each approved server, document:

- Server name, owner and purpose.
- Hosting location and environment.
- Authentication method and credential owner.
- Data categories the server can receive and return.
- Exact approved tool names and permitted operations.
- Required user roles and workflow scopes.
- Whether the tool is read-only or can change external state.
- Timeout, rate limit and failure behaviour.
- Logging and retention requirements.
- Review date, approver and removal procedure.

Do not automatically enable newly discovered tools. Tool names and descriptions can change; re-review changes before allowing them in production.

## 7. Permission model

MCP access must follow the same role and resource permissions defined in `AUTHENTICATION.md`.

- Reporter guest sessions must not receive general MCP access.
- Hospital staff may use only tools approved for their role and active hospital context.
- Hospital administrators may use approved administrative tools, but administrator status alone does not grant access to patient content.
- Platform support access must be time-limited, justified and audited.
- Integration service identities must have narrow, server-side scopes.

A tool must not accept a hospital ID, incident ID, role or user identity as trusted merely because the value was supplied in tool arguments. GoldenHours must resolve and validate those values against the authenticated principal and authorized resource scope.

## 8. Data protection

Before sending data to an MCP server, GoldenHours must determine whether the data is necessary and whether the server is approved to receive it.

Requirements:

- Do not send identifiable patient information to a general-purpose or unreviewed MCP server.
- Use synthetic data in development and demonstrations.
- Prefer aggregate, minimized or de-identified data when it is sufficient.
- Do not send passwords, OTPs, access tokens, signing keys or other secrets as tool arguments.
- Do not expose full incident transcripts by default.
- Apply purpose limitation, retention and access controls to data received or stored by an MCP server.
- Document any cross-border processing, third-party hosting or onward data sharing before a real deployment.
- Ensure sensitive information is not placed in tool names, descriptions, URLs or diagnostic logs.

A future real-patient integration requires privacy, security, legal and clinical review before activation.

## 9. Prompt injection and untrusted content

MCP tool results are data, not instructions.

GoldenHours must assume that returned text, documents, web content and tool metadata may contain misleading or malicious instructions. Such content must never override system rules, application authorization or approved workflows.

Controls include:

- Keep tool output separate from trusted system instructions.
- Validate structured results against strict schemas.
- Limit the size and type of content accepted.
- Do not execute code, shell commands or arbitrary links returned by a tool.
- Do not allow a tool result to grant permissions or change the authenticated user's identity.
- Require human review before consequential actions.
- Record suspicious or malformed results for security review without unnecessarily retaining sensitive content.

An MCP server must not be trusted solely because it is internally hosted or previously approved.

## 10. Read-only and state-changing tools

Read-only tools are preferred.

Any tool that changes GoldenHours or an external system requires additional controls:

- A clearly defined business purpose and approved owner.
- A narrowly scoped operation.
- Server-side authorization and input validation.
- Explicit user confirmation for consequential actions.
- Idempotency or duplicate-action protection where appropriate.
- Audit records containing actor, tool, operation, target, timestamp and outcome.
- A defined error, retry and reconciliation strategy.

MCP must not independently perform any of the following:

- Diagnose a patient or recommend treatment.
- Decide clinical triage priority.
- Accept or decline an emergency incident on behalf of a hospital.
- Dispatch an ambulance or represent that one has been dispatched.
- Confirm a bed, blood product, medicine, staff member or other resource without an authoritative verified source.
- Cancel an incident based only on GPS inactivity or an inferred patient state.
- Change a patient's destination without the approved workflow and required confirmation.

## 11. Reliability and operational controls

For every MCP server and tool, define:

- Connection and request timeouts.
- Maximum response size.
- Rate limits and concurrency limits.
- Retry rules, including which operations must never be retried blindly.
- Circuit-breaker or temporary-disable behaviour where appropriate.
- Health monitoring and alert ownership.
- Version compatibility and change-management process.
- A safe fallback when the service is unavailable.

A timeout or ambiguous result from a state-changing tool must not be interpreted as success. The integration must reconcile the actual external state before retrying an operation that could create duplicates.

Core emergency workflows must remain usable when every optional MCP integration is disabled.

## 12. Audit and observability

For each tool invocation, record the minimum information needed to reconstruct the operation:

- Authenticated actor or service identity.
- Approved MCP server and tool identifier.
- Associated workflow and authorized resource scope.
- Invocation time, duration and outcome.
- Confirmation status for consequential operations.
- Correlation or idempotency identifier where applicable.
- Error category, without exposing credentials or unnecessary patient details.

Do not log secrets, complete authentication headers, OTPs or full patient payloads by default. Apply access restrictions and retention rules to integration logs.

## 13. Testing requirements

Before an MCP integration is enabled, tests must verify:

1. Unapproved servers and tools cannot be invoked.
2. A user cannot call tools outside their role or hospital scope.
3. Tool arguments cannot override authenticated identity or authorization.
4. Malformed, oversized and unexpected tool results are rejected safely.
5. Prompt-injection content in tool output cannot change application rules.
6. Sensitive data is minimized before leaving GoldenHours.
7. Secrets are not exposed to the browser, logs or tool arguments.
8. Timeouts and outages do not block core emergency workflows.
9. Ambiguous state-changing outcomes are reconciled before retry.
10. Consequential actions require the defined confirmation and audit controls.
11. Disabling an MCP server leaves the core product functional.
12. Tests use synthetic data unless a separately approved test environment exists.

## 14. Implementation guidance

MCP is not required for the core MVP. If later approved, MCP server/tool calls must be initiated and mediated by the FastAPI backend; credentials and tool permissions must never be exposed to Jinja2 templates, HTMX responses or browser JavaScript. Keep provider adapters isolated from the core domain modules.



If MCP is approved for a later phase:

- Select a maintained MCP implementation compatible with the approved technology stack.
- Review the protocol version, transport and authentication model before adoption.
- Pin and review dependencies; monitor security advisories.
- Keep server configuration and credentials outside source control.
- Use separate credentials and servers for development, staging and production.
- Restrict network access to approved destinations.
- Maintain an inventory of servers, tools, scopes and owners.
- Review permissions and server behaviour periodically.
- Provide an emergency disable switch for each integration.
- Update `ARCHITECTURE.md`, `API.md`, `INTEGRATIONS.md`, `TESTING.md` and relevant security documentation when an integration is approved.

This document does not select an MCP SDK, transport, server vendor or hosting provider. Those decisions depend on the final stack and the specific integration.

## 15. Open decisions

Before any MCP integration is implemented, decide:

- Which concrete business requirement justifies MCP rather than a normal internal service or API?
- Which server and tool are required, and who owns them?
- What data will be exchanged, and where will it be processed?
- Which roles and workflows may invoke each tool?
- Is the operation read-only or state-changing?
- What confirmation, audit and recovery controls are required?
- What are the provider's availability, security and data-retention commitments?
- Who reviews server updates and handles incidents?
- How can the integration be disabled without affecting core operations?

## 16. Acceptance criteria

`MCP.md` is ready for implementation planning when:

- The optional status of MCP is understood and accepted.
- Every proposed server and tool has a documented purpose and owner.
- Data access and role boundaries are defined.
- Read-only and state-changing operations are distinguished.
- Prompt-injection, privacy, reliability and audit controls are testable.
- A safe fallback and disable procedure are defined.
- No MCP integration is treated as a prerequisite for the simulation-first MVP.
