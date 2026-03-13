from opensearchpy import OpenSearch, helpers
import pandas as pd
import os

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
file_path = os.path.join(BASE_DIR, "data", "cybersecurity_attacks.csv")

# Connect to OpenSearch
client = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}]
)

# Load dataset
df = pd.read_csv(file_path)

# Convert Timestamp column to proper datetime format
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# Replace NaN values
df = df.fillna("")

actions = []

for _, row in df.iterrows():

    doc = {
        "timestamp": row["Timestamp"].isoformat(),
        "source_ip": str(row["Source IP Address"]),
        "destination_ip": str(row["Destination IP Address"]),
        "protocol": str(row["Protocol"]),
        "attack_type": str(row["Attack Type"])
    }

    actions.append({
        "_index": "cyberlogs",
        "_source": doc
    })

# Bulk insert into OpenSearch
helpers.bulk(client, actions)

print(f"{len(actions)} logs indexed successfully into OpenSearch.")