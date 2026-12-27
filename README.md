
# Banking Transaction Analytics

## Project Overview

This data engineering project focuses on processing and
analyzing synthetic financial transaction data to support
transaction analytics and fraud detection.

## Technologies 

- Python
- Pandas
- PySpark
- Java 17
- Jupyter Notebook
- Git and GitHub

## Planned Technologies

- AWS S3
- Databricks
- Apache Airflow
- SQL

## Dataset

The project uses the PaySim synthetic financial transaction dataset.

- Total records: 6,362,620
- Total columns: 11
- File format: CSV

The raw dataset is stored locally in data/raw/ and excluded
from GitHub due to its large file size.

## Project Structure

    banking-transaction-analytics/
    ├── data/
    │   ├── raw/
    │   ├── processed/
    │   └── curated/
    ├── notebooks/
    ├── src/
    │   ├── ingestion/
    │   ├── transformations/
    │   └── validation/
    ├── airflow/
    │   └── dags/
    ├── sql/
    ├── tests/
    ├── docs/
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Environment Setup

Prerequisites: Python 3.14 and Java 17.

Create a virtual environment:

    python3 -m venv .venv

Activate the virtual environment:

    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

Place the dataset in:

    data/raw/PS_20174392719_1491204439457_log.csv

Ensure JAVA_HOME points to the Java 17 installation.

## Run Initial Ingestion

From the project root directory, execute:

    python src/ingestion/initial_ingestion.py

## Initial Ingestion Results

- CSV successfully loaded using PySpark.
- 10 sample records displayed.
- Dataset schema displayed.
- Total record count: 6,362,620.
- Original raw dataset preserved.

## Current Project Status

Week 1: Project planning, dataset exploration, data quality
assessment, architecture design and initial data ingestion.

Further implementation will be completed in subsequent weeks.

## Known Environment Limitation

PySpark reports a compatibility warning with Pandas 3.1.2.
Basic CSV ingestion has been successfully tested.


