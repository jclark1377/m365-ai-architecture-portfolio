# Build the automation & enablement dashboard in Power BI

[Case study](README.md) · [Sample dashboard preview](business-impact-dashboard.png)

## Purpose and data boundary

This is a **synthetic demonstration**, aligned with a retail or distributed operations automation management scenario. It is not a screenshot from Power BI Desktop, a PBIX file, or actual Home Depot or employer results. The rendered dashboard is generated from CSV data for consistent, reproducible numbers.

## 1. Data model

Import the two CSV files into Power BI Desktop using **Get data → Text/CSV**. Name the tables `WorkflowMetrics` and `OpportunityBacklog`. Use Whole Number for all numeric source columns; workflow IDs/names and backlog descriptions are Text. These tables are intentionally independent: one shows performance of six representative workflows, the other candidate opportunities with business owner and stage.

Each performance row is an illustrative matched-volume comparison for one month. BaselineMinutes and CurrentMinutes are average **active handling** minutes per completed request, not elapsed cycle time. Baseline/CurrentExceptions are counts of distinct requests with an exception within equivalent comparison populations; AutomationRequests counts completed requests using the automated path. Do not count failed runs as separate requests or treat workflow runs as unique people.

For production use, ingest a workflow-level fact table or normalized request/event records from approved Power Automate logs, Dataverse, or SharePoint. Retain time period, process owner, workflow/version, request ID, duration, outcome, exception and adoption fields; validate joins, duplicates and data quality. Define a baseline and comparable reporting period in collaboration with process owners.

## 2. DAX measures

Create the measures below in Power BI. Format time measures as decimal, percentages as percentage, and hours as decimal.

```dax
Completed Requests = SUM(WorkflowMetrics[CompletedRequests])

Baseline Weighted Minutes =
DIVIDE(
    SUMX(WorkflowMetrics, WorkflowMetrics[CompletedRequests] * WorkflowMetrics[BaselineMinutes]),
    [Completed Requests]
)

Current Weighted Minutes =
DIVIDE(
    SUMX(WorkflowMetrics, WorkflowMetrics[CompletedRequests] * WorkflowMetrics[CurrentMinutes]),
    [Completed Requests]
)

Modeled Hours Saved =
DIVIDE(
    SUMX(
        WorkflowMetrics,
        WorkflowMetrics[CompletedRequests] *
            (WorkflowMetrics[BaselineMinutes] - WorkflowMetrics[CurrentMinutes])
    ),
    60
)

Handling Time Reduction =
DIVIDE(
    [Baseline Weighted Minutes] - [Current Weighted Minutes],
    [Baseline Weighted Minutes]
)

Baseline Exception Rate =
DIVIDE(SUM(WorkflowMetrics[BaselineExceptions]), [Completed Requests])

Current Exception Rate =
DIVIDE(SUM(WorkflowMetrics[CurrentExceptions]), [Completed Requests])

Exception Rate Reduction PP =
100 * ([Baseline Exception Rate] - [Current Exception Rate])

Automated Requests =
SUM(WorkflowMetrics[AutomationRequests])

Automation Adoption =
DIVIDE([Automated Requests], [Completed Requests])
```

Create a **calculated column** on OpportunityBacklog:

```dax
Priority Score =
    0.50 * OpportunityBacklog[BusinessValue1to5] +
    0.30 * OpportunityBacklog[Feasibility1to5] +
    0.20 * (6 - OpportunityBacklog[Risk1to5])
```

A high-risk workflow still needs its security and business-owner approvals; the score does not authorize deployment. A 1 is lowest risk, 5 highest.

## 3. Report layout

- Use four card visuals: Completed Requests, Modeled Hours Saved, Current Exception Rate, Automation Adoption.
- Use clustered horizontal bars by Workflow with Baseline Weighted Minutes and Current Weighted Minutes. Sort by Modeled Hours Saved descending.
- Use a table for Opportunity, ProcessOwner, Priority Score, Stage, and NextAction, sorted by score descending.
- Add comparison measures for the baseline exception rate, handling-time reduction and exception-rate reduction in percentage points.
- Include a visible synthetic-data badge; in a real implementation include date window, source completeness, and last-refresh metadata.

## 4. Expected checks

| Metric | Expected illustrative result |
| --- | ---: |
| Completed requests | 4,080 |
| Modeled capacity returned | 608.0 staff hours |
| Weighted baseline/current minutes | 15.02 / 6.08 |
| Handling-time reduction | 59.53% |
| Baseline/current exceptions | 370 / 129 |
| Baseline/current exception rate | 9.07% / 3.16% |
| Exception-rate reduction | 5.91 percentage points |
| Automated requests | 3,578 |
| Automation adoption | 87.70% |

These are modeled estimates, not actual hours saved or budget reductions. Verify comparable populations, validate time studies and volume, and distinguish capacity returned from cost savings before reporting financial outcomes. An optional labor value estimate multiplies validated hours by a Finance-approved loaded labor rate; realized savings require independent confirmation.

## 5. Reproduce the preview

With Python and Matplotlib available:

```sh
python generate_dashboard.py
```

The generator creates both CSVs and the PNG, calculates totals and verifies the matched-volume assumptions. The dashboard layout and reference DAX are intended to demonstrate analytics and prioritization skills. DAX has not been executed in Power BI Desktop here.
