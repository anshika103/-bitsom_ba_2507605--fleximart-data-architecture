import pandas as pd
from sqlalchemy import create_engine
import re

# --- CONFIGURATION ---
# Replace 'your_password' with the password you used for pgAdmin
DB_URL = "postgresql://postgres:ranjan@localhost:5432/fleximart_db"

def clean_phone(phone):
    """Standardize phone formats to +91-XXXXXXXXXX"""
    if pd.isna(phone): return None
    digits = re.sub(r'\D', '', str(phone))
    return f"+91-{digits[-10:]}" if len(digits) >= 10 else None

def run_etl():
    engine = create_engine(DB_URL)
    report_lines = ["FLEXIMART DATA QUALITY REPORT\n" + "="*29 + "\n"]
    
    try:
        # --- 1. EXTRACT ---
        print("Reading CSV files...")
        cust_df = pd.read_csv('customers_raw.csv')
        prod_df = pd.read_csv('products_raw.csv')
        sales_df = pd.read_csv('sales_raw.csv')

        datasets = [('Customers', cust_df, 'customers'), 
                    ('Products', prod_df, 'products'), 
                    ('Sales', sales_df, 'orders')]

        for name, df, table_name in datasets:
            initial_count = len(df)
            missing_vals = df.isnull().sum().sum()
            
            # --- 2. TRANSFORM ---
            df.drop_duplicates(inplace=True)
            dupes_removed = initial_count - len(df)

            if table_name == 'customers':
                df['phone'] = df['phone'].apply(clean_phone)
                df['email'] = df['email'].fillna('unknown@fleximart.com')
            elif table_name == 'products':
                df['category'] = df['category'].str.title().str.strip()
                # Use errors='ignore' in case 'stock' column is already named stock_quantity
                df.rename(columns={'stock': 'stock_quantity'}, inplace=True, errors='ignore')
                df['stock_quantity'] = df['stock_quantity'].fillna(0)
            elif table_name == 'orders':
                # Check for possible date column names to avoid 'order_date' error
                date_col = next((c for c in ['sale_date', 'order_date', 'date'] if c in df.columns), None)
                if date_col:
                    df['order_date'] = pd.to_datetime(df[date_col], errors='coerce').dt.date
                else:
                    print(f"Warning: No date column found in {name}")
                
                # Add a default status for the orders table schema
                if 'status' not in df.columns:
                    df['status'] = 'Completed'

            # --- 3. LOAD ---
            # Using 'replace' for Task 1.1 to ensure tables match your data exactly
            df.to_sql(table_name, engine, if_exists='replace', index=False)
            
            report_lines.append(
                f"File: {name}_raw.csv\n"
                f"- Number of records processed: {initial_count}\n"
                f"- Number of duplicates removed: {dupes_removed}\n"
                f"- Number of missing values handled: {missing_vals}\n"
                f"- Number of records loaded successfully: {len(df)}\n\n"
            )

        # --- 4. GENERATE DELIVERABLE REPORT ---
        with open("data_quality_report.txt", "w") as f:
            f.writelines(report_lines)
            
        print("Success! Data loaded and data_quality_report.txt generated.")

    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    run_etl()
