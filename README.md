# Weather-Driven Renewable Energy Data Platform

End-to-end data engineering project analyzing the relationship between weather conditions and renewable energy generation using GCP, Terraform, Airflow, BigQuery, and dbt.

## Project Overview

Renewable energy generation, especially wind and solar, is highly dependent on weather conditions. Accurately understanding this relationship is critical for forecasting, grid stability, and energy optimization.

This project builds an end-to-end data platform that integrates **weather observations from local stations** with **national electricity generation data in Germany**. The pipeline ingests, processes, and models heterogeneous datasets to present insights through an analytical dashboard.

This project was developed as a final project for the Data Engineering Zoomcamp by DataTalks.Club. The renewable energy domain was intentionally chosen to explore a real-world problem where weather data plays a critical role in energy generation and forecasting.

---

## Core Objective
> **To what extent can a small set of local weather stations approximate national renewable energy generation trends?**

This includes:

- Quantifying relationships between weather variables and energy generation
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

```mermaid
flowchart TD
    A["External Sources<br>DWD, OPSD APIs"]
    B["Ingestion Layer<br>Python scripts"]
    C["GCS (Raw)"]
    D["BigQuery (Raw)"]
    E["dbt<br>Staging → Marts"]
    F["Reporting Layer<br>Aggregations"]
    G["Looker Studio<br>Dashboard"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G

    H["Airflow (Orchestration)"] -.-> B
    I["Terraform (Infrastructure)"] -.-> C

    %% Styling
    classDef storage fill:#e3f2fd,stroke:#1e88e5,color:#000
    classDef processing fill:#e8f5e9,stroke:#43a047,color:#000
    classDef viz fill:#fff3e0,stroke:#fb8c00,color:#000
    classDef external fill:#f3e5f5,stroke:#8e24aa,color:#000

    class A external
    class B,E,F processing
    class C,D storage
    class G viz
```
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
| Orchestration      | Apache Airflow                         |
| Infrastructure     | Terraform                              |
| Containerization   | Docker                                 |
| Programming        | Python                                 |
| Environment        | uv                                     |
| Visualization      | Looker Studio                          |

The pipeline is orchestrated using Apache Airflow, which manages task dependencies across ingestion, processing, storage, and transformation stages.

Although the course default was **Kestra**, I chose **Airflow** because it is a widely adopted industry-standard workflow orchestration tool and allowed me to demonstrate pipeline design using DAG-based scheduling.

## Data Engineering Practices

This project is designed with core data engineering principles in mind, including **data quality**, **reliability**, and **scalability**:

- Clear separation between **raw** and **processed** data layers to improve maintainability and transformation clarity.
- Source data is normalized through **consistent timestamp parsing** across heterogeneous datasets.
- **dbt tests** such as `not_null` and `accepted_values` enforce **schema consistency** and validate **data quality**.
- The **Airflow DAG** orchestrates the full pipeline with **clear task dependencies**.
- **Pipeline failures are isolated by stage**, making ingestion, transformation, and loading easier to debug and recover.
- Data ingestion and storage steps are designed to be **idempotent**, skipping already downloaded files and existing cloud objects.
- Large time-series tables in **BigQuery** are **partitioned by date** to improve performance and reduce cost.
- Frequently queried fields such as `station_id` are **clustered** to optimize **query efficiency**.
- Runtime configuration is managed via **environment variables (`.env`)** to avoid hardcoded values and improve reproducibility.

## Dashboard

The dashboard analyzes how local weather stations can relate to national renewable energy generation patterns.
> A 1-year filtered view is used for clarity and readability.

---

### Wind: Local vs National

![Wind vs Wind Speed](docs/wind_chart.png)

- Moderate alignment between wind speed and national wind generation 
- Captures general trends but includes variability due to spatial distribution

---

### Solar: Primary Driver

![Solar vs Radiation](docs/solar_radiation_chart.png)

- Very strong relationship between solar radiation and solar generation
- Clear seasonal pattern
- Confirms solar radiation as the dominant explanatory variable  

---

### Correlation Summary

![Correlation](docs/correlation_chart.png)

- Solar Radiation → **0.95** (very strong)  
- Wind Speed → **0.77** (strong)  
- Cloudiness → **-0.15** (weak inverse)  
- Temperature → **0.43** (seasonal, not causal)  

---

### Additional Insights

- **Cloudiness** shows limited additional explanatory power beyond radiation  
- **Temperature** correlation is driven by shared seasonality rather than causation  
- **Station representativeness analysis** highlights spatial variability, while the aggregated signals still approximate national trends effectively

---

*For full interactive dashboard, see: [**Looker Studio Link**](https://lookerstudio.google.com/reporting/2b0540df-3a52-472f-8600-a998bd596c48)*

A static preview is also available as a [PDF dashboard preview](docs/dashboard_preview_renewable_energy_analysis.pdf).

# Reproducibility

## 1. Clone the Repository

Clone this repository.

## 2. Configurations

This project uses environment variables to manage runtime configuration, avoiding hardcoded values and enabling reproducible execution.

### 2.1 Create `.env` file
Copy the template:

```bash
cp .env.example .env
```

Update the values in `.env` for your environment.


### 2.2 Configure Terraform

Create the file `terraform/terraform.tfvars` and set the following:

```hcl
project_id = "your_gcp_project_id"
gcs_bucket_name = "your_gcs_bucket_name"
region     = "your_gcp_project_region"
bq_dataset = "your_bigquery_dataset_name"
```

### 2.3 Authenticate with GCP

Ensure your service account key is available and matches:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/key.json"
```

## 3. Run Infrastructure

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

## 4. Run Pipeline (Airflow)

```bash
cd airflow
docker compose up --build
```

Then trigger the DAG in:

```text
http://localhost:8080
```

## Alternative (without Airflow)

See:

[`reproduce/`](reproduce/)

This folder contains a step-by-step guide to run the pipeline manually.

## Conclusion

This project demonstrates how local weather observations can be leveraged to approximate national renewable energy generation trends. While solar generation is highly predictable from radiation, wind shows moderate alignment, and other variables contribute limited additional signal.

The platform showcases end-to-end data engineering practices, combining ingestion, transformation, orchestration, and analytics into a reproducible and scalable system.
