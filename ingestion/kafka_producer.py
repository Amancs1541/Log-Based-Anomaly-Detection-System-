from kafka import KafkaProducer
import pandas as pd
import json
import time

# Create Kafka producer
producer = KafkaProducer(
    bootstrap_servers="127.0.0.1:9092",
    api_version=(0, 10, 1),
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Load dataset
df = pd.read_csv("data/cybersecurity_attacks.csv")

print("Step 1: Sending logs to Kafka...\n")

printed = False
count = 0

for _, row in df.iterrows():

    log = row.to_dict()

    # send to Kafka topic
    producer.send("cyber_logs", log)

    count += 1

    # print only the first log for demonstration
    if not printed:
        print(
            f"Sample log sent: [Time: {log['Timestamp']}] "
            f"{log['Source IP Address']} → {log['Destination IP Address']} "
            f"Protocol={log['Protocol']} "
            f"Attack={log['Attack Type']}"
        )
        printed = True

    # small delay to simulate streaming
    time.sleep(0.001)

# ensure all messages are sent
producer.flush()

print(f"\nTotal logs sent to Kafka: {count}")
print("Kafka ingestion completed successfully.\n")