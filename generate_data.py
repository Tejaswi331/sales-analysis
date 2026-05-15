import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_sample_data():
    # 1. Generate Customers
    customers_data = []
    regions = ['North', 'South', 'East', 'West']
    genders = ['Male', 'Female', 'Other']
    for i in range(1, 51): # 50 customers
        customers_data.append({
            'customer_id': i,
            'customer_name': f'Customer_{i}',
            'region': random.choice(regions),
            'gender': random.choice(genders)
        })
    customers_df = pd.DataFrame(customers_data)
    customers_df.to_csv('customers.csv', index=False)
    print("Created customers.csv")

    # 2. Generate Products
    products_data = []
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports']
    for i in range(1, 21): # 20 products
        products_data.append({
            'product_id': i,
            'product_name': f'Product_{i}',
            'category': random.choice(categories),
            'price': round(random.uniform(10.0, 500.0), 2)
        })
    products_df = pd.DataFrame(products_data)
    products_df.to_csv('products.csv', index=False)
    print("Created products.csv")

    # 3. Generate Sales
    sales_data = []
    start_date = datetime(2023, 1, 1)
    for i in range(1, 501): # 500 sales transactions
        product = random.choice(products_data)
        quantity = random.randint(1, 5)
        sale_date = start_date + timedelta(days=random.randint(0, 365))
        
        # Introduce some dirty data for cleaning (missing values, duplicates)
        customer_id = random.randint(1, 50) if random.random() > 0.05 else None
        
        sales_data.append({
            'sale_id': i,
            'customer_id': customer_id,
            'product_id': product['product_id'],
            'quantity': quantity,
            'sales_amount': round(product['price'] * quantity, 2),
            'sale_date': sale_date.strftime('%Y-%m-%d')
        })
        
        # Add a few duplicates
        if random.random() < 0.02:
            sales_data.append(sales_data[-1])

    sales_df = pd.DataFrame(sales_data)
    sales_df.to_csv('sales.csv', index=False)
    print("Created sales.csv")

if __name__ == "__main__":
    generate_sample_data()
