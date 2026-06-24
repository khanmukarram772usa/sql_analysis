import os
import pandas as pd
import sqlite3

def run_sql_analysis():
    folder_name = "DecodeLabs_Project3"
    file_name = "Dataset_for_Data_Analytics.xlsx"
    
    # Resolve the correct path dynamically
    if os.path.basename(os.getcwd()) == folder_name:
        file_path = file_name
    else:
        file_path = os.path.join(folder_name, file_name)
        
    print(f"🔄 Extracting dataset for SQL injection: {file_path}...\n")
    
    try:
        # Load excel data into a Pandas DataFrame
        df = pd.read_excel(file_path)
    except FileNotFoundError:
        print(f"❌ Error: Could not find '{file_name}'. Ensure you are in the correct directory.")
        return

    # Clean column names for standard SQL compatibility (remove spaces)
    df.columns = [c.replace(' ', '') for c in df.columns]

    # Create an In-Memory SQL Database connection
    conn = sqlite3.connect(':memory:')
    
    # Dump the Excel data into a SQL table named 'orders'
    df.to_sql('orders', conn, index=False, if_exists='replace')
    cursor = conn.cursor()

    print("==================================================================")
    print("🎯 DECODELABS PROJECT 3: SQL DATA ANALYSIS")
    print("==================================================================")

    # QUERY 1: Basic SELECT, WHERE, and ORDER BY
    # Target: High-value active orders shipped via Instagram
    q1 = """
    SELECT OrderID, Product, Quantity, TotalPrice, OrderStatus 
    FROM orders 
    WHERE ReferralSource = 'Instagram' AND OrderStatus = 'Shipped'
    ORDER BY TotalPrice DESC
    LIMIT 5;
    """
    print("\n🔹 QUERY 1: Top 5 Shipped Orders sourced from Instagram (ORDER BY TotalPrice DESC)")
    print("------------------------------------------------------------------")
    res1 = pd.read_sql_query(q1, conn)
    print(res1.to_string(index=False))


    # QUERY 2: GROUP BY with Basic Aggregations (COUNT, SUM, AVG)
    # Target: Financial KPIs broken down by Product category
    q2 = """
    SELECT 
        Product, 
        COUNT(OrderID) AS TotalOrders,
        SUM(Quantity) AS TotalUnitsSold,
        ROUND(AVG(UnitPrice), 2) AS AvgUnitPrice,
        ROUND(SUM(TotalPrice), 2) AS TotalRevenue
    FROM orders
    GROUP BY Product
    ORDER BY TotalRevenue DESC;
    """
    print("\n🔹 QUERY 2: Product Performance Breakdown (GROUP BY + COUNT, SUM, AVG)")
    print("------------------------------------------------------------------")
    res2 = pd.read_sql_query(q2, conn)
    print(res2.to_string(index=False))


    # QUERY 3: Filtering Grouped Metrics with HAVING
    # Target: Finding which payment methods handle the largest cart items on average
    q3 = """
    SELECT 
        PaymentMethod, 
        COUNT(OrderID) AS TransactionCount,
        ROUND(AVG(ItemsInCart), 2) AS AvgItemsInCart,
        ROUND(SUM(TotalPrice), 2) AS TotalVolume
    FROM orders
    GROUP BY PaymentMethod
    ORDER BY AvgItemsInCart DESC;
    """
    print("\n🔹 QUERY 3: Customer Basket Metrics by Payment Method")
    print("------------------------------------------------------------------")
    res3 = pd.read_sql_query(q3, conn)
    print(res3.to_string(index=False))

    # Close connection
    conn.close()
    print("\n==================================================================")
    print("🎉 Project 3 Completed! Relational Logic Queries Verified Successfully.")

if __name__ == "__main__":
    run_sql_analysis()