# MDM Data Quality Firewall

This project demonstrates a simple Master Data Management (MDM) Data Quality Firewall using PySpark and Pandas. It standardizes, deduplicates, and creates "Golden Records" from multiple messy data sources.

## Project Structure

- `data_quality_firewall.py`: The main PySpark script for data cleaning, standardization, and survivorship logic.
- `generate_messy_data.py`: A script to generate sample messy data in CSV format for testing.

## Getting Started

### Prerequisites

- Python 3.x
- PySpark
- Pandas

### Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate messy source data:
   ```bash
   python generate_messy_data.py
   ```

3. Run the Data Quality Firewall:
   ```bash
   python data_quality_firewall.py
   ```

## Workflow

1. **Data Generation**: Creates CRM, Web, and Legacy source files with inconsistencies (case issues, formatting, missing values).
2. **Standardization**: Cleans phone numbers, emails, and names using PySpark.
3. **Entity Resolution**: Joins and deduplicates records across sources.
4. **Survivorship**: Applies business rules (e.g., trust CRM over Web) to create Golden Records.
5. **Output**: Saves the final Golden Records in Parquet format.
