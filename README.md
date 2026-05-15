# Sales Analysis System

This project is a Sales Analysis System using SQL (SQLite), Pandas, and NumPy, built to fulfill the provided Product Requirements Document (PRD).

## Project Structure

- `requirements.txt`: Contains the list of Python dependencies required to run the project.
- `generate_data.py`: A script to generate dummy sales data (Customers, Products, Sales) and export them as CSV files. It also introduces simulated "dirty data" (duplicates, missing values) to demonstrate data cleaning.
- `db_setup.py`: A script to create an SQLite database (`sales_database.db`), clean the data using Pandas (handling missing values, dropping duplicates), and insert the cleaned data into the database.
- `analysis.py`: The main analysis script. It connects to the SQLite database, performs SQL queries to gather business insights, uses Pandas for further manipulation, uses NumPy for statistical computations, and generates visual reports using Matplotlib and Seaborn.

## Setup Instructions

1. **Install Dependencies:**
   Install the required Python libraries using pip:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Dummy Data:**
   Run the data generation script to create `customers.csv`, `products.csv`, and `sales.csv`:
   ```bash
   python generate_data.py
   ```

3. **Set Up the Database:**
   Run the database setup script. This reads the CSVs, cleans the data, and stores it in `sales_database.db`:
   ```bash
   python db_setup.py
   ```

4. **Run Analysis and Generate Reports:**
   Run the analysis script to see console outputs of insights and generate visual charts (saved in the `reports/` folder):
   ```bash
   python analysis.py
   ```

## Generated Reports
After running `analysis.py`, a `reports/` directory will be created containing:
- `monthly_revenue.png`: A bar chart showing total sales per month.
- `category_sales.png`: A pie chart showing revenue distribution across product categories.
- `regional_sales.png`: A bar chart showing total revenue by customer region.
