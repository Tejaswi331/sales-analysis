import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as plt_sns
import os

def run_analysis():
    if not os.path.exists('sales_database.db'):
        print("Database not found. Please run db_setup.py first.")
        return

    # Connect to DB
    conn = sqlite3.connect('sales_database.db')

    print("\n--- 1. SQL Query Analysis ---")
    
    # Query 1: Total Sales Revenue
    total_sales_query = "SELECT SUM(sales_amount) AS total_sales FROM sales;"
    total_sales = pd.read_sql_query(total_sales_query, conn)
    print(f"Total Sales Revenue: ${total_sales['total_sales'].iloc[0]:.2f}")

    # Query 2: Top Selling Products
    top_products_query = '''
        SELECT p.product_name, SUM(s.quantity) AS total_quantity, SUM(s.sales_amount) as total_revenue
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY s.product_id
        ORDER BY total_quantity DESC
        LIMIT 5;
    '''
    top_products = pd.read_sql_query(top_products_query, conn)
    print("\nTop 5 Selling Products:")
    print(top_products)

    # Query 3: Regional Sales Analysis
    regional_sales_query = '''
        SELECT c.region, SUM(s.sales_amount) AS total_revenue
        FROM sales s
        JOIN customers c ON s.customer_id = c.customer_id
        GROUP BY c.region
        ORDER BY total_revenue DESC;
    '''
    regional_sales = pd.read_sql_query(regional_sales_query, conn)
    print("\nRegional Sales Performance:")
    print(regional_sales)

    print("\n--- 2. Pandas & NumPy Analysis ---")
    
    # Load full joined dataset for detailed analysis
    full_data_query = '''
        SELECT s.sale_id, s.sale_date, s.quantity, s.sales_amount, 
               p.product_name, p.category, p.price,
               c.customer_name, c.region, c.gender
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        JOIN customers c ON s.customer_id = c.customer_id
    '''
    df = pd.read_sql_query(full_data_query, conn)
    
    # Data Conversion
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    df['month'] = df['sale_date'].dt.to_period('M')

    # NumPy calculations
    sales_amounts = df['sales_amount'].to_numpy()
    mean_sales = np.mean(sales_amounts)
    std_sales = np.std(sales_amounts)
    max_sale = np.max(sales_amounts)
    min_sale = np.min(sales_amounts)

    print(f"Average Sale Transaction Amount: ${mean_sales:.2f}")
    print(f"Standard Deviation of Sales: ${std_sales:.2f}")
    print(f"Max Sale Amount: ${max_sale:.2f}")
    print(f"Min Sale Amount: ${min_sale:.2f}")

    print("\n--- 3. Visualizations ---")
    os.makedirs('reports', exist_ok=True)
    
    # Plot 1: Monthly Revenue Report
    monthly_sales = df.groupby('month')['sales_amount'].sum().reset_index()
    monthly_sales['month'] = monthly_sales['month'].astype(str)
    
    plt.figure(figsize=(10, 6))
    plt_sns.barplot(data=monthly_sales, x='month', y='sales_amount', palette='viridis')
    plt.title('Monthly Revenue Report')
    plt.xlabel('Month')
    plt.ylabel('Total Sales ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('reports/monthly_revenue.png')
    plt.close()
    print("Saved: reports/monthly_revenue.png")

    # Plot 2: Sales by Category (Pie Chart)
    category_sales = df.groupby('category')['sales_amount'].sum()
    plt.figure(figsize=(8, 8))
    plt.pie(category_sales, labels=category_sales.index, autopct='%1.1f%%', startangle=140, colors=plt_sns.color_palette('pastel'))
    plt.title('Revenue by Product Category')
    plt.tight_layout()
    plt.savefig('reports/category_sales.png')
    plt.close()
    print("Saved: reports/category_sales.png")

    # Plot 3: Regional Sales (Bar Chart)
    plt.figure(figsize=(8, 5))
    plt_sns.barplot(data=regional_sales, x='region', y='total_revenue', palette='magma')
    plt.title('Total Revenue by Region')
    plt.xlabel('Region')
    plt.ylabel('Total Revenue ($)')
    plt.tight_layout()
    plt.savefig('reports/regional_sales.png')
    plt.close()
    print("Saved: reports/regional_sales.png")

    conn.close()
    print("\nAnalysis complete! Check the 'reports' folder for visual charts.")

if __name__ == "__main__":
    run_analysis()
