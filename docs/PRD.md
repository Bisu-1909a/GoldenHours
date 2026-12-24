# GoldenHours --- Product Requirements Document (PRD)

**Document status:** Draft for founder approval\
**Version:** 0.1\
**Last updated:** 24 December 2026\
**Product category:** Emergency-care coordination and hospital-readiness
platform\
**Initial research geography:** India, with Odisha/Bhubaneswar as the
proposed discovery region\
**Implementation status:** Idea and discovery stage; no application code
is authorized by this document.

------------------------------------------------------------------------

## 1. Product overview

GoldenHours is a proposed emergency-care coordination platform that
connects patients or their reporters with participating hospitals before
arrival. It aims to reduce avoidable delays caused by fragmented
emergency communication, repeated information collection, uncertain
hospital capability, manual coordination, and poorly visible preparation
tasks.

The product has two primary interfaces:

1.  **Patient / reporter interface:** A low-friction, voice-first
    emergency intake experience that can be started without creating an
    account.
2.  **Hospital operations interface:** An authenticated workspace for
    authorized hospital staff to review incoming incidents, make
    acceptance decisions, coordinate preparation tasks, track arrival
    and manage referrals.

GoldenHours is intended to complement existing emergency services,
ambulance operators and hospital information systems. It is not an
emergency dispatch authority, ambulance provider, diagnostic system,
clinical triage replacement or substitute for a hospital's emergency
department.

### Product positioning

**Emergency pre-arrival coordination and hospital readiness.**

### Proposed product promise

Help the right hospital receive useful information earlier and
coordinate its readiness before a patient arrives---without delaying
access to emergency services.

------------------------------------------------------------------------

## 2. Problem statement

During a medical emergency, patients and accompanying people may be
under stress, have limited ability to communicate, lack medical
documents, or be unable to complete lengthy forms. Information may be
repeated to several people as the patient moves between ambulance teams,
reception, triage and clinical staff.

Hospitals may receive incomplete or late information about an incoming
patient. Staff may need to establish the patient's identity and history,
check facility capability, locate an appropriate bed, contact clinical
teams, prepare equipment, and coordinate diagnostics or specialist
support. These tasks can be spread across departments and communication
channels.

A patient may also reach a facility that cannot provide the required
service or capacity. Referral and inter-hospital transfer can introduce
additional coordination, documentation and transport delays.

GoldenHours proposes a shared coordination workflow to: - collect and
structure information before arrival; - make facility capability and
current readiness more visible; - record explicit hospital acceptance or
decline; - assign and track preparation tasks; - coordinate referral and
transfer handovers; - measure operational bottlenecks using reliable
timestamps.

The product must not create a new prerequisite that delays emergency
treatment. Patients must be able to contact established emergency
services directly, and hospitals must follow applicable emergency-care
obligations regardless of GoldenHours availability.

### Evidence discipline

A claim that 75--85% of Indian emergency patients experience the
specific administrative and coordination problems described by the
founder has not been verified in the research completed so far.
GoldenHours must not use this percentage in its public materials unless
a credible, relevant source is found. The prevalence of each problem
must be validated with hospitals and patients in the target region.

------------------------------------------------------------------------

## 3. Research-informed context

The initial desk research identified the following relevant ecosystem:

-   India's Emergency Response Support System (ERSS) provides the
    unified 112 emergency response framework.
-   National Health Mission supports 108 and 102 ambulance services,
    with state-level implementation differences.
-   Odisha's National Health Mission describes integrated patient
    transport services that include 108 emergency ambulance service,
    boat ambulance and referral transport.
-   ABDM provides registries and consent-based health-information
    exchange mechanisms that may be relevant to future interoperability.
-   Existing providers and products already cover parts of the market,
    including emergency call operations, ambulance coordination,
    hospital management systems and clinical records.

### Research sources

1.  Ministry of Home Affairs, **ERSS 2.0 Guidelines**:
    https://mha.gov.in/files/inline-documents/GuidelinesERSS20_03112026.pdf
2.  National Health Mission, **ERS / Patient Transport Service**:
    https://nhm.gov.in/nhm_components/index1.php?lang=1&level=2&lid=189&sublinkid=1217
3.  National Health Mission Odisha, **Patient Transport**:
    https://nhmodisha.gov.in/patient_transport_2/
4.  National Health Systems Resource Centre, **Operational Guidelines
    for National Ambulance Services**:
    https://www.nhsrcindia.org/sites/default/files/2026-09/Operational%20Guidelines%20for%20National%20Ambulance%20Services.pdf
5.  Ministry of Health and Family Welfare / PIB, **ABDM cybersecurity
    and consent**:
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=2152537
6.  ABDM, **HIP / HIU Guidelines**:
    https://abdm.gov.in/strapicms/uploads/HIP_HIU_Guidelines_f85df336ec.pdf
7.  RED.Health hospital solutions:
    https://www.red.health/solutions/hospitals
8.  Medulance services: https://medulance.com/
9.  MocDoc hospital management system:
    https://mocdoc.com/hospital-management-system
10. BEL Health Management Information System:
    https://bel-india.in/software/software-products/health-management-information-system-product/
11. Practo Ray plans:
    https://www.practo.com/providers/clinics/ray/plans?override=true

Sources are a starting point for discovery, not a substitute for primary
research, clinical review or legal review. Vendor claims should be
treated as vendor-reported until independently validated. Enterprise
pricing is often quote-based and may not be publicly available.

------------------------------------------------------------------------

## 4. Target users and stakeholders

### Primary users

  -----------------------------------------------------------------------
  User group              Needs and pain points   Proposed value
  ----------------------- ----------------------- -----------------------
  Patient                 Stress, difficulty      Short voice-first
                          typing, limited         reporting and incident
                          information,            status
                          uncertainty about       
                          destination             

  Family member /         Repeating details and   One structured incident
  reporter                coordinating calls      summary and contact
                                                  point

  Emergency operations    Multiple incoming       Central alert queue,
  coordinator             requests and cross-team acknowledgement and
                          communication           task tracking

  Emergency nurse /       Need to know incoming   Preparation checklist
  nursing supervisor      workload and assigned   and team visibility
                          tasks                   

  Emergency physician     Incomplete pre-arrival  Structured, clearly
                          information             attributed handover
                                                  information

  Hospital administrator  Limited visibility into Operational reports and
                          delays and resource use trend analysis
  -----------------------------------------------------------------------

### Supporting stakeholders

-   Ambulance operators and Emergency Medical Technicians (EMTs)
-   Bed management staff
-   Pharmacy and medication-support staff
-   Respiratory care staff
-   Laboratory and imaging teams
-   Referral / transfer coordinators
-   Hospital IT and information-security teams
-   Hospital leadership and quality teams
-   Government emergency-service authorities, where formal integration
    is approved

### Initial target segment

For the first discovery and prototype cycle: - Patients and accompanying
reporters in simulated emergency scenarios. - One or two participating
hospital workflows, represented initially with synthetic facilities and
staff. - Emergency coordinators, nurses and administrators who can
review the workflow.

The first release is a demonstration prototype, not a live public
medical service.

------------------------------------------------------------------------

## 5. Goals and non-goals

### Product goals

1.  Make emergency reporting possible without requiring account creation
    first.
2.  Support voice-first intake with manual fallback.
3.  Produce a structured incident summary that distinguishes reported
    information from AI-generated interpretation.
4.  Generate a unique temporary incident identifier.
5.  Show suitable participating hospitals based on verified capability
    data and declared availability.
6.  Require an explicit hospital acceptance decision.
7.  Give hospital staff a shared view of incoming incidents and
    preparation tasks.
8.  Track preparation, arrival, cancellation, non-arrival and referral
    events with timestamps and audit history.
9.  Provide operational analytics that help identify process
    bottlenecks.
10. Design for privacy, accessibility, reliability and future
    interoperability.

### Non-goals for the MVP

-   Diagnosing diseases or assigning a definitive clinical severity
    score using AI.
-   Recommending or prescribing medication, injections, oxygen settings
    or treatment.
-   Replacing a clinician's triage or treatment decision.
-   Operating an ambulance fleet or guaranteeing ambulance dispatch.
-   Automatically dispatching public emergency services.
-   Direct integration with 112 / 108 without formal authorization and
    technical partnership.
-   Live integration with real hospital systems before agreements and
    security review.
-   Storing real patient health information in the public demonstration.
-   Claiming that the prototype improves survival or guarantees clinical
    outcomes.
-   Replacing a full Hospital Information System (HIS/HMIS), Electronic
    Medical Record (EMR) or ambulance command platform.

------------------------------------------------------------------------

## 6. Core user journeys

### Journey A --- Patient or reporter creates an incident

1.  User opens the GoldenHours patient page.
2.  The page prominently offers a direct route to established emergency
    services.
3.  User can start an incident without creating an account.
4.  The interface asks who is reporting and who the patient is, where
    known.
5.  Voice intake asks a short, adaptive set of questions about what
    happened and what the reporter observes.
6.  The user may provide symptoms, known medical history and a callback
    number.
7.  The system transcribes and organizes the information.
8.  The assistant reads back the summary and marks uncertain fields for
    confirmation.
9.  The user confirms or corrects the summary where possible.
10. The server creates a temporary incident ID and secure
    incident-access mechanism.
11. The system displays the incident status and any available
    coordination response.

**Safety rule:** Intake must be interruptible. It must not require a
fixed number of answers or delay a call to emergency services. If the
person cannot speak, a companion or manual route must be available.

### Journey B --- Hospital reviews and accepts an incident

1.  Authorized staff sign in to the hospital workspace.
2.  A new incident appears in the incoming alert queue.
3.  Staff review the information available to their role.
4.  The hospital checks current capability and availability.
5.  An authorized staff member accepts, declines or requests
    clarification.
6.  The decision, actor and timestamp are recorded.
7.  On acceptance, an emergency coordinator can assign preparation tasks
    to responsible teams.
8.  Staff update each task as pending, in progress, blocked or complete.
9.  The dashboard shows preparation progress without pretending that an
    unconfirmed task is complete.
10. Hospital staff confirm arrival and close the incident or continue
    the appropriate workflow.

### Journey C --- Referral or destination change

1.  A hospital identifies that another facility may be required.
2.  An authorized clinician reviews and authorizes the referral
    decision.
3.  The coordination workflow identifies candidate receiving facilities
    using declared capability and availability.
4.  The receiving facility explicitly accepts or declines.
5.  The referring team records the handover information.
6.  Transport is coordinated through authorized services outside the
    prototype unless a formal integration exists.
7.  The receiving facility confirms arrival.
8.  The incident retains a traceable referral and transfer history.

### Journey D --- Cancellation or non-arrival

1.  A patient/reporter can request cancellation or report a destination
    change.
2.  Hospital staff can record a cancellation or decline with a reason
    and appropriate authority.
3.  After acceptance, cancellation must create an auditable event and
    notify affected teams; it must not silently erase the incident.
4.  Lack of GPS movement must never automatically cancel an incident.
5.  If arrival is not confirmed, the system triggers a configurable
    contact and escalation workflow.
6.  The incident is closed only through an authorized status transition.

------------------------------------------------------------------------

## 7. Functional requirements

### 7.1 Patient / reporter interface

  -----------------------------------------------------------------------
  ID                      Requirement             Priority
  ----------------------- ----------------------- -----------------------
  P-01                    Emergency reporting can Must
                          start without account   
                          creation                

  P-02                    Prominent access to     Must
                          existing emergency      
                          services is available   

  P-03                    Voice input and manual  Must
                          fallback are supported  

  P-04                    Reporter and patient    Must
                          are represented         
                          separately              

  P-05                    Incident details and    Must
                          observed symptoms can   
                          be captured             

  P-06                    Known medical history   Should
                          can be captured as      
                          optional reported       
                          information             

  P-07                    AI-generated            Must
                          transcription and       
                          summary are visibly     
                          identified              

  P-08                    User can review and     Must
                          correct captured        
                          information             

  P-09                    Temporary incident ID   Must
                          is generated            
                          server-side             

  P-10                    Secure incident status  Must
                          access is provided      

  P-11                    Location sharing        Must
                          requires clear          
                          permission and has a    
                          visible status          

  P-12                    User can report         Should
                          cancellation or         
                          destination change      

  P-13                    OTP verification may    Should
                          verify a callback       
                          number without blocking 
                          initial emergency       
                          reporting               

  P-14                    Interface supports      Should
                          low-bandwidth and       
                          interrupted-network     
                          states                  
  -----------------------------------------------------------------------

### 7.2 Hospital operations interface

  -----------------------------------------------------------------------
  ID                      Requirement             Priority
  ----------------------- ----------------------- -----------------------
  H-01                    Hospital staff          Must
                          authenticate before     
                          accessing operational   
                          data                    

  H-02                    Hospital and role-based Must
                          access control is       
                          enforced server-side    

  H-03                    Incoming incidents      Must
                          appear in a real-time   
                          or near-real-time queue 

  H-04                    Authorized staff can    Must
                          accept, decline or      
                          request clarification   

  H-05                    Decisions record staff  Must
                          identity, time and      
                          reason where applicable 

  H-06                    Incident information    Must
                          shows its source and    
                          verification status     

  H-07                    Staff can assign        Must
                          preparation tasks to    
                          departments or named    
                          roles                   

  H-08                    Tasks have pending,     Must
                          in-progress, blocked    
                          and completed states    

  H-09                    Task completion         Must
                          requires an authorized  
                          staff action            

  H-10                    Arrival can be          Must
                          confirmed by hospital   
                          staff                   

  H-11                    Hospital can record     Must
                          capacity and capability 
                          updates with timestamps 

  H-12                    Cancellation,           Must
                          destination change and  
                          non-arrival are         
                          auditable               

  H-13                    Staff can record        Should
                          referral and            
                          receiving-facility      
                          acceptance              

  H-14                    Dashboard supports      Should
                          keyboard access and     
                          clear visual status     
                          labels                  
  -----------------------------------------------------------------------

### 7.3 Hospital capability and resource registry

The prototype should support configurable facility capabilities such
as: - Emergency department availability - Bed categories and declared
capacity - ICU / HDU capacity - Specialty coverage and on-duty
availability - Imaging services such as X-ray, CT and ultrasound -
Laboratory services - Blood-bank service availability - Respiratory
support equipment - Pharmacy / medication availability status -
Ambulance and transport arrangements

Every availability value must include a last-updated timestamp and a
responsible source. The prototype must clearly label simulated data. A
stale availability value must not be presented as guaranteed current
capacity.

### 7.4 Preparation and task coordination

Preparation is a coordination workflow, not an AI treatment plan.

A clinician or authorized hospital team determines what is clinically
required. GoldenHours records and routes the resulting operational
tasks, such as: - Bed allocation - Patient reception / stretcher
coordination - Nursing assignment - Respiratory equipment readiness -
Imaging readiness - Laboratory readiness - Pharmacy availability check -
Emergency physician acknowledgement

Each task should have an owner, status, creation time, acknowledgement
time, completion time and optional blocker.

### 7.5 Analytics

The prototype should calculate: - Alert acknowledgement time - Hospital
decision time - Time from acceptance to readiness - Time from incident
creation to arrival confirmation - Registration / administrative
processing time, where supplied - Referral rate - Transfer completion
rate - Non-arrival rate - Cancellation rate - Notification failure
rate - Resource task completion and blockage rates - Incident volume by
time, location and reported category

Reported symptoms, AI-generated summaries and clinician-confirmed
diagnoses must remain separate data categories. Analytics should be
aggregated or de-identified where appropriate.

------------------------------------------------------------------------

## 8. Roles and permissions

  -----------------------------------------------------------------------
  Role                                Core permissions
  ----------------------------------- -----------------------------------
  Patient / reporter                  Create an incident, review own
                                      submitted information, view
                                      permitted incident status, request
                                      cancellation

  Emergency coordinator               Review assigned hospital incidents,
                                      coordinate acceptance workflow,
                                      assign tasks, escalate issues

  Emergency physician                 Review incident information and
                                      record clinician-controlled
                                      assessment or referral decisions

  Nurse / nursing supervisor          View authorized incoming incidents
                                      and update assigned nursing /
                                      preparation tasks

  Bed manager                         Update authorized bed availability
                                      and bed-allocation tasks

  Pharmacy / support staff            Update only relevant assigned
                                      readiness tasks

  Hospital administrator              Manage hospital staff roles,
                                      facility capability settings and
                                      operational reports

  Platform administrator              Manage platform configuration and
                                      verified hospital onboarding;
                                      access to clinical details is not
                                      automatic
  -----------------------------------------------------------------------

Permissions must be enforced by the backend. A user must not gain access
by changing an incident identifier, hospital identifier or URL.

------------------------------------------------------------------------

## 9. Safety, privacy and security requirements

1.  GoldenHours must not delay emergency calls or treatment.
2.  The product must clearly state that it does not provide diagnosis or
    treatment.
3.  AI must not independently diagnose, prescribe, triage conclusively,
    accept a hospital, cancel an incident or mark a resource ready.
4.  Reported information, AI-generated information and clinically
    verified information must be distinct.
5.  Patient location must be shared only with clear permission and
    authorized recipients.
6.  Patient data must be minimized, access-controlled, encrypted in
    transit and protected at rest.
7.  Hospital access must be isolated by organization and role.
8.  Temporary incident access must use high-entropy, expiring, revocable
    credentials and must not expose sequential identifiers as
    authorization.
9.  Important actions must have an audit trail.
10. The platform must rate-limit abuse while preserving a safe path to
    existing emergency services.
11. Alerts require acknowledgement and retry / fallback handling.
12. GPS failure, network failure or lack of movement must not silently
    cancel an emergency.
13. Real patient data must not be used in development or demonstrations
    without an approved legal, privacy and security basis.
14. Future integrations must follow applicable Indian law, ABDM
    requirements where applicable, and formal partner authorization.
15. A clinical safety review and security review are required before any
    live pilot.

------------------------------------------------------------------------

## 10. MVP scope

### Included in the first demonstrable MVP

**Patient side** - No-login emergency incident start - Emergency-service
shortcut - Voice and manual incident intake - Reporter and patient
details - Reported symptoms and optional medical history - Review and
correction of AI transcription / summary - Temporary incident ID -
Simulated location sharing - Incident status and cancellation request

**Hospital side** - Staff login with role-based access - Simulated
hospital registry - Incoming alert queue - Accept / decline /
clarification workflow - Incident detail and source attribution -
Departmental task assignment - Preparation status dashboard - Arrival
confirmation - Cancellation and non-arrival escalation simulation

**Coordination and reporting** - Capability-aware matching against
synthetic hospital data - Timestamped status history - Referral workflow
simulation - Basic operational KPI dashboard - Audit events and
notification-failure simulation

### Deferred until after MVP validation

-   Real 108 / 112 integration
-   Real ambulance dispatch
-   Live hospital production integrations
-   ABDM production interoperability
-   Real-time access to hospital beds and inventory
-   Production patient health records
-   Clinical decision support
-   Automated treatment recommendations
-   Predictive survival or clinical outcome scoring
-   Multi-state operational rollout

------------------------------------------------------------------------

## 11. Success criteria

The prototype is successful when the following can be demonstrated using
repeatable synthetic scenarios:

  -----------------------------------------------------------------------
  Measure                             Prototype acceptance criterion
  ----------------------------------- -----------------------------------
  No-login start                      A patient incident can be started
                                      without account creation

  Voice intake                        Speech can populate supported
                                      fields, with a manual fallback

  Information accuracy                User can inspect and correct the
                                      generated summary before submission

  Incident identity                   Server generates a unique incident
                                      ID

  Hospital isolation                  A hospital cannot access another
                                      hospital's incidents without
                                      authorization

  Acceptance workflow                 Accept, decline and clarification
                                      decisions are recorded with actor
                                      and time

  Preparation tracking                Every task has an owner, status and
                                      timestamp history

  Readiness integrity                 Dashboard never marks an
                                      unconfirmed task complete

  Cancellation integrity              Cancellation and destination
                                      changes create auditable events

  Non-arrival handling                Lack of movement triggers review /
                                      escalation, not automatic
                                      cancellation

  Referral workflow                   Receiving-facility acceptance and
                                      handover can be demonstrated

  Analytics                           KPI values can be reproduced from
                                      event timestamps

  Resilience                          Simulated network or notification
                                      failures are visible and handled

  Privacy                             Synthetic data is used in the
                                      demonstration; access controls are
                                      tested
  -----------------------------------------------------------------------

Clinical outcome improvement cannot be claimed from a software
prototype. Any future impact evaluation needs a hospital-approved study
design and suitable baseline data.

------------------------------------------------------------------------

## 12. Assumptions and open questions

### Current assumptions

-   Initial research and prototype geography is Odisha, with Bhubaneswar
    as a practical starting point.
-   The first version is a web-based demonstration.
-   The first version uses synthetic patient, hospital, staff and
    resource data.
-   The platform complements rather than replaces 112 / 108 and existing
    hospital systems.
-   Hospital acceptance and clinical decisions remain human-controlled.
-   The founder will use Kilo Code inside VS Code as a coding assistant.
-   The technology stack is approved: HTML, CSS, Bootstrap, Jinja2, HTMX, Python + FastAPI, PostgreSQL, SQLAlchemy, Alembic, Pytest and Playwright.

### Approved technology baseline

The project owner approved the following stack on 24 December 2026. This
choice prioritizes a Python-first, server-rendered application and avoids
requiring a separate React frontend.

| Layer | Approved technology | Product role |
|---|---|---|
| Page structure | HTML | Accessible page content and forms |
| Styling | CSS + Bootstrap | Responsive layouts and reusable UI patterns |
| Server-rendered templates | Jinja2 | Render pages and reusable HTML fragments from FastAPI |
| Dynamic interactions | HTMX | Update focused parts of pages through HTTP requests |
| Backend | Python + FastAPI | Application routes, validation, authorization and business rules |
| Database | PostgreSQL | Store incidents, hospitals, staff, tasks and audit history |
| ORM | SQLAlchemy | Python database models and queries |
| Schema migrations | Alembic | Track and apply database schema changes |
| Backend tests | Pytest | Test business logic, APIs and integration behaviour |
| Browser tests | Playwright | Verify reporter and hospital user journeys in a browser |

The application will begin as a modular monolith. FastAPI will render HTML
with Jinja2; Bootstrap and project CSS will provide the visual system; HTMX
will support focused dynamic updates. The backend remains responsible for
all authorization and workflow decisions. Exact dependency versions,
package commands and hosting provider remain to be verified or selected in
`SETUP.md` before installation or implementation.

### Remaining product and discovery questions

1.  **Initial prototype scope:** Should we model one hospital first and
    then add multiple hospitals, or demonstrate a small network of three
    to five synthetic hospitals from the beginning?
2.  **Voice languages:** Should the first demonstration support English
    only, or English plus Hindi and Odia?
3.  **AI execution:** Do you want local open-weight models through
    Ollama as the first option, subject to your computer's hardware, or
    should we compare local and hosted options before choosing?
4.  **Initial user research:** Can you arrange interviews or feedback
    from hospital staff, doctors, nurses or emergency coordinators? If
    not, we will mark workflow assumptions clearly and avoid presenting
    them as validated facts.

------------------------------------------------------------------------

## 13. Product risks and mitigations

  -----------------------------------------------------------------------
  Risk                    Potential impact        Proposed mitigation
  ----------------------- ----------------------- -----------------------
  Incorrect AI            Incorrect handover      Confirmation, source
  transcription           information             labels and manual
                                                  correction

  False or duplicate      Wasted hospital effort  Rate limits, duplicate
  alerts                                          detection and incident
                                                  audit

  Stale capacity data     Inappropriate facility  Timestamped
                          suggestion              availability and
                                                  explicit hospital
                                                  confirmation

  Incorrect hospital      Delay or unsafe         Human acceptance and
  match                   destination assumption  clinical referral
                                                  oversight

  Network outage          Lost or delayed updates Retry, visible offline
                                                  state and independent
                                                  emergency-service
                                                  access

  Unauthorized data       Patient privacy harm    Server-side
  access                                          authorization, tenant
                                                  isolation and audit
                                                  logs

  Staff do not            Coordination failure    Escalation and fallback
  acknowledge alerts                              notification design

  Patient goes elsewhere  Unnecessary resource    Destination-change
                          preparation             reporting and
                                                  non-arrival escalation

  Over-reliance on        Unsafe real-world use   Clear prototype
  prototype                                       labeling and no live
                                                  clinical deployment

  Integration             Delayed rollout         Start standalone; use
  restrictions                                    formal integration
                                                  agreements later
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 14. Product decision summary

GoldenHours will initially be developed as a **simulation-first
emergency pre-arrival coordination and hospital-readiness prototype**.

The MVP will prove one end-to-end workflow:

**Patient / reporter creates incident → information is confirmed →
suitable synthetic hospitals are identified → hospital explicitly
accepts → staff receive preparation tasks → readiness is updated →
arrival or referral is recorded → operational KPIs are calculated.**

The product will prioritize speed, clarity, accountability, privacy and
human clinical oversight.

**No application code should be written until this PRD and the following
design and architecture documents have been reviewed and approved.**
