import os
import sqlite3
import pandas as pd
import numpy as np

def clean_superstore_data(input_path: str, output_csv: str, output_db: str):
    """
    Reproducible data cleaning pipeline for Superstore Sales dataset.
    """
    print(f"Loading raw data from: {input_path}")
    df = pd.read_csv(input_path)
    initial_rows = len(df)
    print(f"Initial record count: {initial_rows}")

    # 1. Clean sales column
    print("Cleaning 'sales' column...")
    df['sales'] = df['sales'].astype(str).str.replace(',', '').astype(float)

    # 2. Parse dates cleanly
    print("Parsing dates ('order_date', 'ship_date')...")
    df['order_date'] = pd.to_datetime(df['order_date'], format='mixed', dayfirst=True)
    df['ship_date'] = pd.to_datetime(df['ship_date'], format='mixed', dayfirst=True)

    # 3. Derive analytical attributes
    print("Deriving calculated attributes...")
    df['shipping_days'] = (df['ship_date'] - df['order_date']).dt.days
    df['profit_margin'] = np.where(df['sales'] > 0, df['profit'] / df['sales'], 0.0)
    df['unit_price'] = np.where(df['quantity'] > 0, df['sales'] / df['quantity'], 0.0)
    df['order_year'] = df['order_date'].dt.year
    df['order_month'] = df['order_date'].dt.month
    df['order_quarter'] = df['order_date'].dt.quarter
    df['year_month'] = df['order_date'].dt.strftime('%Y-%m')

    # Convert dates to ISO string for clean storage in CSV / SQLite
    df['order_date_str'] = df['order_date'].dt.strftime('%Y-%m-%d')
    df['ship_date_str'] = df['ship_date'].dt.strftime('%Y-%m-%d')

    # Reorder columns logically
    column_order = [
        'order_id', 'order_date_str', 'ship_date_str', 'order_year', 'order_month', 'order_quarter', 'year_month',
        'ship_mode', 'shipping_days', 'customer_name', 'segment', 'state', 'country', 'market', 'region',
        'product_id', 'category', 'sub_category', 'product_name',
        'sales', 'quantity', 'unit_price', 'discount', 'profit', 'profit_margin', 'shipping_cost', 'order_priority'
    ]
    df_cleaned = df[column_order].rename(columns={
        'order_date_str': 'order_date',
        'ship_date_str': 'ship_date'
    })

    # Validation checks
    assert len(df_cleaned) == initial_rows, "Data loss occurred during cleaning!"
    assert df_cleaned['sales'].isnull().sum() == 0, "Null values found in sales!"
    assert (df_cleaned['shipping_days'] < 0).sum() == 0, "Negative shipping days detected!"

    # Save to Cleaned CSV
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    df_cleaned.to_csv(output_csv, index=False)
    print(f"Saved cleaned CSV to: {output_csv} ({len(df_cleaned)} rows)")

    # Load into SQLite Database
    os.makedirs(os.path.dirname(output_db), exist_ok=True)
    conn = sqlite3.connect(output_db)
    df_cleaned.to_sql('orders', conn, if_exists='replace', index=False)
    
    # Create indexes for optimized SQL queries
    cursor = conn.cursor()
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_order_date ON orders(order_date);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_category ON orders(category);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_customer ON orders(customer_name);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_market ON orders(market);")
    conn.commit()
    conn.close()
    print(f"Successfully loaded database: {output_db} (table: orders)")

if __name__ == "__main__":
    clean_superstore_data(
        input_path="data/raw/SuperStoreOrders.csv",
        output_csv="data/cleaned/superstore_cleaned.csv",
        output_db="data/cleaned/superstore.db"
    )
