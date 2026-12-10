# Databricks notebook source
# MAGIC %md
# MAGIC # Build the daily trip summary
# MAGIC
# MAGIC Reads the sample taxi trips and writes one row per day and fare band to
# MAGIC `<catalog>.<schema>.daily_trip_summary`.
# MAGIC
# MAGIC The catalog and schema come from two widgets. When a job runs this notebook,
# MAGIC the job parameters fill the widgets in, so the same notebook can write to
# MAGIC dev, staging or prod.

# COMMAND ----------

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "cicd_dev")

catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
target_table = f"{catalog}.{schema}.daily_trip_summary"
print(f"This run writes to {target_table}")

# COMMAND ----------

# The business rules live in src/transforms.py, so they can be unit tested.
# Registering them as UDFs (user-defined functions) lets SQL call them.
from transforms import fare_bucket, is_valid_trip

spark.udf.register("fare_bucket", fare_bucket, "string")
spark.udf.register("is_valid_trip", is_valid_trip, "boolean")

# COMMAND ----------

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")

spark.sql(f"""
CREATE OR REPLACE TABLE {target_table} AS
SELECT
  to_date(tpep_pickup_datetime) AS trip_date,
  fare_bucket(fare_amount)      AS fare_band,
  count(*)                      AS trips,
  round(sum(fare_amount), 2)    AS total_fares
FROM samples.nyctaxi.trips
WHERE is_valid_trip(trip_distance, fare_amount)
GROUP BY ALL
""")

# COMMAND ----------

display(spark.table(target_table).orderBy("trip_date", "fare_band"))
