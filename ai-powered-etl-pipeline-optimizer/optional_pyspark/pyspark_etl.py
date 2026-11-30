from pathlib import Path
from pyspark.sql import SparkSession, functions as F

ROOT = Path(__file__).resolve().parents[1]
source = str(ROOT / "data" / "raw" / "sales.csv")
target = str(ROOT / "output" / "pyspark_sales")

spark = SparkSession.builder.appName("ETL-Pipeline-Optimizer-Demo").getOrCreate()
df = spark.read.option("header", True).option("inferSchema", True).csv(source)

clean = (
    df.withColumn("order_date", F.to_date("order_date"))
      .withColumn("quantity", F.col("quantity").cast("integer"))
      .withColumn("unit_price", F.col("unit_price").cast("double"))
      .dropDuplicates(["order_id"])
      .filter(F.col("order_id").isNotNull())
      .filter(F.col("quantity") > 0)
      .filter(F.col("unit_price") >= 0)
      .withColumn("sales_amount", F.col("quantity") * F.col("unit_price"))
      .withColumn("order_year", F.year("order_date"))
      .withColumn("order_month", F.month("order_date"))
)
clean.write.mode("overwrite").option("header", True).csv(target)
print(f"Processed {clean.count()} rows into {target}")
spark.stop()
