# Fake API ETL Pipeline

A Python-based ETL pipeline that extracts product and user data from a Fake Store API, transforms the data using Pandas, and loads it into PostgreSQL.

## Project Overview

This project demonstrates a basic Data Engineering workflow using Python, Apache Airflow, and PostgreSQL.

### Architecture

API → Extract → Transform → Load → PostgreSQL

## Tech Stack

- **Python** – ETL development
- **Pandas** – Data transformation
- **Requests** – API data extraction
- **Apache Airflow** – Workflow orchestration
- **PostgreSQL** – Data storage
- **SQLAlchemy** – Database connectivity
- **Psycopg** – PostgreSQL driver
- **python-dotenv** – Environment variable management

## Project Structure

```text
FackApiAirflow/
├── ETL/
│   ├── Extract.py
│   ├── transform.py
│   └── load.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ETL Workflow

1. **Extract:** Fetch product and user data from the Fake Store API.
2. **Transform:** Clean and process the extracted data using Pandas.
3. **Load:** Store the transformed product data in PostgreSQL.
4. **Orchestrate:** Use Apache Airflow to schedule and monitor the ETL workflow.

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/FakeApiAirflow.git
cd FakeApiAirflow
```

### 2. Create a virtual environment

```bash
python3 -m venv eltvenv
source eltvenv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your_password
DB_NAME=fakeapipipeline
```

### 5. Run the ETL pipeline

```bash
python main.py
```

## Airflow Orchestration

Apache Airflow is used to schedule and monitor the ETL workflow.

The DAG executes the Python ETL pipeline periodically and tracks task execution status and logs.

## Database

Transformed product data is loaded into a PostgreSQL table named `products`.

## Future Improvements

- Integrate Apache Kafka for event streaming.
- Containerize services using Docker.
- Implement incremental data loading.
- Add data quality validation.
- Deploy the pipeline to a cloud platform.

## Author

**Venkatesan E**

Software Developer | Aspiring Data Engineer