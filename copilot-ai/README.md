# Copilot Studio, applied AI and automation

[Portfolio home](../README.md) · [Power Platform](../power-platform/README.md) · [Business automation](../case-studies/automation-enablement/README.md)

## Production example: service-desk agent

**Problem:** Employees need quick support guidance without repeating issue details when escalating.

**What I did:** Designed, built, tested and deployed a Copilot Studio assistant grounded in approved SharePoint knowledge. I integrated Power Automate to create a service-desk ticket after user confirmation, tested the escalation path and verified a production ticket.

**Business value:** A guided support experience with contextual handoffs. Actual ticket deflection, adoption and savings have not been quantified in this portfolio.

**Simple architecture:** Employee → Copilot Studio → approved knowledge → user confirmation → Power Automate → service desk.

[Production case study and architecture](../case-studies/README.md#production-tier-1-help-desk-copilot) · [Delivery and business impact](../case-studies/automation-enablement/production-impact.md#2-production-copilot-support-and-intelligent-knowledge-workflows)

## Additional AI and architecture work

| Capability | Scope |
| --- | --- |
| Departmental knowledge and AI enablement | Approved-source knowledge and departmental assistant contributions; shared MCP boundary remains a reference design. [Departmental design](../case-studies/README.md#departmental-ai-copilot-and-applications--proof-of-concept) |
| Azure AI / Microsoft Foundry, Document Intelligence, AI Search | [Document retrieval and sales knowledge architecture](../README.md#foundry-document-intelligence-and-sales-knowledge); proposed design, not a claimed production deployment. |
| MCP and controlled actions | [TCC Core MCP](../mcp/tcc-core-mcp/README.md) reference architecture; auth, tool boundaries and human oversight. |

## How I design safe and useful agents

Curate approved sources → validate access → retrieve relevant passages → answer with evidence → confirm or escalate actions → collect feedback.

- Define supported tasks, audience, knowledge sources and allowed actions.
- Verify source ownership, freshness, permissions and document versions; propagate changes and remove stale content.
- Abstain when evidence is missing; require human confirmation for sensitive or consequential actions.
- Test factual questions, ambiguous inputs, restricted content, untrusted document instructions, missing approval and action failures.

## Evaluation and operational measurement

| What to measure | Why |
| --- | --- |
| Grounding and retrieval | Relevant authorized sources support answers and citations. |
| Access and action safety | Restricted data is withheld and invalid or unapproved actions are blocked. |
| Completion and escalation | Track success, fallback reasons and user feedback. |
| Latency, error rate and cost | Identify operational issues and improvement opportunities. |

Agree acceptance thresholds before piloting. These are evaluation practices, not reported production scores or benchmark results.

[Enterprise DMS](../sharepoint/enterprise-dms/README.md) · [Governance](../governance/README.md) · [Evidence register](../evidence/claim-register.md)
