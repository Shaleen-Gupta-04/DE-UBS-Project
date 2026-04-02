from pyspark.sql import SparkSession
from pyspark.sql.functions import try_to_date, col

# starting the spark session
spark = (
    SparkSession.builder
    .appName("DE PET PROJECT")
    .getOrCreate()
)

# reading data in its raw form
try: 
    df_raw = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv("data/raw/")
    )
except Exception as e:
    print(f"Error: {e}")
else:
    print("Raw read completed successfully!!!")

# writing data to bronze layer in parquet format with 2 partitions (see .coalesce)
# try:
#     df_raw.coalesce(2).write.mode("overwrite").parquet("data/bronze/")
# except Exception as e:
#     print(f"Error: {e}")
# else:
#     print("Bronze write completed successfully!!!")

# Raw data column wise cleansing for Seilver Layer...
# df_silver = df_raw.withColumn("Transaction_Date", col("Transaction_Date").cast("date")) #(wrong. assumes correct date format)

# Column 1: Transaction_ID
df_silver = df_raw.filter(col("Transaction_ID").isNotNull())
df_silver = df_silver.drop_duplicates(["Transaction_ID"])
print(df_silver.schema["Transaction_ID"].dataType)

# Column 2: Transaction_Date
df_silver = df_raw.withColumn(
    "Transaction_Date",
    try_to_date("Transaction_Date", "yyyy-MM-dd")
)
df_silver = df_silver.filter(col("Transaction_Date").isNotNull())



