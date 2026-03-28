# MDM Data Quality Firewall: Full Project Explanation

This document provides a comprehensive, step-by-step breakdown of the Master Data Management (MDM) Data Quality Firewall project, including detailed code explanations.

---

## 1. Project Objective
The goal of this project is to simulate a "Data Quality Firewall" that sits between messy source systems and a Master Data Management (MDM) hub. It ensures that only clean, standardized, and deduplicated data (Golden Records) is ingested into the master system.

---

## 2. Step 1: Generating Messy Data (`generate_messy_data.py`)

In the real world, data comes from different departments (Sales, Web, Legacy) and never looks the same. We use this script to create that "messy" reality.

### Code Breakdown:
```python
crm_data = [
    {'id': 'CRM001', 'name': 'Prajakta Masal', 'phone': '9876543210', 'email': 'prajakta@gmail.com', 'address': 'Pune, Maharashtra'},
    # ...
]
web_data = [
    {'id': 'WEB992', 'name': 'prajakta masal', 'phone': None, 'email': 'prajakta@gmail.com', 'address': 'pune, maharashtra, india'},
    # ...
]
```
*   **The Inconsistency**: Notice how the CRM name is capitalized, while the Web name is lowercase. The Web data is also missing a phone number for the same person (`prajakta@gmail.com`).
*   **The Output**: The script uses Pandas (`to_csv`) to save these as `crm_source.csv`, `web_source.csv`, and `legacy_source.csv`.

---

## 3. Step 2: The Standardization Firewall (`data_quality_firewall.py`)

This is the core of the project. We use **PySpark** to process the data because it is built for large-scale data engineering.

### A. Phone Number Standardization
```python
def standardize_phone(phone_col):
    """Clean phone numbers to 10-digit numeric format."""
    return regexp_replace(phone_col, "[^0-9]", "")[-10:]
```
*   **Explanation**: This function uses a Regular Expression (`[^0-9]`) to find anything that *isn't* a number and removes it. Then, it slices the last 10 digits. This turns `+91 98765-43210` into `9876543210`.

### B. Cleaning and Formatting
```python
crm_clean = crm_df.select(
    col("id").alias("source_id"),
    lit("CRM").alias("source_system"),
    lower(trim(col("name"))).alias("clean_name"),
    standardize_phone(col("phone")).alias("clean_phone"),
    # ...
)
```
*   **`lower(trim(...))`**: This removes leading/trailing spaces and converts everything to lowercase so that `Prajakta` and `prajakta` match perfectly during deduplication.
*   **`lit("CRM")`**: We add a "literal" column so we can track which source system the data originally came from.

---

## 4. Step 3: Entity Resolution (Deduplication)

Once the data is clean, we need to link records that belong to the same person.

```python
unified_df = crm_clean.unionByName(web_clean)
```
*   **Explanation**: We stack the CRM data and the Web data into one large table. Since we standardized the columns earlier, they align perfectly.

---

## 5. Step 4: Survivorship & Golden Records

If we have two records for one person (one from CRM, one from Web), which one do we trust?

```python
golden_records = unified_df.groupBy("clean_email").agg(
    first("clean_name", ignorenulls=True).alias("golden_name"),
    first("clean_phone", ignorenulls=True).alias("golden_phone"),
    # ...
)
```
*   **`groupBy("clean_email")`**: We use the email address as the "Unique ID" to find all records for the same person.
*   **`first(..., ignorenulls=True)`**: This is the "Survivorship" logic. It picks the first valid (non-null) value it finds. Since we joined CRM data first, the system "trusts" CRM values more than Web values.
*   **Result**: If the CRM record has a phone but the Web record doesn't, the **Golden Record** will use the CRM phone.

---

## 6. Step 5: Final Output
```python
golden_records.write.mode("overwrite").parquet("golden_records_output")
```
*   **Explanation**: The final, perfect "Golden Records" are saved in **Parquet** format. Parquet is a compressed, columnar format used in modern Data Lakehouses (like Databricks or AWS S3) for high-speed analysis.

---

## Summary of the Data Flow:
1.  **Ingest**: Load messy CSVs.
2.  **Clean**: Remove symbols from phones, lowercase the text.
3.  **Match**: Link records using a common key (Email).
4.  **Merge**: Pick the best fields from each source (Survivorship).
5.  **Deliver**: Save the Golden Records for use by the business.
