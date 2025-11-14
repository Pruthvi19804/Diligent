"""
Generate sales report by joining products, sellers, shipments, and payments tables.
Exports result to seller_sales_report.csv
"""

import pandas as pd
import sqlite3

# Database file name
DB_FILE = 'ecom_system.db'

# Connect to SQLite database
conn = sqlite3.connect(DB_FILE)

print("=" * 60)
print("Generating Seller Sales Report...")
print("=" * 60)

# SQL Query to join tables and aggregate data
# First aggregate shipments by seller-product, then join with aggregated payments by seller
sql_query = """
WITH shipment_agg AS (
    SELECT 
        s.seller_id,
        s.seller_name,
        p.product_id,
        p.product_name,
        SUM(sh.quantity_shipped) AS total_quantity_shipped,
        COUNT(DISTINCT sh.shipment_id) AS number_of_shipments
    FROM 
        sellers s
        INNER JOIN products p ON s.seller_id = p.seller_id
        INNER JOIN shipments sh ON p.product_id = sh.product_id
    GROUP BY 
        s.seller_id, s.seller_name, p.product_id, p.product_name
),
payment_agg AS (
    SELECT 
        seller_id,
        SUM(amount) AS total_revenue
    FROM 
        payments
    WHERE 
        status = 'Completed'
    GROUP BY 
        seller_id
)
SELECT 
    sa.seller_name,
    sa.product_name,
    sa.total_quantity_shipped,
    COALESCE(pa.total_revenue, 0) AS total_revenue,
    sa.number_of_shipments
FROM 
    shipment_agg sa
    LEFT JOIN payment_agg pa ON sa.seller_id = pa.seller_id
ORDER BY 
    total_revenue DESC
"""

print("\nExecuting SQL query...")
print("-" * 60)

# Execute query and load into DataFrame
df_report = pd.read_sql_query(sql_query, conn)

# Close connection
conn.close()

# Export to CSV
output_file = 'seller_sales_report.csv'
df_report.to_csv(output_file, index=False)

print(f"\n✓ Report generated successfully!")
print(f"  Output file: {output_file}")
print(f"  Total rows: {len(df_report)}")
print("\nPreview of report (top 10 rows):")
print("-" * 60)
print(df_report.head(10).to_string(index=False))

print("\n" + "=" * 60)
print("Report Summary:")
print("=" * 60)
print(f"Total sellers in report: {df_report['seller_name'].nunique()}")
print(f"Total products in report: {df_report['product_name'].nunique()}")
print(f"Total revenue: ${df_report['total_revenue'].sum():,.2f}")
print(f"Total quantity shipped: {df_report['total_quantity_shipped'].sum():,}")
print("=" * 60)

