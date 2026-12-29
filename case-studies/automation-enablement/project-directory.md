# Project directory — 79 workstreams

[Portfolio home](../../README.md) · [Automation & enablement](README.md) · [Flagship production-impact case studies](production-impact.md)

This directory organizes related workstreams across nine capability areas. Several entries are parts of a larger solution, not 79 separate deployments. Status describes **my contribution**. In December 2026 I confirmed core production solutions had proceeded from testing and pilot work to operational use; individual enhancements, design and pilot work remain separately identified. Green denotes confirmed production; Delivered means operational work performed; Built means an implementation is described; Contributed indicates shared responsibility; Design, Pilot and Verification pending limit what can be claimed. No employer/client names, internal identifiers, proprietary source, or government-system details are published here.

| Capability area | Workstreams |
|---|---:|
| Enterprise automation and governance | 28 |
| Consulting and AI solutions | 12 |
| Enterprise architecture and modernization | 13 |
| M&A and enterprise integration | 4 |
| Field operations and equipment automation | 8 |
| Transportation and transit operations | 4 |
| Acquisition discovery and integration | 4 |
| Healthcare and clinical operations | 4 |
| Desktop support automation | 2 |
| **Total** | **79** |

## Enterprise automation and governance

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 1 | Specialist service request queue | 🟢 Live — Production (owner-confirmed) | Designed and built structured intake, assignment and event-based alerts; owner reports core workflow live following testing. |
| 2 | Help desk Copilot | 🟢 Live — Production (ticket verified) | Built approved-knowledge assistance with user-confirmed service-desk escalation; verified production ticket creation. |
| 3 | Ticket retry controls | Built | Designed and built correlation and exception handling to help support staff investigate and safely retry failed handoffs. |
| 4 | Incident coordination | Built | Built case and activity tracking with status-driven notification controls; checked workflow behavior and duplication. |
| 5 | Engagement letter modernization | 🟢 Live — Production (base form); enhancements separate | Modernized a legacy form into a conditional Power Apps application with 53+ fields; original form live, later enhancements tested separately. |
| 6 | Prospect tracking | Built | Corrected notification mapping and triggers to give staff timely prospect-status visibility. |
| 7 | Recognition and approval automation | Built; publication reported; later changes under review | Built nomination intake, approval and Teams publication; presentation changes tested separately. |
| 8 | Employee idea intake | Built | Built a shared intake and notification mechanism for automation proposals. |
| 9 | Third-party review workflow | Contributed | Contributed to shared records, approval steps, notification and accountability. |
| 10 | Assistance request forms | Contributed | Contributed to intake and routing improvements; preserved user context. |
| 11 | Customer-facing Power Pages | Built | Developed an external-facing site to provide customers an accessible entry point. |
| 12 | Finance workflow recovery | Built | Restored four finance workflows by diagnosing triggers, connections and field mappings. |
| 13 | Automation performance reporting | Built | Used Power BI and Power Query to analyze processing, exceptions and opportunities with managers; no numerical savings asserted. |
| 14 | Business process discovery | Delivered | Mapped manual steps and decision handoffs to identify suitable automation opportunities. |
| 15 | Flow ownership audit | Delivered | Reviewed 28 targeted flows; added and verified edit access on 25, two already had access, one held for review. |
| 16 | Automation dependency inventory | Delivered | Mapped automation, application, connector and information dependencies to assess ownership-change risk. |
| 17 | Citizen development governance | Contributed | Contributed to maker enablement, data access, connector boundaries and security review. |
| 18 | Platform release management | Contributed | Contributed to environment separation, solutions, connection references, release checks and recovery planning. |
| 19 | Site ownership attestation | Built | Automated site governance discovery and prioritized owner-review exceptions across approximately 796 sites. |
| 20 | Accountable owner lookup | Design | Designed an assistant to locate responsible owners and route unresolved cases for review. |
| 21 | Departmental knowledge assistants | Contributed | Contributed to approved-source search and departmental knowledge needs, including MCP concepts. |
| 22 | Expert directory | Built | Prepared searchable expert profiles to help staff locate appropriate expertise. |
| 23 | Tax research assistant | Design | Designed source-grounded research guidance with traceability and reviewer validation. |
| 24 | Prior-period analysis assistant | Design | Designed an AI-assisted document-analysis workflow with human review. |
| 25 | Retention and document review | Pilot | Evaluated information lifecycle controls and document review automation in a pilot. |
| 26 | Document recoverability | Delivered | Supported a bounded enterprise recovery of 12,302 of 13,558 items and documented exceptions. |
| 27 | Annual reporting consolidation | Delivered | Consolidated 1,378 reporting files; no copy failures recorded in that run. |
| 28 | Operational reporting remediation | Built | Resolved query dependency issues affecting operational reporting. |

## Consulting and AI solutions

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 29 | Transportation voice intake | Built | Configured voice-agent intake and speech-to-text for scheduling and dispatch notes; no specific Dynamics contact-center module claimed. |
| 30 | Small-business CRM follow-up | Built | Used Dynamics 365 CRM and Power Automate in a bounded customer-inquiry/follow-up workflow; no broader module implementation claimed. |
| 31 | CRM communication workflow | Contributed | Configured and evaluated GoHighLevel customer-outreach workflows. |
| 32 | Permission-aware retrieval | Built | Built a support retrieval pattern that filters source documents based on user access. |
| 33 | Visual support guidance | Built | Built a multimodal guidance pattern pairing appropriate instructions with images and human escalation. |
| 34 | Azure knowledge search | Contributed | Evaluated Azure AI Search and Azure OpenAI for grounded answers. |
| 35 | PDF processing and approvals | Built | Built document generation, extraction and signature-routing workflows using structured inputs. |
| 36 | Document migration planning | Design | Designed phased SharePoint migration for approximately 115,000 source files; estate size is not completed volume. |
| 37 | Restartable migration automation | Built | Built resumable PowerShell/PnP batch processing with metadata preservation and exception reporting. |
| 38 | Access mapping and reconciliation | Delivered | Tested access, compared source/target records and documented mismatches; bounded pilot evidence is separate. |
| 39 | Document date classification | Delivered | Analyzed 5,090 documents offline; identified 1,495 high-confidence date candidates for review, without modifying production metadata. |
| 40 | Classification flow pilot | Pilot | Prepared a disabled Dataverse API-based metadata-classification pilot pending approval. |

## Enterprise architecture and modernization

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 41 | Event coordination | Contributed | Contributed to invitations, notifications and attendance tracking for an enterprise event. |
| 42 | Cloud project intake | Contributed | Standardized requirements and equipment assessments to support comparative scope and cost planning. |
| 43 | Asset procurement and licensing | Delivered | Mapped purchasing, device and licensing needs for a service transition. |
| 44 | Virtual desktop evaluation | Pilot | Coordinated a bounded approximately 100-device pilot; compared user feedback, cost and readiness. |
| 45 | Endpoint modernization strategy | Design | Defined compatibility checks, pilot criteria and a phased rollout approach. |
| 46 | Vendor request intake | Design | Mapped request fields, reviewer roles and approval handoffs as a design. |
| 47 | Employee lifecycle workflow | Design | Designed onboarding and offboarding approval and access boundaries. |
| 48 | Sensitive request routing | Design | Designed general privacy-aware approval handoffs; no sensitive details published. |
| 49 | Enterprise service workflow | Design | Designed escalation, accountability and duplicate checks. |
| 50 | AI-assisted support triage | Pilot | Evaluated routing and human escalation in a pilot. |
| 51 | Cloud archive migration | Built | Automated local archive processing with exception reporting during collaboration modernization. |
| 52 | Self-service equipment checkout | Contributed | Supported automated device checkout; no claim of full kiosk software ownership. |
| 53 | Document reporting workflow | Contributed | Contributed to document extraction, reporting and routing. |

## M&A and enterprise integration

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 54 | Acquisition integration planning | Delivered | Mapped identity, licensing and technology dependencies to support controlled cutover planning. |
| 55 | Workstation staging automation | Built | Scripted repeatable setup and coordinated pilot testing and sign-off. |
| 56 | Acquisition onboarding solution evaluation | Design | Evaluated intake, approval, and status-reporting approaches; no personal production app claim. |
| 57 | Acquisition records and handoffs | Contributed | Contributed to document handling and clearly assigned support handoffs. |

## Field operations and equipment automation

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 58 | Multi-location equipment readiness | Delivered | Coordinated readiness, staged spares and trained staff on standardized replacement processes. |
| 59 | Bulk endpoint imaging | Built | Built reproducible endpoint images with task sequences and scripting for field deployment. |
| 60 | Device registration | Built | Recorded device identifiers in structured inventory to reduce rekeying. |
| 61 | Staging and change documentation | Delivered | Tracked image versions, validation, maintenance and exceptions. |
| 62 | Equipment assignment app | Verification pending | Related inventory and staging workstream; personal app build and screens are not yet substantiated. |
| 63 | Desktop inventory entry | Verification pending | Related automation workstream; distinguish desktop RPA from confirmed scripting before alleging implementation. |
| 64 | Readiness dashboards | Verification pending | Availability and deployment reporting workstream; specific dashboard sources and measures remain unverified. |
| 65 | Maintenance and document workflow | Verification pending | Related maintenance, approvals and records workstream; specific connector and production details remain unverified. |

## Transportation and transit operations

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 66 | HR and finance approvals | Built | Built centralized request intake and Microsoft Flow notifications for accountable handoffs. |
| 67 | Deployment management modernization | Delivered | Recommended and implemented a centralized deployment platform after funding became available. |
| 68 | Endpoint provisioning consistency | Built | Standardized imaging, checks and updates to reduce deployment effort. |
| 69 | Operations monitoring | Delivered | Supported dedicated monitoring access for authorized operations staff. |

## Acquisition discovery and integration

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 70 | Acquisition readiness assessment | Delivered | Standardized IT discovery across five acquisitions and supported user transitions. |
| 71 | Pre-enrollment asset discovery | Built | Scripted device inventory to support planning and purchasing decisions. |
| 72 | Licensing and warranty review | Delivered | Compared licensing, warranties and replacement needs to inform purchasing. |
| 73 | Support knowledge base | Delivered | Published reusable first-call troubleshooting guidance for acquired teams. |

## Healthcare and clinical operations

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 74 | Clinical intake improvement | Contributed | Contributed to simpler intake experiences with privacy considerations. |
| 75 | Employee onboarding and offboarding | Built | Built SharePoint workflows for approvals and notifications. |
| 76 | Multi-office technology readiness | Delivered | Coordinated replacement stock, device refresh and setup checks. |
| 77 | Centralized software update delivery | Delivered | Recommended and implemented centralized endpoint software management. |

## Desktop support automation

| # | Workstream | Contribution status | Business contribution |
| ---: | --- | --- | --- |
| 78 | Workstation configuration scripts | Built | Used batch files and PowerShell to standardize configuration. |
| 79 | Repeatable desktop support | Built | Scripted recurring setup tasks and documented consistent support steps. |

[Return to automation & enablement](README.md) · [Evidence register](../../evidence/claim-register.md)
