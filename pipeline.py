from pyspark.sql import SparkSession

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

# writing data to bronze layer in parquet format
try:
    df_raw.coalesce(2).write.mode("overwrite").parquet("data/bronze/")

except Exception as e:
    print(f"Error: {e}")

else:
    print("Bronze write completed successfully!!!")

# 