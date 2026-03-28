# MDM Data Quality Firewall: Workflow Overview

This folder contains a step-by-step breakdown of how the project works.

### The Pipeline:
1.  **Mock Data Creation** (`docs/01_source_data.md`): Simulates real-world messy data.
2.  **The Firewall** (`docs/02_standardization.md`): Uses PySpark to clean and format data.
3.  **Mastering** (`docs/03_golden_records.md`): Combines multiple records into one "Golden" version.

### How to Run:
1.  `python generate_messy_data.py`
2.  `python data_quality_firewall.py`

### Key Technologies:
- **Python**: Scripting and data generation.
- **Pandas**: Local data manipulation.
- **PySpark**: Large-scale data processing and transformation.
- **Parquet**: Efficient storage for analytical data.
