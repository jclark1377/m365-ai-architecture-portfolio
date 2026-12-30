# Jonathan “Jay” Clark | Enterprise technology and business automation

I design and build systems that help people take the next step in their work. Sometimes that means giving a technician the troubleshooting history behind a ticket. Other times it means giving a CIO enough evidence to make an infrastructure decision.

[Project directory](case-studies/automation-enablement/project-directory.md) · [Technical evidence](evidence/README.md) · [Power Platform examples](power-platform/README.md) · [Portfolio website](https://jclark1377.github.io/)

## Business stories

| Business question | My work | Outcome |
| --- | --- | --- |
| [Can a technician pick up where the employee left off?](#service-desk) | AI and service integration | Verified ticket creation in production |
| [Who owns the next step in a tax request?](#tax-requests) | Workflow design | One shared queue with assignment and status updates |
| [What happens when a flow owner leaves?](#automation-continuity) | Governance | Verified maintenance access across 25 targeted flows |
| [How do we recover financial workflows?](#financial-operations) | Production support | Four workflows restored |
| [How do responders coordinate an incident?](#incident-response) | Security operations | Shared history and routing across five severity levels |
| [How should leadership evaluate virtual desktops?](#virtual-desktops) | Enterprise architecture | A pilot across about 100 endpoints informed the decision |
| [Can we recover files without losing their history?](#document-recovery) | Migration and scripting | Restored metadata on 1,085 items |
| [How do we keep training running during repairs?](#training-labs) | Field operations | A repeatable workstation swap process across 20 labs |
| [How do acquired teams get ready for day one?](#acquisition-integration) | Mergers and acquisitions | Equipment and licensing plans across five acquisitions |

## Service desk

**Warren Averett · Production**

An employee could follow several troubleshooting steps and still need a technician. If the ticket started from a blank form, the employee had to repeat the story and the technician risked repeating the same advice.

I used Copilot Studio to find guidance the employee could access in SharePoint. I kept the final submission under the employee’s control. After review, Power Automate sent the contact details, attempted fixes and summary to ManageEngine ServiceDesk. I matched request IDs so support staff could investigate a failed submission before retrying it.

**How I checked it.** I followed a request through to a real production ticket and verified that the handoff included the troubleshooting context. The technician could start with what the employee had already tried.

[See the escalation flow](case-studies/README.md#help-desk-request-and-escalation-flow)

## Tax requests

**Warren Averett · Production**

The state and local tax team needed to know which requests were urgent, who had taken ownership and whether the requester had heard back. I mapped those handoffs with staff before building the form.

I chose a shared SharePoint record so managers could assign work through Teams, email or SharePoint without creating separate queues. Power Apps captured the issue and urgency. Power Automate protected key fields, synchronized notes and notified people at submission, assignment and completion.

**What changed.** After testing and rollout, managers could prioritize work in one queue. Requesters received updates as ownership and status changed.

[Explore tax intake](power-platform/tax-service-intake/README.md) · [Compare the 53+ field audit form](power-platform/audit-engagement-letter/README.md)

## Automation continuity

**Warren Averett · Access review and remediation**

A flow can run successfully while its original owner is the only person who can repair it. I reviewed owners, connections and dependencies so the support team could see where an absence would put a business process at risk.

I checked 28 flows for service account access. I applied edit rights to 25 flows and verified all 25 changes. I tracked the permissions separately from the connections used when each flow runs.

**Why that distinction matters.** An editor can repair a flow. The flow can still depend on a departing employee’s credentials. I treat connection ownership as a separate support check.

[Review the ownership controls](power-platform/platform-ownership.md)

## Financial operations

**Warren Averett · Production recovery**

When a financial data workflow fails, the accounting team needs to distinguish a broken process from an individual account that needs review. I traced the TAS Datapack process from QuickBooks exports through account matching and data entry.

**What changed.** I restored four Power Automate workflows, including exception logging. Staff could identify unmatched accounts and focus their review on those records. The important design decision was to preserve enough information for a person to resolve an exception.

## Incident response

**Warren Averett · Workflow delivery**

Responders needed to see who acknowledged an incident and where the next escalation belonged. I worked with the security team on nine Power Automate flows covering acknowledgment, assignment, escalation and updates.

I used Teams for time-sensitive alerts across five severity levels and restricted SharePoint lists for incident records and activity history. Duplicate checks helped keep repeat reports from generating parallel work.

**What changed.** Responders could follow an incident from assignment through its status history without reconstructing the sequence from separate messages.

## Virtual desktops

**Missile Defense Agency · Pilot and investment decision**

Leadership needed to weigh cost against how well a virtual desktop would work for employees. A pricing comparison alone could not answer the usability question.

I coordinated a pilot across approximately 100 endpoints, gathered user feedback and presented cost and usability trade-offs to the CIO. The agency selected Azure Virtual Desktop.

**My contribution.** I organized the pilot and turned observations into a decision leadership could act on. The pilot count describes the evaluation scope.

[Explore the agency architecture work](case-studies/README.md#missile-defense-agency-dod)

## Document recovery

**The Cyber Consultants · SharePoint migration and recovery**

A copied document can appear in the right folder and still have the wrong author or modification date. I compared source and destination inventories and built PnP PowerShell scripts to resume batches and isolate exceptions without repeating completed work.

**What I verified.** I restored authorship and timestamp metadata for 1,085 items. In a separate analysis of 5,090 documents, I identified 1,495 candidate dates. I kept those suggestions offline for review and made no SharePoint changes during that analysis.

[Explore migration and reconciliation](case-studies/property-portfolio-dms/README.md)

## Training labs

**SAIC · Field operations**

A failed workstation could interrupt a scheduled flight simulation. Across 20 labs, waiting for each repair put training at risk, especially where connectivity was limited.

I standardized workstation images with Microsoft Deployment Toolkit and PowerShell, prepared spare units and trained staff on the swap procedure. Power BI brought outages and equipment availability together so supervisors could see which schedules were at risk.

**What changed.** Staff could swap in a prepared workstation and resume training while the original unit was being repaired.

[Explore deployment methods](case-studies/README.md#saic)

## Acquisition integration

**Avenu Insights and Lockheed Martin · Transition planning and delivery**

An acquisition creates a practical question for each incoming employee. Will the equipment, software and access they need be ready on the day they move?

At Avenu, I standardized the IT assessment across five acquisitions. I compared device inventories, warranties and licenses to identify what could be reused and what required purchasing. I coordinated staging and delivery with vendors and contractors.

At Lockheed Martin, I worked with support and security teams on Microsoft 365 integration planning for about 2,000 users. We identified access gaps and agreed on cutover and rollback criteria before moving employees.

**What changed.** The teams had a common basis for purchase decisions and a way to identify issues that should delay a transition.

[See equipment staging and handoff](case-studies/ma-it-integration/README.md)

[Back to business stories](#business-stories)

## Proposed architecture

[Invoice automation for a legacy accounting system](case-studies/invoice-automation/README.md) — A design for using Power Automate Desktop on an Azure VM to enter approved invoices. Includes duplicate checks, recovery after an uncertain submission, and pilot acceptance tests.

## Explore my capabilities

| Area | What to review |
| --- | --- |
| **Power Apps, Power Automate, Dataverse, SharePoint** | [Applications and integration](power-platform/README.md) · [Power Fx](power-platform/power-fx-examples.md) · [Flow integration](power-platform/flow-integration.md) |
| **Process improvement, automation strategy and business value** | [Delivery lifecycle and flagship projects](case-studies/automation-enablement/production-impact.md) · [Power BI example and DAX](case-studies/automation-enablement/power-bi-build-guide.md) |
| **Power Platform governance and citizen development** | [Platform ownership](power-platform/platform-ownership.md) · [ALM and operations](power-platform/alm-and-operations.md) · [Testing](power-platform/testing-and-troubleshooting.md) |
| **Copilot Studio and applied AI** | [Production support integration](case-studies/README.md#help-desk-request-and-escalation-flow) · [AI evaluation practices](copilot-ai/README.md) · [MCP reference design](mcp/tcc-core-mcp/README.md) |
| **Microsoft 365, infrastructure and enterprise architecture** | [Career case studies](case-studies/README.md) · [Architecture](architecture/README.md) · [DMS case study](case-studies/property-portfolio-dms/README.md) |
| **M&A IT strategy, endpoint modernization and equipment logistics** | [Acquisition integration and equipment move planning](case-studies/ma-it-integration/README.md) |
| **Project evidence and technical depth** | [Evidence register](evidence/claim-register.md) · [Runnable sample verification](evidence/verification-guide.md) · [79 workstreams across nine capability areas](case-studies/automation-enablement/project-directory.md) |

**Microsoft certifications:** [Agentic AI Business Solutions Architect Expert (AB-100)](https://learn.microsoft.com/en-us/users/jonathanclark-3652/credentials/certification/agentic-ai-business-solutions-architect?tab=credentials-tab) · [Azure AI Apps and Agents Developer Associate (AI-103)](https://learn.microsoft.com/en-us/users/jonathanclark-3652/credentials/certification/azure-ai-apps-and-agents-developer-associate?tab=credentials-tab)

The public dashboard uses synthetic data to demonstrate measurement, not employer savings. Production results, pilots, proposed designs and personal contributions are labeled in each case study. Confidential source code, records and system details are excluded.

<details>
<summary><strong>Explore the in-depth architecture, technical evidence and additional experience</strong></summary>

<p align="center">
  <img src="assets/portfolio-banner.svg" alt="Jonathan Jay Clark — Microsoft 365, Power Platform and Applied AI. Architecture into delivery." width="100%" />
</p>

<p align="center">
  <strong><a href="evidence/README.md">PROJECT EVIDENCE</a> &nbsp; / &nbsp; <a href="power-platform/README.md">POWER PLATFORM</a> &nbsp; / &nbsp; <a href="case-studies/README.md">CASE STUDIES</a></strong>
</p>

# Business Automation & Enablement | Power Platform | Applied AI

I’m **Jonathan “Jay” Clark**. I partner with business leaders, frontline employees, IT and Security to uncover operational inefficiencies and deliver secure, scalable automation. My work spans business discovery, value assessment, architecture, hands-on development, testing, pilot feedback, production rollout, adoption, and continuous improvement using Microsoft Power Platform, Microsoft 365, Azure AI and scoped CRM workflows.

**21+ years in enterprise IT** · **The Cyber Consultants** · **Open to platform leadership and solutions architecture opportunities**

---

## Automation & enablement

![Power Platform](https://img.shields.io/badge/Power%20Platform-742774?style=flat-square) ![Copilot Studio](https://img.shields.io/badge/Copilot%20Studio-0078D4?style=flat-square) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&labelColor=333333) ![SharePoint](https://img.shields.io/badge/SharePoint-008272?style=flat-square) ![Azure AI](https://img.shields.io/badge/Azure%20AI-0078D4?style=flat-square)


**[Business process improvement and automation →](case-studies/automation-enablement/README.md)**

A portfolio of hands-on workflow discovery, Power Apps and Power Automate delivery, secure Copilot Studio escalation, maker governance, operational readiness, and outcome measurement.

**[From discovery to production — flagship case studies](case-studies/automation-enablement/production-impact.md)** · **[79 workstreams in 9 capability areas](case-studies/automation-enablement/project-directory.md)** · **[Illustrative business impact dashboard](case-studies/automation-enablement/README.md#featured-dashboard-automation-business-impact)**

| Confirmed production and scoped results | What they demonstrate |
| --- | --- |
| 🟢 Live — specialist request queue | Structured intake, assignment and lifecycle updates; core workflow owner-confirmed live. |
| 🟢 Live — Copilot support | Production ticket escalation verified. |
| 🟢 Live — original engagement-letter form | Conditional application modernization; later enhancements tracked separately. |
| 25 verified edit-access additions in a 28-flow review | Supportability and governance, distinct from the approximately 162-flow estate size. |
| 1,305-file migration pilot | Bounded validation; broader source inventory is not completed volume. |

The project directory distinguishes live, built, delivered, contributed, design, pilot, and verification-pending work. It does not imply 79 unique production deployments.

## Explore the work

<table>
<tr>
<td width="50%" valign="top">

### 01 / SharePoint DMS
**Architecture · PowerShell · Reconciliation**

Multi-site document management, destination readiness, migration planning, and scoped validation.

**Evidence:** A recorded 1,305-file pilot, documented exceptions, and runnable synthetic samples. Broader rollout remains in progress.

[Explore case study →](case-studies/property-portfolio-dms/README.md) · [Run the samples](evidence/verification-guide.md)

</td>
<td width="50%" valign="top">

### 02 / Power Platform governance
**Ownership · Solutions · Operations**

Centralized automation ownership, recovery of flows belonging to departed owners, and maintainable connection references.

**Evidence:** Approximately 162 flows reviewed as an estate; service-account edit access verified on 25 targeted workflows. Scope and limits are documented in the project account.

[Explore governance →](power-platform/platform-ownership.md) · [Claim PP-001](evidence/claim-register.md)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 03 / Business applications
**Power Apps · SharePoint · Power Automate**

Engagement-letter modernization, employee recognition, and tax-service intake with typed data and workflow integration.

**Evidence:** Reviewed control behavior, generalized formulas, and troubleshooting. Acceptance status is documented per application.

[Explore applications →](power-platform/README.md) · [View Power Fx](power-platform/power-fx-examples.md)

</td>
<td width="50%" valign="top">

### 04 / AI & knowledge systems
**Copilot Studio · RAG · MCP**

Grounded support, controlled escalation, and proposed boundaries between AI reasoning, enterprise knowledge, and tool execution.

**Evidence:** Production help-desk ticket creation verified; separately labeled evaluation patterns and proposed MCP architecture.

[Explore AI patterns →](copilot-ai/README.md) · [View MCP design](mcp/tcc-core-mcp/README.md)

</td>
</tr>
</table>

## Architecture diagrams

- [Tablet, desktop, and flight-simulator deployment](case-studies/README.md#endpoint-deployment-flow)
- [Migration validation and cutover](case-studies/README.md#migration-validation-and-cutover)
- [Help Desk escalation](case-studies/README.md#help-desk-request-and-escalation-flow)
- [Departmental request workflow](case-studies/README.md#departmental-request-workflow)
- [Departmental AI access and action boundaries](case-studies/README.md#departmental-ai-access-and-action-boundaries)
- [PDF and OCR retrieval](#document-retrieval-and-answer-flow)

## Follow the evidence

**[Open the Project Evidence Portfolio →](evidence/README.md)**

A short path from a professional claim to its supporting material:

**Claim → Architecture → Implementation → Verification → Results & limits**

| Start with | What you can inspect |
| --- | --- |
| [Evidence register](evidence/claim-register.md) | Seven stable IDs connecting contributions to artifacts and acceptance status |
| [Offline verification](evidence/verification-guide.md) | Synthetic tests for mapping, readiness, reconciliation, and rejected inputs |
| [DMS results](case-studies/property-portfolio-dms/outcomes.md) | Pilot metrics, unresolved historical identities, and measurement boundaries |
| [Application testing](power-platform/testing-and-troubleshooting.md) | Failure scenarios, troubleshooting, and open acceptance work |

## Engineering focus

| Microsoft 365 | Power Platform | Applied AI | Delivery |
| --- | --- | --- | --- |
| SharePoint information architecture | Power Apps & Power Fx | Copilot Studio | PowerShell & PnP |
| Identity & access boundaries | Power Automate | Grounded knowledge & RAG | Microsoft Graph & APIs |
| Governance & document lifecycle | Solutions & connection references | Controlled tool integration | Migration & reconciliation |
| Operational ownership | Release & support practices | Evaluation patterns | Runbooks & recovery |

[Architecture decisions](architecture/README.md) · [Governance principles](governance/README.md) · [Career case studies](case-studies/README.md) · [GitHub profile](https://github.com/jclark1377)


## Microsoft AI certifications

- [Microsoft Certified: Agentic AI Business Solutions Architect Expert](https://learn.microsoft.com/api/credentials/share/en-us/JonathanClark-3652/CA6785E8D86C3C9B?sharingId=41029AD201067C66) — AB-100; earned October 2026.
- [Microsoft Certified: Azure AI Apps and Agents Developer Associate](https://learn.microsoft.com/api/credentials/share/en-us/JonathanClark-3652/657991F755E41849?sharingId=41029AD201067C66) — AI-103; earned October 2026.

The links open Microsoft Learn credential verification pages.

## Foundry, document intelligence, and sales knowledge

**Architecture design:** Sales document intelligence using Microsoft Foundry, Azure OpenAI, Azure AI Document Intelligence, Content Understanding, Azure AI Search, SharePoint, and Copilot Studio. Production deployment and business results are not claimed for this design.

The purpose is to turn approved proposals, client materials, PDFs, scanned documents, and images into searchable knowledge with grounded answers and source references.

| Component | Design responsibility |
| --- | --- |
| SharePoint | Approved content, document versions, ownership, and source permissions |
| Azure AI Document Intelligence | OCR and text/layout extraction from PDFs, scans, and images |
| Content Understanding | Structured extraction from document and image inputs |
| Azure AI Search | Text and vector retrieval with source metadata and access filtering |
| Azure OpenAI / Microsoft Foundry | Grounded answers, model selection, evaluation, and monitoring |
| Copilot Studio / Power Automate | User experience, approval routing, and controlled workflow actions |
| Entra ID | Authentication, RBAC, and least-privilege access |

### PDF, OCR, and image RAG approach

1. Admit approved documents and retain source identity, version, classification, and access metadata.
2. Extract native PDF text where available; use OCR for scanned pages and image text.
3. Review extraction quality, tables, reading order, and low-confidence fields.
4. Chunk content with document/page references, generate embeddings, and index text, vectors, and source metadata.
5. Enforce document access during retrieval and generate answers with citations. Abstain when evidence is insufficient.
6. Reprocess changed documents and remove withdrawn content; propagate permission changes.

OCR-based text retrieval and true image RAG require different evaluation. Image RAG additionally needs visual representations and a model capable of interpreting retrieved images. Authentication alone does not enforce source-document permissions in a custom search index.

### Document retrieval and answer flow

Proposed design for PDF and OCR text retrieval. Visual image retrieval requires separate image representations and evaluation. Source permissions must be enforced during retrieval.

```mermaid
flowchart TD
 S["Approved SharePoint PDFs and images"] --> E["Native text extraction or OCR"]
 E --> Q{"Extraction quality accepted?"}
 Q -->|No| H["Human review or reprocess"]
 H --> E
 Q -->|Yes| I["Chunks, embeddings, and source access metadata"]
 I --> Search["Azure AI Search"]
 U["Authenticated user query"] --> A["Enforce source-document permissions"]
 A --> Search
 Search --> M["Azure OpenAI grounded generation"]
 M --> C{"Supporting evidence sufficient?"}
 C -->|Yes| R["Answer with source citations"]
 C -->|No| N["Abstain or escalate"]
```

### Sales use cases

- Retrieve approved proposal language and supporting references.
- Compare service or product information across approved documents.
- Extract fields from scanned materials for human review.
- Answer questions about PDF text, tables, and images with source traceability.
- Draft reusable internal knowledge and proposal content for owner approval.

## Responsible AI architecture

The design combines approved knowledge grounding, Entra ID/RBAC, least privilege, human oversight, content safety, evaluation, monitoring, auditability, and data protection.

| Risk | Proposed control | Validation before release |
| --- | --- | --- |
| Unsupported answers | Grounding, citations, and abstention | Known-answer and insufficient-evidence cases |
| Unauthorized data exposure | Access-aware retrieval and permission synchronization | Cross-user access and revoked-permission tests |
| Prompt injection | Treat retrieved documents as untrusted input; constrain tool execution | Malicious-document and tool-boundary tests |
| OCR errors | Confidence review and original-page references | Scans, tables, and reading-order checks |
| Unsafe agent actions | Human approval for consequential or external actions | Approval-bypass and denied-action cases |
| Sensitive logging | Restricted logs and approved retention | Log-content and access review |
| Model/prompt regression | Versioned evaluation and release gates | Repeat a fixed evaluation set before promotion |

Before production, record extraction quality, retrieval relevance, citation accuracy, permission enforcement, prompt-injection resistance, latency, cost, and recovery results. Content safety complements authorization and human oversight. Public examples exclude client records, employer-owned code, credentials, and tenant identifiers.

<details>
<summary><strong>How to read this portfolio</strong></summary>

Public material includes reported professional experience, reviewed implementation details, historical aggregate results, synthetic code samples, and proposed reference designs. These categories are identified in the evidence register.

The DMS pilot’s 1,305 files are distinct from the approximately 115,000-file / 347 GB broader source estate. Its path reconciliation does not establish full historical identity, version, permission, or byte-level verification. TCC Core MCP remains a proposed reference design. Application acceptance is not inferred from a diagram or formula example.

Employer-owned source, customer records, credentials, tenant identifiers, and private endpoints are excluded. [Publication standard](evidence/artifact-template.md).

</details>

---

**Jonathan “Jay” Clark** · Microsoft 365 / Power Platform / Enterprise AI & Solutions Architecture


</details>
