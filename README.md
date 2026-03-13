# 🛡️ Log-Based Anomaly Detection System
A real-time cybersecurity log analysis pipeline that ingests, processes, analyzes, and visualizes network attack logs using modern data engineering technologies. This system simulates a **Security Information and Event Management (SIEM)** architecture, processing ~40,000 cybersecurity log records to generate analytical insights about attack patterns and network activity.

---

## 🏗️ System Architecture

```
Cybersecurity Dataset
        │
        ▼
Kafka Producer (Python)
        │
        ▼
Apache Kafka Topic
        │
        ▼
Apache Spark Streaming
        │
        ▼
Statistical Anomaly Detection
        │
        ├──────────────► PostgreSQL
        │
        ▼
OpenSearch
        │
        ▼
Grafana Dashboard
```

---

## 🧰 Technologies Used

| Technology | Role |
|---|---|
| **Python** | Data ingestion and preprocessing |
| **Apache Kafka** | Streaming message broker |
| **Apache Spark** | Distributed processing engine |
| **PostgreSQL** | Structured log storage |
| **OpenSearch** | Log indexing and search |
| **Grafana** | Visualization dashboard |
| **Docker** | Container management |

---

## 📁 Project Structure

```
cybersecurity-log-anomaly-detection/
│
├── anomaly/
│   └── anomaly_detection.py
│
├── database/
│   └── insert_logs.py
│
├── ingestion/
│   └── kafka_producer.py
│
├── processing/
│   └── spark_stream_processor.py
│
├── search/
│   └── opensearch_index.py
│
├── data/
│   └── cybersecurity_attacks.csv
│
├── run_pipeline.py
└── docker-compose.yml
```

---

## ✅ System Requirements

- Python 3.9+
- Java 11+
- Docker
- Apache Spark
- PostgreSQL

---

## 🚀 Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/cybersecurity-log-anomaly-detection.git
cd Log-Based Anomaly Detection System
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

**Activate the environment:**

- **Windows:** `venv\Scripts\activate`
- **Linux / macOS:** `source venv/bin/activate`

### 3. Install Python Dependencies

```bash
pip install pandas kafka-python pyspark psycopg2-binary opensearch-py
```

### 4. Install Java

Download Java from [Oracle](https://www.oracle.com/java/technologies/downloads/) and verify the installation:

```bash
java -version
```

### 5. Install Apache Spark

Download Spark from [spark.apache.org](https://spark.apache.org/downloads.html) and extract it to `C:\spark`.

Expected structure:
```
C:\spark
├── bin
├── conf
├── jars
└── python
```

### 6. Install Hadoop Winutils *(Windows Only)*

1. Download `winutils.exe` from [cdarlint/winutils](https://github.com/cdarlint/winutils)
2. Create the folder `C:\hadoop\bin`
3. Place `winutils.exe` inside `C:\hadoop\bin`

### 7. Set Environment Variables *(Windows)*

Run the following in PowerShell:

```powershell
setx SPARK_HOME C:\spark
setx HADOOP_HOME C:\hadoop
setx PYSPARK_PYTHON python
setx PYSPARK_DRIVER_PYTHON python
setx PATH "%PATH%;C:\spark\bin"
```

> ⚠️ Restart your terminal after setting environment variables.

### 8. Verify Spark Installation

```bash
spark-submit --version
```

### 9. Start Docker Services

```bash
docker compose up -d
```

This starts the following services:

| Service | Port |
|---|---|
| Kafka | 9092 |
| OpenSearch | 9200 |
| Grafana | 3000 |

Verify containers are running:

```bash
docker ps
```

---

## ▶️ Running the Pipeline

```bash
python run_pipeline.py
```

The pipeline executes in 6 stages:

| Step | Description |
|---|---|
| Step 1 | Send logs to Kafka |
| Step 2 | Start Spark streaming |
| Step 3 | Run anomaly detection |
| Step 4 | Store logs in PostgreSQL |
| Step 5 | Index logs in OpenSearch |
| Step 6 | Dashboard ready |

---

## 📊 Example Pipeline Output

```
CYBERSECURITY LOG ANALYSIS PIPELINE STARTED

Step 1: Log ingestion into Kafka
  Total logs sent to Kafka: 40,000

Step 2: Real-time processing using Apache Spark
  Spark Streaming running in background

Step 3: Anomaly Detection

  Attack Types
  ┌───────────┬────────┐
  │ DDoS      │ 13,428 │
  │ Malware   │ 13,307 │
  │ Intrusion │ 13,265 │
  └───────────┴────────┘

  Protocol Usage
  ┌──────┬────────┐
  │ ICMP │ 13,429 │
  │ UDP  │ 13,299 │
  │ TCP  │ 13,272 │
  └──────┴────────┘
```

---

## 📈 Grafana Dashboard

1. Open Grafana at [http://localhost:3000](http://localhost:3000)
2. Log in with:
   - **Username:** `admin`
   - **Password:** `admin`
3. Add an OpenSearch data source:
   - **URL:** `http://localhost:9200`
   - **Index name:** `cyberlogs`
   - **Time field:** `timestamp`

### Dashboard Panels

| Panel | Type | Description |
|---|---|---|
| **Attack Timeline** | Time-series | Visualization of cyber attacks over time |
| **Attack Type Distribution** | Pie chart | Breakdown of Malware, Intrusion, and DDoS |
| **Protocol Usage** | Bar chart | TCP, UDP, and ICMP traffic distribution |
| **Top Attacker IPs** | Table | Most active source IP addresses |

---

## 🗄️ Dataset

The pipeline processes a cybersecurity log dataset containing ~40,000 records with the following fields:

- `Timestamp`
- `Source IP Address`
- `Destination IP Address`
- `Protocol`
- `Attack Type`
- `Severity Level`
- `Network Segment`

---

## ✨ Features

- ⚡ Real-time log ingestion via Kafka
- 🔥 Distributed stream processing with Spark
- 🔍 Statistical anomaly detection
- 🗃️ Structured database storage in PostgreSQL
- 🔎 Searchable log indexing with OpenSearch
- 📊 Interactive security dashboards in Grafana

---

## 🔮 Future Improvements

- [ ] Machine learning-based anomaly detection
- [ ] Real-time alerting system
- [ ] Geo-location attack visualization
- [ ] Integration with enterprise SIEM tools

---

