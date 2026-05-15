import sqlite3
import pandas as pd

def setup_database():
    # Connect to SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect('sales_database.db')
    cursor = conn.cursor()

    # Create Tables
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT,
        region TEXT,
        gender TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT,
        category TEXT,
        price REAL
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        sales_amount REAL,
        sale_date DATE
    )
    ''')
    
    conn.commit()

    # Load data from CSVs into pandas DataFrames
    print("Loading data from CSVs...")
    try:
        customers_df = pd.read_csv('customers.csv')
        products_df = pd.read_csv('products.csv')
        sales_df = pd.read_csv('sales.csv')
    except FileNotFoundError as e:
        print(f"Error: {e}. Please run generate_data.py first.")
        return

    # Basic Pandas Data Cleaning before insertion
    print("Cleaning sales data before DB insertion...")
    # 1. Remove duplicates
    initial_len = len(sales_df)
    sales_df.drop_duplicates(inplace=True)
    print(f"Removed {initial_len - len(sales_df)} duplicate rows.")
    
    # 2. Handle missing values (Drop rows with missing customer_id for integrity)
    initial_len = len(sales_df)
    sales_df.dropna(subset=['customer_id'], inplace=True)
    sales_df['customer_id'] = sales_df['customer_id'].astype(int)
    print(f"Removed {initial_len - len(sales_df)} rows with missing customer_id.")

    # Insert Data into SQLite tables
    print("Inserting data into SQLite database...")
    customers_df.to_sql('customers', conn, if_exists='replace', index=False)
    products_df.to_sql('products', conn, if_exists='replace', index=False)
    sales_df.to_sql('sales', conn, if_exists='replace', index=False)

    print("Database setup and data insertion complete.")
    conn.close()

if __name__ == "__main__":
    setup_database()
