import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Analysis Dashboard")
st.markdown("Interactive dashboard built using Streamlit, Pandas, and SQLite.")

@st.cache_data
def load_data():
    conn = sqlite3.connect('sales_database.db')
    
    # Total Sales
    total_sales = pd.read_sql_query("SELECT SUM(sales_amount) AS total FROM sales", conn)['total'].iloc[0]
    
    # Full dataset
    df = pd.read_sql_query('''
        SELECT s.sale_date, s.quantity, s.sales_amount, 
               p.product_name, p.category, c.region 
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        JOIN customers c ON s.customer_id = c.customer_id
    ''', conn)
    
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    df['month'] = df['sale_date'].dt.strftime('%Y-%m')
    
    conn.close()
    return total_sales, df

try:
    total_sales, df = load_data()
    
    # Key Metrics
    st.header("Key Metrics")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"${total_sales:,.2f}")
    col2.metric("Total Transactions", f"{len(df):,}")
    col3.metric("Average Order Value", f"${df['sales_amount'].mean():,.2f}")
    
    st.divider()
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Monthly Revenue")
        monthly = df.groupby('month')['sales_amount'].sum().reset_index()
        fig, ax = plt.subplots()
        sns.barplot(data=monthly, x='month', y='sales_amount', palette='viridis', ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)
        
    with col2:
        st.subheader("Revenue by Category")
        cat_sales = df.groupby('category')['sales_amount'].sum()
        fig, ax = plt.subplots()
        ax.pie(cat_sales, labels=cat_sales.index, autopct='%1.1f%%', colors=sns.color_palette('pastel'))
        st.pyplot(fig)
        
    st.divider()
    
    st.subheader("Regional Performance")
    reg_sales = df.groupby('region')['sales_amount'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.barplot(data=reg_sales, x='region', y='sales_amount', palette='magma', ax=ax)
    st.pyplot(fig)
    
except Exception as e:
    st.error(f"Error loading data. Make sure you have run generate_data.py and db_setup.py. Detail: {e}")
