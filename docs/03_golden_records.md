# Step 3: Survivorship & Golden Records

This is the "Brain" of the MDM system. After cleaning the data, we have multiple versions of the same person. We need to create a **Golden Record** (the single best version of that person).

## The Process:

1.  **Entity Resolution**:
    - We use the **Email Address** as a "Unique ID" to link records across CRM and Web sources.

2.  **Survivorship Logic**:
    - We use a "Trust Score" approach. In this project, we prioritize the **CRM** data over **Web** data because sales data is usually verified.
    - Using PySpark's `first(col, ignorenulls=True)`, we pick the first non-null value for each field.

3.  **The Result**:
    - Even if the Web record is missing a phone number, the Golden Record will "survive" the phone number from the CRM record.
    - You end up with one clean, complete record per customer.

## Output:
The final result is saved as a **Parquet file**. Parquet is a high-performance data format used in modern "Data Lakes."
