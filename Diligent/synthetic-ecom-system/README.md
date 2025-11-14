# Synthetic E-commerce System

A Python project for generating synthetic e-commerce data and analyzing it using SQLite.

## Project Structure

```
synthetic-ecom-system/
├── data/                      # CSV data files (generated)
│   ├── sellers.csv
│   ├── products.csv
│   ├── warehouses.csv
│   ├── shipments.csv
│   └── payments.csv
├── generate_data.py          # Generate synthetic data
├── ingest_to_sqlite.py       # Ingest CSV data into SQLite
├── generate_report.py        # Generate sales report
├── ecom_system.db           # SQLite database (generated)
├── seller_sales_report.csv  # Sales report (generated)
├── requirements.txt
└── README.md
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Step 1: Generate Synthetic Data
```bash
python generate_data.py
```
This creates 5 CSV files in the `data/` folder:
- `sellers.csv` - 100 sellers
- `products.csv` - 500 products
- `warehouses.csv` - 20 warehouses
- `shipments.csv` - 1000 shipments
- `payments.csv` - 500 payments

### Step 2: Ingest Data into SQLite
```bash
python ingest_to_sqlite.py
```
This creates `ecom_system.db` with all tables and data.

### Step 3: Generate Sales Report
```bash
python generate_report.py
```
This generates `seller_sales_report.csv` with aggregated sales data.

## Database Schema

- **sellers**: seller_id (PK), seller_name, contact_email, city, join_date
- **products**: product_id (PK), seller_id (FK), product_name, category, price, stock_qty
- **warehouses**: warehouse_id (PK), location, capacity, manager_name
- **shipments**: shipment_id (PK), product_id (FK), warehouse_id (FK), ship_date, quantity_shipped, destination_city
- **payments**: payment_id (PK), seller_id (FK), amount, payment_date, payment_method, status

## Report

The sales report (`seller_sales_report.csv`) includes:
- seller_name
- product_name
- total_quantity_shipped
- total_revenue
- number_of_shipments

Sorted by total_revenue in descending order.

