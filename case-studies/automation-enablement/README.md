# Automation & enablement: process discovery to business outcomes

[Portfolio home](../../README.md) · [Power Platform](../../power-platform/README.md) · [Evidence register](../../evidence/claim-register.md)

My approach starts with the people doing the work: observe the workflow, understand delays and handoffs, agree on what improvement means, and build a solution the business can operate and support. These sanitized project summaries distinguish implemented work, verified outcomes, and reference practices.

## Featured case studies and project directory

[From business discovery to production](production-impact.md) describes five flagship project areas, the delivery lifecycle, personal responsibilities, governance, testing and business outcomes. [79-workstream directory](project-directory.md) groups related work across nine capability areas. Status reflects the scope of my actual contribution, not a count of independently deployed products.

**🟢 Live — Production:** The specialist service-request queue is owner-confirmed live after testing and adjustments; production help-desk escalation was verified and the original engagement-letter form was live. Subsequent enhancements and design/pilot work retain their own status.

## Featured dashboard: automation business impact

![Illustrative Power BI-style leadership dashboard with synthetic workflow data](business-impact-dashboard.png)

This demonstration translates automation activity into leadership decisions: prioritize work, compare processing minutes, monitor exceptions and adoption, and review whether to expand or refine a solution. **All numbers are synthetic; the visual is a report mockup, not a production Power BI report or actual employer results.**

[Power BI build guide and DAX measures](power-bi-build-guide.md) · [Workflow metric dataset](workflow_metrics.csv) · [Opportunity backlog](opportunity_backlog.csv) · [Reproducible dashboard generator](generate_dashboard.py)

## Selected work

| Business problem | My contribution | Outcome and evidence boundary |
| --- | --- | --- |
| Requests fragmented across email | Built a Power Apps / SharePoint queue; separated creation, assignment and completion notifications; tested category handling and recipients. | Structured ownership and visibility; end-to-end acceptance remains open. [Tax-service intake](../../power-platform/tax-service-intake/README.md) |
| Legacy audit form | Modernized a conditional engagement-letter form with validation, typed fields and workflow notifications. | 🟢 Live — original form; later enhancements prepared for acceptance testing. [Engagement-letter app](../../power-platform/audit-engagement-letter/README.md) |
| Repetitive support intake | Deployed a Copilot Studio assistant grounded in approved knowledge, with service-desk escalation through Power Automate. | Production ticket creation verified; no measured deflection or cost savings asserted. [Help desk](../README.md#production-tier-1-help-desk-copilot) |
| Dependence on individual flow owners | Reviewed an approximately 162-flow estate. Added and verified service-account edit access on 25 of 28 targeted workflows; two already had access and one remained under review. | Scoped governance improvement, not a claim every connection or owner changed. [Platform ownership](../../power-platform/platform-ownership.md) |
| Distributed field support | Standardized repeatable deployment, inventory visibility, staging and technician handoffs. | Consistent readiness and recovery practices; no unverified uptime or app-delivery claim. |

## Delivery lifecycle

```mermaid
flowchart LR
 A["Observe process"] --> B["Map users and delays"]
 B --> C["Prioritize by value and risk"]
 C --> D["Design data and controls"]
 D --> E["Build and test"]
 E --> F{"Acceptance and security checks pass?"}
 F -->|No| D
 F -->|Yes| G["Release, train, support"]
 G --> H["Review outcomes and exceptions"]
 H --> C
```

Generalized delivery approach, not an exported production workflow.

## Governance and maker enablement

- **Ownership:** accountable business owner, priority, dependencies and support plan.
- **Environment and data:** suitable environments, approved connectors, DLP, role-based access.
- **Release readiness:** solutions, connection references, validation, recovery and handoff.
- **Operations:** monitor failures, connection health, duplicate events and owner changes; retire obsolete flows with owner approval.
- **Agent enablement:** approved knowledge, permission-aware retrieval, controlled actions and human oversight.

These are governance practices and design considerations, not a claim of organization-wide rollout or that all controls were implemented.

## Measuring business impact

Use workflow logs and Power BI to establish a baseline, then compare agreed time windows after adoption. Report volume and denominator to distinguish improvement from changes in demand.

| Measure | Definition | Decision enabled |
| --- | --- | --- |
| Request-to-assignment time | Median and 90th percentile of assignment minus submission timestamp | Routing and bottlenecks |
| Manual effort | Active staff minutes per comparable request before and after | Capacity returned |
| Exceptions and rework | Failed or reopened requests divided by relevant request volume | Stability improvements |
| Adoption | Active users or completed requests compared with intended audience or demand | Training and usability |
| Estimated labor value | Validated minutes saved × completed volume ÷ 60 × agreed loaded labor rate | Estimated capacity value, not realized budget savings unless Finance verifies it |

These are proposed measurement definitions, not reported production metrics. Actual savings, adoption and financial results require comparable baseline and follow-up data and business-owner review.

The objective is a maintainable process, not just an app: visible ownership, controlled handoffs, fewer avoidable manual steps, tested integrations and clear feedback to operational teams.

[Implementation details](../../power-platform/README.md) · [Test scenarios](../../power-platform/testing-and-troubleshooting.md) · [Evidence and limits](../../power-platform/evidence-and-results.md)
