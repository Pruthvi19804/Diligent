"""
Ingest CSV files into SQLite database.
Reads all 5 CSV files from /data folder and creates tables with proper schema.
"""

import pandas as pd
import sqlite3
import os

# Database file name
DB_FILE = 'ecom_system.db'

# Remove existing database if it exists (for clean runs)
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)
    print(f"Removed existing {DB_FILE}")

# Connect to SQLite database
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

print("=" * 60)
print("Ingesting data into SQLite database...")
print("=" * 60)

# ============================================================================
# 1. SELLERS TABLE
# ============================================================================
print("\n1. Processing sellers.csv...")
df_sellers = pd.read_csv('data/sellers.csv')
print(f"   Read {len(df_sellers)} rows")

# Create table with inferred types
df_sellers.to_sql('sellers', conn, if_exists='replace', index=False, 
                  dtype={
                      'seller_id': 'INTEGER PRIMARY KEY',
                      'seller_name': 'TEXT',
                      'contact_email': 'TEXT',
                      'city': 'TEXT',
                      'join_date': 'DATE'
                  })
print(f"   ✓ Created 'sellers' table")

# ============================================================================
# 2. PRODUCTS TABLE
# ============================================================================
print("\n2. Processing products.csv...")
df_products = pd.read_csv('data/products.csv')
print(f"   Read {len(df_products)} rows")

df_products.to_sql('products', conn, if_exists='replace', index=False,
                   dtype={
                       'product_id': 'INTEGER PRIMARY KEY',
                       'seller_id': 'INTEGER',
                       'product_name': 'TEXT',
                       'category': 'TEXT',
                       'price': 'REAL',
                       'stock_qty': 'INTEGER',
                       'FOREIGN KEY(seller_id)': 'REFERENCES sellers(seller_id)'
                   })
print(f"   ✓ Created 'products' table")

# ============================================================================
# 3. WAREHOUSES TABLE
# ============================================================================
print("\n3. Processing warehouses.csv...")
df_warehouses = pd.read_csv('data/warehouses.csv')
print(f"   Read {len(df_warehouses)} rows")

df_warehouses.to_sql('warehouses', conn, if_exists='replace', index=False,
                     dtype={
                         'warehouse_id': 'INTEGER PRIMARY KEY',
                         'location': 'TEXT',
                         'capacity': 'INTEGER',
                         'manager_name': 'TEXT'
                     })
print(f"   ✓ Created 'warehouses' table")

# ============================================================================
# 4. SHIPMENTS TABLE
# ============================================================================
print("\n4. Processing shipments.csv...")
df_shipments = pd.read_csv('data/shipments.csv')
print(f"   Read {len(df_shipments)} rows")

df_shipments.to_sql('shipments', conn, if_exists='replace', index=False,
                    dtype={
                        'shipment_id': 'INTEGER PRIMARY KEY',
                        'product_id': 'INTEGER',
                        'warehouse_id': 'INTEGER',
                        'ship_date': 'DATE',
                        'quantity_shipped': 'INTEGER',
                        'destination_city': 'TEXT',
                        'FOREIGN KEY(product_id)': 'REFERENCES products(product_id)',
                        'FOREIGN KEY(warehouse_id)': 'REFERENCES warehouses(warehouse_id)'
                    })
print(f"   ✓ Created 'shipments' table")

# ============================================================================
# 5. PAYMENTS TABLE
# ============================================================================
print("\n5. Processing payments.csv...")
df_payments = pd.read_csv('data/payments.csv')
print(f"   Read {len(df_payments)} rows")

df_payments.to_sql('payments', conn, if_exists='replace', index=False,
                   dtype={
                       'payment_id': 'INTEGER PRIMARY KEY',
                       'seller_id': 'INTEGER',
                       'amount': 'REAL',
                       'payment_date': 'DATE',
                       'payment_method': 'TEXT',
                       'status': 'TEXT',
                       'FOREIGN KEY(seller_id)': 'REFERENCES sellers(seller_id)'
                   })
print(f"   ✓ Created 'payments' table")

# ============================================================================
# PRINT ROW COUNTS
# ============================================================================
print("\n" + "=" * 60)
print("Row counts for each table:")
print("=" * 60)

tables = ['sellers', 'products', 'warehouses', 'shipments', 'payments']
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"  {table:15} : {count:>6} rows")

# Close connection
conn.close()

print("\n" + "=" * 60)
print(f"✓ Database '{DB_FILE}' created successfully!")
print("=" * 60)

