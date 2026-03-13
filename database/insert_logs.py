import psycopg2
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "data", "cybersecurity_attacks.csv")



conn = psycopg2.connect(
    database="cyberlogs",
    user="postgres",
    password="postgres",
    host="127.0.0.1",
    port="5432"
)

cursor = conn.cursor()

df = pd.read_csv(file_path)

for _, row in df.iterrows():

    cursor.execute(
        """
        INSERT INTO cyber_logs
        (source_ip, destination_ip, protocol, attack_type)
        VALUES (%s,%s,%s,%s)
        """,
        (
            row["Source IP Address"],
            row["Destination IP Address"],
            row["Protocol"],
            row["Attack Type"]
        )
    )

conn.commit()