from pyspark.sql import SparkSession

# This configuration connects the job to the Spark master inside Docker
spark = (SparkSession.builder
         .appName("LocalDWHTest")
         .master("spark://spark-master:7077")
         .getOrCreate()
)

print("Spark Session created successfully!")

# Create a simple DataFrame
data = [("Alice", 1), ("Bob", 2), ("Charlie", 3)]
columns = ["name", "id"]
df = spark.createDataFrame(data, columns)

print("Sample DataFrame:")
df.show()

spark.stop()