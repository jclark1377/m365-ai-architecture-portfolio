# From discovery to production — business automation and enablement

[Portfolio home](../../README.md) · [Automation & enablement](README.md) · [79-workstream project directory](project-directory.md) · [Business impact dashboard](README.md#featured-dashboard-automation-business-impact)

**Business Automation & Enablement · Power Platform Solutions Architecture · Applied AI · Enterprise Architecture**

I work directly with business owners and frontline employees to identify manual work, unnecessary handoffs and operational risks, then collaborate with IT and Security to determine which improvements are worth delivering. The objective is a measurable operational improvement, not technology for its own sake.

**Production status, December 2026:** I confirmed that the core solutions selected below went live following testing, pilots and adjustments. My role differed among projects: some were personally built, some were operational contributions, and others were design or pilot work. Earlier development notes are retained as historical evidence; individual enhancements and scoped results remain distinct. All examples are sanitized and do not expose internal source code, data, credentials, or restricted environments.

## My delivery methodology

I use a TOGAF-informed business-to-technology approach, not a claim of TOGAF certification. I keep accountable business owners, requirements, security review, release approval and support ownership connected throughout delivery.

```mermaid
flowchart TD
 A["Business discovery"] --> B["Process mapping"]
 B --> C["Business value assessment"]
 C --> D["Prioritization and roadmap"]
 D --> E["Solution architecture"]
 E --> F["Development"]
 F --> G["Testing and validation"]
 G --> H["User pilot"]
 H --> I["Feedback and adjustments"]
 I --> J["Production deployment"]
 J --> K["Training and adoption"]
 K --> L["Power BI impact reporting"]
 L --> M["Continuous improvement"]
 M --> B
 S["Business owner, IT and security collaboration"] -.-> C
 S -.-> E
 S -.-> G
 S -.-> J
 S -.-> L
```

**Decision gates:** understand the current state; validate value, feasibility, dependencies and risk; select appropriate process or technology; secure access and data; verify test and pilot outcomes; obtain release approval and plan recovery; monitor service health, adoption and measurable impact. These gates describe my delivery approach. Individual project records indicate which steps were documented.

## 1. Departmental service request and assignment management

**🟢 Live — Production (owner-confirmed core workflow)** · Power Apps, SharePoint, Power Automate, Teams

| Stage | Implementation and business context |
| --- | --- |
| Executive summary / problem / existing process | A specialist team needed a reliable queue to eliminate fragmented intake and clarify ownership, urgency, and customer communication. Manual status checks and repeated follow-up made request coordination harder. |
| Discovery, requirements & value | Mapped submission, assignment and completion with process owners. Defined required information, multi-select issue categories, urgency, owner and recipient states. Prioritized intake visibility and dependable notifications. |
| Architecture, stack & personal responsibilities | I built the intake/queue pattern using Power Apps, SharePoint and Power Automate, separating creation, assignment and completion transitions with structured records and Teams/email alerts. |
| Development, testing, pilot & feedback | Tested field visibility, category formatting, optional recipients and transition logic. Historical test runs exposed invalid references and missing recipients; corrected routing and adjusted the solution with staff feedback. Specific field-protection release details are not independently established. |
| Production, controls & adoption | Core workflow reported live after testing and adjustments. Users and managers can see assigned work and receive lifecycle updates. Authorization, data validation, duplicate handling, support ownership and user guidance remain important controls. |
| Impact, monitoring & continuous improvement | Clear ownership and structured updates reduce the need to chase status. Compare time to first assignment, follow-up inquiries per 100 requests, completion time, exception rate, and usage before/after; no actual savings figures are asserted. |

```mermaid
flowchart LR
 U["Requester"] --> F["Power Apps intake"] --> Q["Structured queue"]
 Q --> A["Assignment and notification"]
 A --> W["Specialist processing"] --> C["Completion and update"]
 Q --> M["Manager visibility"]
 M --> R["Measure and improve"]
```

[Technical case study](../../power-platform/tax-service-intake/README.md)

### Related business applications

- **Audit engagement letters — 🟢 Live (original form):** replaced legacy InfoPath with a conditional Power Apps form with 53+ fields, validation and workflow notifications. Later enhancements were prepared for acceptance testing; base production and enhancement acceptance are distinct.
- **Prospect tracking:** corrected status notification mappings to reduce unnecessary repeats.
- **Recognition and idea intake:** centralized submissions, approvals and communications; presentation adjustments tested separately.
- **Third-party and assistance reviews:** mapped intake, decision paths, accountable roles and alerts.
- **Finance workflow recovery:** restored four flows through diagnosis of triggers, connections and mapping defects.
- **Power Pages:** developed a customer-facing site; specific publishing status is not represented as independently verified.

## 2. Production Copilot support and intelligent knowledge workflows

**🟢 Live — Production (ticket creation verified)** · Copilot Studio, approved SharePoint knowledge, Power Automate, service-desk integration

| Stage | Implementation and business context |
| --- | --- |
| Executive summary / problem / existing process | Employees often need support guidance, then repeat issue details when escalation is necessary. A unified experience can make the handoff more useful to support staff. |
| Discovery, requirements & value | Reviewed repeat requests and grounded guidance needs. Prioritized approved sources, explicit user confirmation, human escalation, and useful technician context over unsupported automation. |
| Architecture, stack & personal responsibilities | I designed and deployed a Copilot Studio assistant with approved SharePoint knowledge. Power Automate integrated confirmed escalation details into the enterprise service desk. |
| Development, testing, pilot & feedback | Iterated guidance and response behavior, tested common support requests and escalation, and verified a production ticket was created. Added failure/retry and duplicate-control work to support operational handoffs. |
| Production, controls & adoption | A production ticket test confirmed the action path. Access-aware content, source ownership, human confirmation, action validation and restricted operational logging are central to the delivery method. Training and support documentation clarify when to escalate. |
| Impact, monitoring & continuous improvement | Employees can escalate with context rather than retyping. Monitor escalation success, answers supported by approved sources, retries, duplicate events and feedback. Measure deflection separately; no quantified time savings claimed. |

```mermaid
flowchart TD
 U["Authenticated user"] --> C["Copilot Studio"]
 C --> K["Approved knowledge"]
 K --> R{"Guidance sufficient?"}
 R -->|Yes| A["Answer and reference"]
 R -->|No| H["Confirm escalation details"]
 H --> F["Power Automate action"]
 F --> T["Service desk record"]
 F --> E["Log exception and review before retry"]
 T --> M["Operational monitoring"]
```

**Related AI work:** permission-aware support retrieval, visual guidance with relevant images, approved-source search, departmental knowledge assistant contributions, tax research and prior-period analysis designs, and MCP-enabled retrieval architecture. Document retrieval and proposed AI designs are distinct from validated production systems. [AI patterns](../../copilot-ai/README.md) · [MCP reference architecture](../../mcp/tcc-core-mcp/README.md)

## 3. Automation governance and citizen development

**Delivered — scoped governance review** · Power Platform, SharePoint, service accounts, solutions and connection references

| Stage | Implementation and business context |
| --- | --- |
| Executive summary / problem / existing process | Business-critical automation can depend on an individual owner or connection, creating continuity risks. Maker enablement requires a way to build safely without slowing down useful improvements. |
| Discovery, requirements & value | Inventoried the estate and identified ownership, connector and information dependencies. Reviewed responsibilities and prioritized the highest operational risks with relevant teams. |
| Architecture, stack & personal responsibilities | Reviewed approximately 162 flows as an estate. Scoped 28 workflows for service-account edit access; added and verified access on 25, confirmed two already had access, and held one for review. Worked on environment, DLP, Dataverse access, ALM, release and logging considerations with Security and IT. |
| Development, testing, pilot & feedback | Validated scoped edit access, documented exceptions, and retained connection identity as a separate control. Reviewed dependencies before making changes. |
| Production, controls & adoption | Verified access changes in the scoped review; this does not establish transfer of all 162 flow owners or connections. Standardized guidance, support responsibilities, approvals and controlled maker practices are part of my approach. |
| Impact, monitoring & continuous improvement | More supportable ownership reduces single-person dependency. Track access-review exceptions, orphaned ownership risk, failed runs, environment growth, policy compliance, licensing and maker adoption where data are available. |

```mermaid
flowchart LR
 I["Maker intake"] --> V["Business owner and value review"]
 V --> R["Risk, data and connector review"]
 R --> E["Appropriate environment"]
 E --> B["Build and test"]
 B --> G["Governed release"]
 G --> S["Support owner and monitoring"]
 S --> L["Lifecycle review"]
 L --> V
```

[Governance evidence](../../power-platform/platform-ownership.md). Site ownership attestation covered approximately 796 SharePoint sites; this is a separate estate measure. No unsupported release, cost, or compliance percentage is claimed.

## 4. Field operations and equipment availability

**Delivered — operational readiness and deployment** · Imaging, inventory, scripting, technician training

| Stage | Implementation and business context |
| --- | --- |
| Executive summary / problem / existing process | Distributed teams need devices to remain available for scheduled operations. Waiting for the original unit to be repaired can create avoidable interruption. |
| Discovery, requirements & value | Identify failure patterns, replacement logistics, standard configurations and technician support requirements. Prioritize restoration time, readiness and available replacement assets. |
| Architecture, stack & personal responsibilities | I coordinated standardized device images, repeatable staging, inventory tracking and replacement procedures using endpoint deployment tools, scripting and structured records. |
| Development, testing, pilot & feedback | Validate compatible images and device readiness with technicians; refine deployment and record exceptions. Track asset identifiers and handoff responsibilities. |
| Production, controls & adoption | Operational equipment-readiness work was delivered. Staff learned to use prepared replacements while repairs continued; specific Power Apps, Power BI and desktop RPA claims for earlier field roles require separate verification. |
| Impact, monitoring & continuous improvement | Restoring the user's ability to work is distinct from repairing the original unit. Compare time to restore, ready-spare availability, inventory accuracy, repeat failures and deployment lead time. No unsupported downtime percentage is claimed. |

```mermaid
flowchart LR
 F["Equipment issue"] --> T["Technician triage"]
 T --> P["Prepared replacement"]
 P --> U["Restore user service"]
 T --> R["Repair original unit"]
 R --> V["Validate and return to inventory"]
 U --> M["Readiness and interruption reporting"]
```

This is a generic field/retail operations pattern inspired by operational experience. No restricted government details or equipment-specific implementation is published.

## 5. Consulting and customer operations

**Built / Delivered / Pilot — scope varies by workstream** · Power Platform, Dynamics 365 CRM workflows, voice agents, document processing, SharePoint, PowerShell

| Stage | Implementation and business context |
| --- | --- |
| Executive summary / problem / existing process | Small businesses and professional-service teams need reliable customer intake, follow-up, document routing and searchable records. Manual transcription, duplicate entry and missing metadata can delay service. |
| Discovery, requirements & value | Map customer journey, request categories, follow-up, human review, document classification, retention and access requirements. Prioritize opportunities by volume, effort, feasibility and risk. |
| Architecture, stack & personal responsibilities | Built and evaluated customer intake and CRM follow-up workflows, voice-agent/speech-to-text intake, document automation, and SharePoint migration and access-mapping routines. Dynamics 365 CRM involvement is scoped to described workflows, not a full implementation of Dynamics Customer Service or Contact Center modules. |
| Development, testing, pilot & feedback | Validated bounded migration paths and outcomes using resumable processing, mapping and reconciliation. The 1,305-file pilot is distinct from the approximately 115,000-file source estate. Offline date classification reviewed 5,090 records and identified 1,495 high-confidence date candidates for review. |
| Production, controls & adoption | Operational transfer/reconciliation work and described configurations are distinct from design and pilot activities; classification flow remained a disabled pilot pending review. Maintain source access, metadata integrity, review steps, rollback and exception escalation. |
| Impact, monitoring & continuous improvement | Reduce unnecessary data re-entry, improve ownership and support searchable information. Measure routing time, completion, quality, exceptions, adoption and estimated capacity using comparable records. No full migration or production metadata-change claim follows from the offline review. |

```mermaid
flowchart LR
 C["Customer request"] --> V["Voice or digital intake"]
 V --> R["Structured CRM record"]
 R --> H["Human review and scheduling"]
 H --> A["Approved workflow actions"]
 A --> U["Customer update"]
 A --> M["Track status and exceptions"]
```

[DMS pilot and evidence](../property-portfolio-dms/README.md) · [79-workstream directory](project-directory.md)

## Outcome measurement and executive reporting

My [business impact dashboard](README.md#featured-dashboard-automation-business-impact) is a **synthetic demonstration** of how I would communicate capacity, quality, adoption and priorities to managers. Use actual, comparable workflow data and business-owner-approved baselines for production impact.

| KPI | Calculation and interpretation |
| --- | --- |
| Monthly hours saved | (Baseline active minutes − current active minutes) × comparable monthly volume ÷ 60 |
| Annual modeled productivity value | Validated monthly hours returned × 12 × Finance-approved loaded labor rate; not realized budget savings |
| Cycle time improvement | (Previous elapsed time − current elapsed time) ÷ previous time × 100; use comparable cohorts |
| Error reduction | (Previous error rate − current error rate) ÷ previous error rate × 100; document volume and definition |
| Adoption rate | Active eligible users ÷ eligible users × 100, or automated eligible requests ÷ eligible requests; identify denominator |
| Automation success rate | Successful eligible runs ÷ total eligible runs × 100; separate retries and duplicate runs |

Use reporting to identify bottlenecks, diagnose reasons, prioritize changes, and repeat measurement. Power BI and workflow logs support the story; the data and control boundaries determine whether improvements are defensible.

**Explore all [79 workstreams](project-directory.md), grouped into nine capability areas.**
