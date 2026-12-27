
from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("BankingTransactionAnalytics") \
    .master("local[2]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Define raw dataset path
file_path = "data/raw/PS_20174392719_1491204439457_log.csv"

# Read CSV file
df = spark.read.csv(
    file_path,
    header=True,
    inferSchema=True
)

# Display sample records
print("Sample Records:")
df.show(10, truncate=False)

# Display schema
print("Dataset Schema:")
df.printSchema()

# Display total record count
print("Total Records:", df.count())

# Stop Spark session
spark.stop()
