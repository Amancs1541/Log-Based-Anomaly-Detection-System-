import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "data", "cybersecurity_attacks.csv")

df = pd.read_csv(file_path)

# Detect suspicious IPs
ip_counts = df.groupby("Source IP Address").size()

suspicious_ips = ip_counts[ip_counts > 50]

print("Suspicious IPs:")
print(suspicious_ips)

# Detect attack distribution
attack_distribution = df["Attack Type"].value_counts()

print("Attack Types:")
print(attack_distribution)

# Detect protocol anomalies
protocol_counts = df["Protocol"].value_counts()

print("Protocol Usage:")
print(protocol_counts)