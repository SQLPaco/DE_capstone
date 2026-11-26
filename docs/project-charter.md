# Credit Union Analytics Lakehouse — Project Charter

**Charter version:** Week 0  
**Date:** November 22, 2026  
**Status:** In development  
**Project type:** Independent educational and portfolio capstone

## Problem

Financial analytics depends on data from several business domains, including members, accounts, transactions, branches, and loans. When those sources arrive in different formats and contain inconsistent or malformed records, analysts need a reliable process that preserves the original data, validates it, records rejections, and publishes consistent analytics-ready tables.

This capstone will demonstrate that process with synthetic and public data. It will build one traceable, repeatable pipeline rather than a collection of disconnected exercises.

## Objective

Build an end-to-end credit union analytics lakehouse that:

- Ingests synthetic file data and one public API or realistic local API simulation.
- Preserves raw source records and ingestion metadata.
- Validates, standardizes, deduplicates, and quality-checks records.
- Separates rejected records with useful reasons.
- Publishes fact and dimension tables for SQL or Power BI analysis.
- Demonstrates full loads, incremental loads, idempotent reruns, testing, logging, orchestration, and recovery.
- Documents the architecture, data model, lineage, quality rules, security assumptions, and operating procedures.

## Intended Users

The primary user is the learner building and operating the pipeline. The repository is also intended for portfolio reviewers and technical interviewers evaluating practical data engineering skills.

Representative downstream users are hypothetical credit union analysts and operational leaders who need curated data for questions such as:

- Transaction volume and amount trends
- Branch activity
- Loan and payment performance
- Data-quality and rejected-record monitoring
- Possible anomaly indicators

The project will not support real financial decisions or real credit union operations.

## Data Sources

Planned sources include synthetic member, account, transaction, branch, loan, and loan-payment data in CSV and JSON formats, plus one public REST API or realistic local API simulation.

Only synthetic or publicly available data may be used. Employer data, real member or account information, credentials, internal schemas, confidential code, and other sensitive material are prohibited.

## Planned Outputs

- **Bronze/raw:** Source data preserved in its original form with ingestion timestamps and source metadata.
- **Silver/validated:** Typed, standardized, deduplicated, and quality-checked records, with invalid records separated for review.
- **Gold/analytics:** Analytics-ready fact and dimension tables.
- **Consumption layer:** At least one SQL analysis or Power BI output based on the gold layer.
- **Engineering evidence:** Tests, logs, reconciliation results, workflow configuration, architecture diagram, data dictionary, lineage notes, security assumptions, and operations runbook.

## Scope

### Included

- Batch ingestion from files and an API source
- Full and incremental loading
- Idempotent and restartable processing
- Python, SQL, and PySpark transformations
- Databricks Free Edition and Delta Lake concepts
- Schema enforcement and automated data-quality checks
- Rejected-record handling, logging, retries, and recovery guidance
- Workflow scheduling or a documented scheduling design
- Automated repository tests and CI/CD practice
- SQL or Power BI consumption of curated data

### Excluded

- Real employer or financial-institution data
- Production deployment for an actual financial institution
- Real-time operational decision-making
- Production-grade identity, networking, and regulatory controls
- Mandatory streaming; a small streaming simulation remains an optional stretch goal

## Success Criteria

The capstone is successful when repository evidence demonstrates all of the following:

1. A clean setup can ingest the documented file and API sources.
2. Raw source data is preserved with ingestion metadata.
3. Valid records are typed, standardized, deduplicated, and published while rejected records retain an actionable reason.
4. A full load and a later incremental load both complete successfully.
5. Reprocessing the same input does not create duplicate business records.
6. Gold fact and dimension tables support at least one documented analytical use case.
7. Automated tests cover important transformations, schemas, and data-quality rules.
8. Logs and reconciliation evidence show source, accepted, rejected, and published record counts.
9. A documented workflow describes task order, parameters, failure handling, retries, and recovery.
10. Architecture, data model, lineage, data dictionary, security assumptions, setup instructions, and an operations runbook are complete enough for another person to understand and reproduce the project.
11. No secrets, confidential information, or real member data are present in the repository.
12. The learner can explain the design, tradeoffs, failure behavior, and limitations without relying on generated answers.

## Constraints and Risks

- The project uses local tools and free platform tiers, which may limit compute, storage, scheduling, and cloud integration.
- Synthetic data will demonstrate engineering behavior but cannot represent every production financial-data condition.
- The architecture will evolve during the course; changes must be documented rather than presented as completed work in advance.
- Current baseline evidence shows that Python fundamentals need focused practice, so early implementation should favor small, understandable steps over unnecessary abstraction.

## Week 0 Exit Evidence

Week 0 is ready for final review when the repository contains the working Python baseline, clean CSV output, SQL baseline query, baseline notes, this charter, and evidence that the development environment and planned project structure are usable.
