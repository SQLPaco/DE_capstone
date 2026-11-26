# Credit Union Analytics Lakehouse

An end-to-end data engineering capstone that builds a credit union analytics lakehouse using synthetic financial data. This repository documents my progression through a 12-week course focused on building, testing, operating, and explaining a production-style data pipeline.

> **Project status:** In development. Features described in the roadmap will be added as the course progresses.

## Project Purpose

The goal of this project is to strengthen my practical data engineering skills by building one complete system instead of completing disconnected tutorials. The finished project will ingest synthetic financial data, transform it through a medallion architecture, enforce data-quality rules, and publish analytics-ready tables for SQL or Power BI reporting.

Only synthetic or publicly available data will be used. This repository will not contain employer data, member information, account information, credentials, or other confidential material.

## Learning Objectives

Through this capstone, I will practice:

- Writing maintainable Python for data ingestion and transformation
- Designing ETL and ELT pipelines
- Building full and incremental data loads
- Making pipelines idempotent and safe to rerun
- Modeling facts and dimensions for analytical workloads
- Transforming data with SQL and PySpark
- Working with Databricks, Delta Lake, and lakehouse architecture
- Implementing automated data-quality checks
- Handling malformed and rejected records
- Adding logging, error handling, retries, and recovery procedures
- Orchestrating multi-step data workflows
- Applying Git, automated testing, and CI/CD practices
- Documenting architecture, lineage, business rules, and security assumptions
- Producing curated data for Power BI or SQL reporting

## Planned Data Sources

The project will simulate common financial-institution data domains:

- Members
- Accounts
- Transactions
- Branches
- Loans and loan payments
- One public REST API or a realistic local API simulation

The source data will use formats such as CSV and JSON.

## Planned Architecture

The pipeline will organize data into three layers:

1. **Bronze — Raw**
   - Preserves source data in its original form
   - Adds ingestion timestamps and source metadata

2. **Silver — Validated**
   - Enforces schemas and data types
   - Standardizes, cleans, and deduplicates records
   - Applies quality rules and separates rejected records

3. **Gold — Analytics**
   - Produces facts, dimensions, and reporting tables
   - Supports SQL analysis and Power BI reporting

## Planned Technology Stack

| Area | Technologies |
| --- | --- |
| Programming | Python, Bash |
| Querying and modeling | SQL, PostgreSQL concepts |
| Distributed processing | Apache Spark, PySpark |
| Lakehouse platform | Databricks Free Edition |
| Storage format | Delta Lake |
| Cloud concepts | Microsoft Azure, Azure Data Lake Storage |
| Version control | Git, GitHub |
| Testing and automation | Python unit tests, GitHub Actions |
| Reporting | Power BI or SQL |
| Documentation | Markdown, architecture diagrams, data dictionary, runbook |

## Course Roadmap

### Week 0 — Baseline and Setup

- Create and organize the Git repository
- Configure a Python virtual environment
- Create the initial project folder structure
- Complete Python and SQL baseline exercises
- Write the project charter and success criteria

### Week 1 — Production-Style Python

- Organize Python code into reusable modules
- Read CSV and JSON data
- Separate extraction, transformation, and loading logic
- Add configuration, exceptions, logging, type hints, and unit tests
- Build a command-line ingestion script

### Week 2 — Advanced SQL and Analytical Modeling

- Practice CTEs, window functions, transactions, and query analysis
- Define the grain of important business processes
- Design fact and dimension tables
- Write DDL and analytical queries
- Add SQL validation and reconciliation checks

### Week 3 — ETL/ELT, APIs, and Incremental Loading

- Ingest data from files and an API source
- Preserve unmodified raw data and ingestion metadata
- Implement a repeatable incremental load
- Prevent duplicate data during reruns
- Add retries and quarantine handling for invalid records

### Week 4 — PySpark Foundations

- Learn Spark DataFrames, schemas, transformations, and actions
- Practice joins, aggregations, null handling, and Spark SQL
- Rebuild pipeline transformations with PySpark
- Inspect execution plans, partitions, and shuffle operations

### Week 5 — Databricks, Delta Lake, and Lakehouse Design

- Create a Databricks Free Edition workspace
- Build bronze, silver, and gold Delta tables
- Add schema enforcement
- Explore Delta Lake transaction and time-travel concepts
- Produce an analytics-ready Databricks output

### Week 6 — Azure Concepts and Workflow Orchestration

- Study cloud storage, compute, permissions, networking, and cost concepts
- Design an Azure version of the project architecture
- Build a multi-task workflow for ingestion, validation, transformation, and publishing
- Add parameters, scheduling, failure handling, and an alerting plan

### Week 7 — Data Quality, Governance, and Security

- Test completeness, validity, uniqueness, consistency, and freshness
- Handle schema drift and validation thresholds
- Create a data dictionary and ownership information
- Document lineage and business rules
- Define security and sensitive-data assumptions
- Build a source-to-target reconciliation report

### Week 8 — Reliability, Testing, and Troubleshooting

- Add unit, integration, and end-to-end tests
- Test schema failures, unavailable inputs, and duplicate batches
- Improve logging, retries, reruns, and fault isolation
- Write an incident report and operations runbook

### Week 9 — Git, CI/CD, and Engineering Delivery

- Practice feature branches, pull requests, and self-review
- Add automated tests with GitHub Actions
- Separate configuration from secrets
- Create reproducible setup instructions
- Document changes and releases

### Week 10 — Batch and Streaming Processing

- Complete and stabilize the batch pipeline first
- Compare batch, micro-batch, and streaming designs
- Optionally simulate a transaction stream
- Practice checkpoints, event-time windows, watermarks, and late-data handling

### Week 11 — End-to-End Integration

- Run the complete pipeline from a clean start
- Run an incremental batch and verify that no duplicates are created
- Publish curated tables for SQL or Power BI
- Measure record counts, runtime, rejected records, and freshness
- Complete the architecture, lineage, model, and runbook documentation

### Week 12 — Portfolio and Technical Presentation

- Polish the repository and final documentation
- Prepare a five-minute project demonstration
- Explain architecture and design decisions
- Document limitations and future improvements
- Practice answering technical questions about scaling, failures, security, testing, and backfills

## Planned Repository Structure

```text
.
├── data/
│   └── sample/       # Small synthetic sample files safe for GitHub
├── docs/             # Architecture, lineage, data dictionary, and runbook
├── notebooks/        # Exploration and Databricks/PySpark notebooks
├── sql/              # DDL, transformations, validations, and reporting queries
├── src/              # Reusable Python pipeline code
├── tests/            # Unit and integration tests
├── .gitignore
├── README.md
└── requirements.txt
```

Large generated datasets, credentials, environment files, logs, and confidential information will be excluded from version control.

## Completion Criteria

The capstone will be considered complete when it can demonstrate:

- File and API ingestion
- Full and incremental loads
- Idempotent pipeline execution
- SQL and PySpark transformations
- Bronze, silver, and gold data layers
- Analytics-ready facts and dimensions
- Automated schema and data-quality tests
- Logging and rejected-record handling
- Workflow scheduling and safe recovery
- Automated repository tests
- Architecture, lineage, data-model, and operations documentation
- A SQL or Power BI output built from the gold layer

## Progress

- [x] Week 0 — Baseline and setup
- [ ] Week 1 — Production-style Python
- [ ] Week 2 — Advanced SQL and analytical modeling
- [ ] Week 3 — ETL/ELT, APIs, and incremental loading
- [ ] Week 4 — PySpark foundations
- [ ] Week 5 — Databricks, Delta Lake, and lakehouse design
- [ ] Week 6 — Azure concepts and orchestration
- [ ] Week 7 — Data quality, governance, and security
- [ ] Week 8 — Reliability, testing, and troubleshooting
- [ ] Week 9 — Git, CI/CD, and engineering delivery
- [ ] Week 10 — Batch and streaming processing
- [ ] Week 11 — End-to-end integration
- [ ] Week 12 — Portfolio and technical presentation

## Disclaimer

This is an independent educational project. All data is synthetic or publicly available and is used only to demonstrate data engineering concepts. The project is not connected to or endorsed by my employer or any financial institution.

