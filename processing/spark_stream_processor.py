from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("CyberSecurityLogProcessing") \
    .getOrCreate()

df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "cyber_logs") \
    .load()

logs = df.selectExpr("CAST(value AS STRING)")

query = logs.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()