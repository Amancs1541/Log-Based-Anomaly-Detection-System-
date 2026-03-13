# run_pipeline.py

import subprocess
import time


def run_command(command, wait=True, silent=False):

    start_time = time.time()

    print("\n=================================================")
    print(f"Executing: {command}")
    print("=================================================\n")

    if silent:
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    else:
        process = subprocess.Popen(command, shell=True)

    if wait:
        process.wait()

    end_time = time.time()

    print(f"\nCompleted in {round(end_time - start_time, 2)} seconds\n")

    return process


print("\n=================================================")
print(" CYBERSECURITY LOG ANALYSIS PIPELINE STARTED ")
print("=================================================\n")


# STEP 1
print("Step 1: Log Ingestion into Kafka")
print("Sending cybersecurity logs from dataset to Kafka topic...\n")

run_command("python ingestion/kafka_producer.py")

print("Kafka ingestion completed successfully.")
print("All logs are now available in Kafka topic: cyber_logs")

time.sleep(2)


# STEP 2
print("\nStep 2: Real-Time Processing using Apache Spark")
print("Starting Spark Streaming job to consume logs from Kafka...\n")

spark_process = run_command(
    "spark-submit processing/spark_stream_processor.py",
    wait=False,
    silent=True
)

print("Spark Streaming is running in background.")
print("Logs are being processed in real-time.\n")

time.sleep(5)


# STEP 3
print("\nStep 3: Anomaly Detection")
print("Analyzing logs to identify suspicious activities...\n")

run_command("python anomaly/anomaly_detection.py")

print("Anomaly detection completed.")
print("Potential cybersecurity threats identified.\n")

time.sleep(2)


# STEP 4
print("\nStep 4: Storing Logs in PostgreSQL")
print("Saving processed logs into relational database...\n")

run_command("python database/insert_logs.py")

print("Logs successfully stored in PostgreSQL database.\n")

time.sleep(2)


# STEP 5
print("\nStep 5: Indexing Logs in OpenSearch")
print("Indexing logs to enable fast search and analytics...\n")

run_command("python search/opensearch_index.py")

print("Logs indexed successfully in OpenSearch.\n")

time.sleep(2)


# STEP 6
print("\n=================================================")
print(" PIPELINE EXECUTION COMPLETED ")
print("=================================================\n")

print("Visualization Dashboard is now available in Grafana.")
print("Access the dashboard at:")
print("http://localhost:3000\n")

print("The cybersecurity monitoring system is now fully operational.\n")


# Keep Spark running
try:
    spark_process.wait()
except KeyboardInterrupt:
    print("\nStopping Spark Streaming job...")
    spark_process.terminate()