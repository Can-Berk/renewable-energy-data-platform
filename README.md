# Weather-Driven Renewable Energy Data Platform

End-to-end data engineering project analyzing the relationship between weather conditions and renewable energy generation using GCP, Terraform, Airflow, BigQuery, and dbt.

## Project Overview

Renewable energy generation—especially wind and solar—is highly dependent on weather conditions. Accurately understanding this relationship is critical for forecasting, grid stability, and energy optimization.

This project builds an end-to-end data platform that integrates weather observations with national electricity generation data in Germany. The pipeline ingests, processes, and models heterogeneous datasets to presents insights via an analytical dashboard.

---

## Core Objective
> **To what extent can a small set of local weather stations approximate national renewable energy generation trends?**

This includes:

- Quantifying relationships between weather variables and energy generation  
- Identifying primary and secondary drivers of renewable output  
- Assessing whether selected stations are representative of national behavior  

---

## Datasets

This project integrates two main datasets to bridge local environmental signals with national energy outcomes:

### 1. Weather Data (DWD)

- **Source:** German Weather Service (DWD)  
- **Variables:**
  - Wind speed  
  - Solar radiation  
  - Cloudiness  
  - Air temperature  
- **Resolution:** Hourly  
- **Scope:** Selected weather stations across Germany  

---

### 2. Energy Data (OPSD)

- **Source:** Open Power System Data (OPSD)  
- **Variables:**
  - Wind generation  
  - Solar generation  
  - Electricity demand  
- **Resolution:** Hourly  
- **Scope:** National (Germany)  

---

## Architecture

---

## Project Structure

```bash
.
├── ingestion/              # Data ingestion scripts (APIs, downloads)
├── pipeline/               # Processing & transformation scripts
├── data/                   # Local data (raw, processed, reference)
├── dbt_renewable_energy_analytics/
│   ├── models/             # dbt models (staging, marts, reporting)
│   ├── analyses/           # Analytical queries
│   └── seeds/              # Static datasets (station metadata)
├── airflow/                # DAGs and orchestration setup
├── terraform/              # Infrastructure as code (GCP resources)
├── docs/                   # Dashboard preview and assets
└── reproduce/              # Alternative execution guide (without Airflow)
```
---

## Technologies Used

| Category            | Tool                                  |
|--------------------|----------------------------------------|
| Cloud Platform     | Google Cloud Platform (GCP)            |
| Storage            | Google Cloud Storage (GCS)             |
| Data Warehouse     | BigQuery                               |
| Data Transformation| dbt                                    |
| Orchestration      | Airflow                                |
| Infrastructure     | Terraform                              |
| Programming        | Python                                 |
| Environment        | uv                                     |
| Visualization      | Looker Studio                          |
| Containerization      | Docker                              |
