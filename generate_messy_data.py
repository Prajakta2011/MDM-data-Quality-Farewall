import pandas as pd
import random

def generate_messy_customer_data():
    # CRM Data (Standardized)
    crm_data = [
        {'id': 'CRM001', 'name': 'Prajakta Masal', 'phone': '9876543210', 'email': 'prajakta@gmail.com', 'address': 'Pune, Maharashtra'},
        {'id': 'CRM002', 'name': 'Aditya Sharma', 'phone': '9822334455', 'email': 'aditya.s@outlook.com', 'address': 'Mumbai, MH'}
    ]

    # Web Data (Messy/Lower/No Phone)
    web_data = [
        {'id': 'WEB992', 'name': 'prajakta masal', 'phone': None, 'email': 'prajakta@gmail.com', 'address': 'pune, maharashtra, india'},
        {'id': 'WEB881', 'name': 'Adi Sharma', 'phone': '98223-34455', 'email': 'adityasharma@gmail.com', 'address': 'Mumbai'}
    ]

    # Legacy Data (Old Formats)
    legacy_data = [
        {'id': 'LEG_55', 'full_name': 'Masal, Prajakta', 'contact': '+91 9876543210', 'loc': 'Pune'},
        {'id': 'LEG_99', 'full_name': 'A. Sharma', 'contact': '9822334455', 'loc': 'Maharashtra'}
    ]

    pd.DataFrame(crm_data).to_csv('crm_source.csv', index=False)
    pd.DataFrame(web_data).to_csv('web_source.csv', index=False)
    pd.DataFrame(legacy_data).to_csv('legacy_source.csv', index=False)
    print("Generated 3 messy source files: crm_source.csv, web_source.csv, legacy_source.csv")

if __name__ == "__main__":
    generate_messy_customer_data()
