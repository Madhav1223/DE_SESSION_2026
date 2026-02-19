# Data Engineering: Airflow, Snowflake, and Kafka

This is the official repository for the **three-day intensive Data Engineering workshop** at Madan Bhandari University. This course provides a practical, hands-on introduction to building robust data pipelines using industry-standard tools for orchestration, storage, and streaming.

---

## 🏛 Course Overview

This curriculum is designed as a **6-hour session** (2 hours per day) covering the core pillars of modern data architecture:

- **Module 1: Airflow Basics** – Workflow orchestration and DAG development.
- **Module 2: Snowflake** – Cloud data warehousing and pipeline integration.
- **Module 3: Project** - Building a production-grade ETL pipeline from scratch.

---

## 🛠 Setup Instructions

### 1. Workflow Orchestration (Airflow)

To initialize the Airflow environment, ensure you have Docker installed and run:

```bash
docker compose up -d --rebuild

```

> **Note:** Before execution, ensure you have updated the environment variables for email notifications and other provider-specific placeholders in the configuration files.

### 2. Data Warehousing (Snowflake)

For the Day 2 modules, you must configure your local Python environment:

1. **Activate your virtual environment** (e.g., `venv` or `conda` or `uv`).
2. Install the required dependencies: `pip install -r requirements.txt`.
3. **Security & Configuration:**

- Create a `config.ini` file in the root directory of Day 2.
- Follow the structure provided in `sample.config.ini` using your specific Snowflake credentials.
- **Important:** Ensure `config.ini` is added to your `.gitignore` to prevent sensitive credentials from being committed to version control.

---

## 🗓 Schedule & Curriculum

| Day       | Topic              | Key Focus                                                                         |
| --------- | ------------------ | --------------------------------------------------------------------------------- |
| **Day 1** | **Airflow Basics** | DAGs, Operators, and Task Scheduling.                                             |
| **Day 2** | **Snowflake**      | Data Modeling, Loading, and Cloud Warehouse Management and Medallion architecture |
| **Day 3** | **Project**        | Converting concept and learning to code.                                          |

---

## Thank You

