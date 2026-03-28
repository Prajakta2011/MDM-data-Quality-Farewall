# Step 1: Data Generation (The "Messy" Sources)

Before we can clean data, we need sample data that mimics real-world inconsistencies. This is handled by `generate_messy_data.py`.

## What it does:
The script creates three distinct CSV files, each representing a different department's data source:

1.  **`crm_source.csv`**: Usually the most accurate (e.g., Sales department).
    - Example: `Prajakta Masal`, `9876543210`
2.  **`web_source.csv`**: Data from a website form, often messy or incomplete.
    - Example: `prajakta masal` (lowercase), `None` (missing phone)
3.  **`legacy_source.csv`**: Data from an old mainframe system with different column names.
    - Example: `Masal, Prajakta`, `+91 9876543210`

## Key Concept:
In a real project, these would be databases or API feeds. Here, we use Pandas to quickly mock them up to test our cleaning logic.
