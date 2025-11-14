"""
Generate synthetic e-commerce datasets using pandas and faker.
Creates 5 CSV files: sellers, products, warehouses, shipments, payments.
"""

import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta
import os

# Initialize Faker
fake = Faker()
Faker.seed(42)  # For reproducibility
random.seed(42)

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# ============================================================================
# 1. SELLERS.CSV
# ============================================================================
print("Generating sellers.csv...")
num_sellers = 100
sellers = []

for i in range(1, num_sellers + 1):
    sellers.append({
        'seller_id': i,
        'seller_name': fake.company(),
        'contact_email': fake.email(),
        'city': fake.city(),
        'join_date': fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
    })

df_sellers = pd.DataFrame(sellers)
df_sellers.to_csv('data/sellers.csv', index=False)
print(f"✓ Created sellers.csv with {len(df_sellers)} rows")
print(df_sellers.head())
print()

# ============================================================================
# 2. PRODUCTS.CSV
# ============================================================================
print("Generating products.csv...")
num_products = 500
categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 
              'Toys', 'Beauty', 'Automotive', 'Food & Beverages', 'Health']

products = []
for i in range(1, num_products + 1):
    products.append({
        'product_id': i,
        'seller_id': random.randint(1, num_sellers),
        'product_name': fake.catch_phrase(),
        'category': random.choice(categories),
        'price': round(random.uniform(10.0, 1000.0), 2),
        'stock_qty': random.randint(0, 500)
    })

df_products = pd.DataFrame(products)
df_products.to_csv('data/products.csv', index=False)
print(f"✓ Created products.csv with {len(df_products)} rows")
print(df_products.head())
print()

# ============================================================================
# 3. WAREHOUSES.CSV
# ============================================================================
print("Generating warehouses.csv...")
num_warehouses = 20
warehouses = []

for i in range(1, num_warehouses + 1):
    warehouses.append({
        'warehouse_id': i,
        'location': fake.city(),
        'capacity': random.randint(1000, 10000),
        'manager_name': fake.name()
    })

df_warehouses = pd.DataFrame(warehouses)
df_warehouses.to_csv('data/warehouses.csv', index=False)
print(f"✓ Created warehouses.csv with {len(df_warehouses)} rows")
print(df_warehouses.head())
print()

# ============================================================================
# 4. SHIPMENTS.CSV
# ============================================================================
print("Generating shipments.csv...")
num_shipments = 1000
shipments = []

start_date = datetime.now() - timedelta(days=365)

for i in range(1, num_shipments + 1):
    shipments.append({
        'shipment_id': i,
        'product_id': random.randint(1, num_products),
        'warehouse_id': random.randint(1, num_warehouses),
        'ship_date': fake.date_between(start_date=start_date, end_date='today').strftime('%Y-%m-%d'),
        'quantity_shipped': random.randint(1, 100),
        'destination_city': fake.city()
    })

df_shipments = pd.DataFrame(shipments)
df_shipments.to_csv('data/shipments.csv', index=False)
print(f"✓ Created shipments.csv with {len(df_shipments)} rows")
print(df_shipments.head())
print()

# ============================================================================
# 5. PAYMENTS.CSV
# ============================================================================
print("Generating payments.csv...")
num_payments = 500
payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer', 'Cash']
payment_statuses = ['Completed', 'Pending', 'Failed']

payments = []
start_date = datetime.now() - timedelta(days=365)

for i in range(1, num_payments + 1):
    payments.append({
        'payment_id': i,
        'seller_id': random.randint(1, num_sellers),
        'amount': round(random.uniform(50.0, 5000.0), 2),
        'payment_date': fake.date_between(start_date=start_date, end_date='today').strftime('%Y-%m-%d'),
        'payment_method': random.choice(payment_methods),
        'status': random.choice(payment_statuses)
    })

df_payments = pd.DataFrame(payments)
df_payments.to_csv('data/payments.csv', index=False)
print(f"✓ Created payments.csv with {len(df_payments)} rows")
print(df_payments.head())
print()

print("=" * 60)
print("All data files generated successfully!")
print("=" * 60)

