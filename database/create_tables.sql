CREATE TABLE cyber_logs (

id SERIAL PRIMARY KEY,
timestamp TIMESTAMP,
source_ip VARCHAR(50),
destination_ip VARCHAR(50),
protocol VARCHAR(20),
port INT,
attack_type VARCHAR(50),
log_source VARCHAR(50)

);

-- Logs table
CREATE TABLE logs (
    log_id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    source_ip VARCHAR(50),
    destination_ip VARCHAR(50),
    protocol VARCHAR(20),
    attack_type VARCHAR(50),
    severity VARCHAR(20)
);

-- Network Activity table
CREATE TABLE network_activity (
    activity_id SERIAL PRIMARY KEY,
    log_id INT REFERENCES logs(log_id),
    source_ip VARCHAR(50),
    destination_ip VARCHAR(50),
    protocol VARCHAR(20),
    port INT
);

-- Anomalies table
CREATE TABLE anomalies (
    anomaly_id SERIAL PRIMARY KEY,
    log_id INT REFERENCES logs(log_id),
    anomaly_type VARCHAR(50),
    anomaly_score FLOAT,
    severity VARCHAR(20),
    detected_at TIMESTAMP
);

-- Attack Types table
CREATE TABLE attack_types (
    attack_type_id SERIAL PRIMARY KEY,
    attack_name VARCHAR(50),
    description TEXT
);