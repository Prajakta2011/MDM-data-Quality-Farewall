# Step 2: Standardization (The Firewall)

The "Firewall" logic is in `data_quality_firewall.py`. This is where we ensure all data looks the same before it enters the Master Data Management (MDM) system.

## Cleaning Steps:

1.  **Phone Number Formatting**:
    - We use `regexp_replace` to remove all non-numeric characters (like dashes, spaces, or "+91").
    - We then take only the last 10 digits to ensure a consistent format.

2.  **Text Standardization**:
    - **Names**: Converted to lowercase and trimmed of extra spaces (`lower(trim(col("name")))`).
    - **Emails/Addresses**: Also normalized to lowercase to prevent duplicates caused by case differences (e.g., `Prajakta@gmail.com` vs `prajakta@gmail.com`).

3.  **Adding Metadata**:
    - We add a `source_system` column (CRM or WEB) so we know where each record came from.

## Why use PySpark?
PySpark is used because in a production environment, you might be cleaning millions of rows. Spark handles this across many machines simultaneously.
