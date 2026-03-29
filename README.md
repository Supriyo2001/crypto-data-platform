# 🚀 Crypto Data Pipeline (Production-Style)

An end-to-end **data engineering pipeline** that ingests cryptocurrency data, processes it using Pandas and PySpark, stores it in PostgreSQL, and orchestrates workflows using Apache Airflow.

---

## 🧠 Project Overview

This project simulates a **real-world data engineering system**:

* Fetch crypto market data from API
* Store raw data in files
* Process data using Pandas & PySpark
* Load processed data into PostgreSQL
* Automate pipeline using cron
* Orchestrate workflow using Airflow
* Visualize using Streamlit dashboard

---

## 🏗️ Architecture

```
API → Raw Data → Pandas → Spark → PostgreSQL → Airflow → Dashboard
```

---

## 📁 Project Structure

```
crypto-data-platform/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│
├── dags/
│   └── crypto_pipeline_dag.py
│
├── src/
│   ├── ingestion/
│   ├── transformation/
│   └── utils/
│
├── app.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Tech Stack

* Python
* Pandas
* PySpark
* PostgreSQL
* Apache Airflow
* Streamlit
* SQLAlchemy

---

## 🚀 Setup

```bash
git clone https://github.com/Supriyo2001/crypto-data-platform.git
cd crypto-data-platform
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create `.env`:

```
API_URL=https://api.coingecko.com/api/v3/coins/markets

DB_HOST=localhost
DB_PORT=5432
DB_NAME=crypto_db
DB_USER=crypto_user
DB_PASSWORD=your_password
```

---

## ▶️ Run Pipeline

```bash
python main.py
```

---

## ⏱️ Automation (Cron)

```
*/2 * * * * cd /home/user/crypto-data-platform && /path/to/python main.py >> logs/cron.log 2>&1
```

---

## 🔄 Airflow Orchestration

```bash
airflow standalone
```

DAG:

```
crypto_pipeline
```

---

## 📊 Dashboard

```bash
streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

## 💼 Resume Highlights

* Built an end-to-end data pipeline using Python, Pandas, and PySpark
* Implemented workflow orchestration using Apache Airflow
* Integrated PostgreSQL for data storage
* Automated pipeline using cron
* Developed interactive dashboard using Streamlit

---

## 🔮 Future Scope

* Deploy on AWS (EC2, RDS, S3)
* Add CI/CD (GitHub Actions)
* Containerize using Docker
* Add data validation
* Implement real-time streaming

---

## 👨‍💻 Author

**Supriyo Das**

---
