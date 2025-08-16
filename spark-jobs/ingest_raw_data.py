from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType, TimestampType

DB_Url = "jdbc:postgres://postgres_dwh:5432/my_dwh"
DB_Properties = {
    "user": "user",
    "password": "password",
    "driver": "org.postgresql.Driver"
}
Transaction_csv_path = "/opt/spark-data/transactions_final.csv"

JAR_path = "/opt/spark-jars/postgresql-42.7.3.jar"

spark = (SparkSession.builder
         .appName("IngestToPostgresStage")
         .getOrCreate()
)

schema = StructType([
    StructField("tid", StringType(), True),
    StructField("cid", StringType(), True),
    StructField("pid", StringType(), True),
    StructField("quantity", IntegerType(), True),
    StructField("amount", DoubleType(), True),
    StructField("tdate", TimestampType(), True),
    StructField("channel", StringType(), True),
    StructField("payment_type", StringType(), True),
    StructField("locid", StringType(), True),
])

print("Reading raw transactions csv ...")
df = spark.read.csv(Transaction_csv_path, header=True, schema=schema)

print(f"Writing {df.count()} rows to staging table")

df.write.jdbc(
    url=DB_Url,
    table = "stage_transactions",
    mode="overwrite",
    properties=DB_Properties
)

print("Raw data ingestion to PostgreSQL staging table is completed!!")
spark.stop()