# Databricks notebook source
# MAGIC %md
# MAGIC # Data checks for the daily trip summary
# MAGIC
# MAGIC Each check is a SQL query that uses `assert_true`. If the condition is false,
# MAGIC the query fails with our message, this notebook fails, and so does the job task.
# MAGIC That stops bad data from being treated as good data.

# COMMAND ----------

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "cicd_dev")

catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
table = f"{catalog}.{schema}.daily_trip_summary"
print(f"Checking {table}")

# COMMAND ----------

checks = {
    "table is not empty":
        f"SELECT assert_true(count(*) > 0, 'daily_trip_summary is empty') FROM {table}",
    "every row has at least one trip":
        f"SELECT assert_true(count_if(trips <= 0) = 0, 'found rows with zero trips') FROM {table}",
    "fare bands are only low, medium or high":
        f"SELECT assert_true(count_if(fare_band NOT IN ('low', 'medium', 'high')) = 0, 'unexpected fare_band value') FROM {table}",
    "one row per day and fare band":
        f"SELECT assert_true(count(*) = count(DISTINCT trip_date, fare_band), 'duplicate trip_date + fare_band rows') FROM {table}",
}

for name, query in checks.items():
    spark.sql(query).collect()   # collect() makes the query actually run
    print(f"PASS  {name}")

print("All data checks passed")
