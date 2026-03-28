from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, regexp_replace, trim, when, lit, coalesce

def create_spark_session():
    return SparkSession.builder.appName("MDMDataQualityFirewall").getOrCreate()

def standardize_phone(phone_col):
    """Clean phone numbers to 10-digit numeric format."""
    return regexp_replace(phone_col, "[^0-9]", "")[-10:]

def process_data_quality():
    spark = create_spark_session()

    # 1. Load Sources
    crm_df = spark.read.csv('crm_source.csv', header=True)
    web_df = spark.read.csv('web_source.csv', header=True)
    legacy_df = spark.read.csv('legacy_source.csv', header=True)

    # 2. Standardization Logic
    crm_clean = crm_df.select(
        col("id").alias("source_id"),
        lit("CRM").alias("source_system"),
        lower(trim(col("name"))).alias("clean_name"),
        standardize_phone(col("phone")).alias("clean_phone"),
        lower(trim(col("email"))).alias("clean_email"),
        lower(trim(col("address"))).alias("clean_address")
    )

    web_clean = web_df.select(
        col("id").alias("source_id"),
        lit("WEB").alias("source_system"),
        lower(trim(col("name"))).alias("clean_name"),
        standardize_phone(col("phone")).alias("clean_phone"),
        lower(trim(col("email"))).alias("clean_email"),
        lower(trim(col("address"))).alias("clean_address")
    )

    # 3. Join & Deduplicate (Entity Resolution)
    # Simple join on email as the 'Unique Entity ID'
    unified_df = crm_clean.unionByName(web_clean)

    # 4. Survivorship (Creating Golden Records)
    # Preference: CRM data is more trusted than Web data
    golden_records = unified_df.groupBy("clean_email").agg(
        first("clean_name", ignorenulls=True).alias("golden_name"),
        first("clean_phone", ignorenulls=True).alias("golden_phone"),
        first("clean_address", ignorenulls=True).alias("golden_address")
    )

    print("--- PRE-PROCESSED GOLDEN RECORDS ---")
    golden_records.show()

    # 5. Output for MDM ingestion
    golden_records.write.mode("overwrite").parquet("golden_records_output")
    print("Golden Records saved to golden_records_output")

if __name__ == "__main__":
    from pyspark.sql.functions import first
    process_data_quality()
