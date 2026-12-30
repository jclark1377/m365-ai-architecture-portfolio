# Invoice processing for a legacy accounting system

**Proposed architecture | Microsoft Power Platform, unattended RPA and Azure**

An accounts payable team receives PDF invoices by email. Staff retype vendor details and amounts into an accounting application, then update a separate spreadsheet. This design targets the duplicate entry while keeping approval decisions with finance staff.

This is an independent design exercise using a hypothetical workflow. No client deployment or measured savings are claimed.

## Where the desktop bot fits

First check for a supported API or batch import. This scenario assumes the accounting application only accepts entries through its Windows interface. Power Automate cloud flows handle routing and approvals. Power Automate Desktop handles the one step that requires the application screen.

```mermaid
flowchart TD
  A["Outlook receives PDF"] --> B["Save original in SharePoint"]
  B --> C["AI Builder extracts invoice fields"]
  C --> D{"Fields, vendor and PO match?"}
  D -->|No| E["Finance reviews exception"]
  E -->|Corrected| D
  D -->|Yes| F{"Duplicate check passed?"}
  F -->|No| G["Hold for reconciliation"]
  F -->|Yes| H{"Manager approves?"}
  H -->|No| I["Record rejection"]
  H -->|Yes| J["Queue approved invoice in Dataverse"]
  J --> K["Desktop flow enters invoice on Azure VM"]
  K --> L{"Confirmation verified?"}
  L -->|Yes| M["Record reference in Dataverse"]
  L -->|Unclear| G
```

## Controls and recovery

- **Intake.** Keep the original PDF in a restricted library. Store the document link, vendor ID, invoice number, total and processing status in Dataverse. Flag missing purchase orders, uncertain fields and mismatched amounts for review.
- **Duplicate prevention.** Use a unique key combining legal entity, vendor ID and normalized invoice number. Check the accounting system for an existing entry before submitting. Route suspected duplicates to finance.
- **Approval.** Capture the approver, timestamp and approved values. Require fresh approval if those values change. The bot can enter approved invoices only. It cannot approve invoices or release payments.
- **Execution.** Register a dedicated Windows VM with Power Automate machine runtime. Use a restricted automation account, keep credentials out of flow variables and logs, and verify that the application supports unattended use.
- **Recovery.** If the VM is unavailable before entry, leave the request queued. If the application times out after submission, reconcile against the accounting system before retrying. Record the transaction reference and alert a reviewer if the result is uncertain.

## Pilot acceptance tests

| Synthetic test case | Expected result |
| --- | --- |
| Approved invoice with matching purchase order | One entry and one verified transaction reference |
| Same invoice arrives twice | Second submission held before entry |
| Amount differs from purchase order | Finance reviews the discrepancy before approval |
| Manager rejects invoice | No desktop run |
| Application closes after Save | Reconcile before any repeat submission |

## How to measure the business case

Compare manual minutes per invoice, exception rate, duplicate entries and time from receipt to approval before and during a pilot. Count review and recovery time as manual effort.

For illustration, 3,000 invoices per month at 10 minutes each require 500 staff hours. If a pilot averages two minutes of staff effort per invoice, the team would regain **400 hours per month**. That is a capacity estimate. A financial assessment would also include licensing, VM costs, support and maintenance.
