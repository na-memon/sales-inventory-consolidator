import os
import pandas as pd

os.makedirs("raw_exports", exist_ok=True)
os.makedirs("output", exist_ok=True)

# 1. Messy Shopify export
shopify_df = pd.DataFrame({
    "Order_ID": ["SH-1001", "SH-1002", "SH-1003", "SH-1004", "SH-1003"],  # includes 1 duplicate row
    "Order_Date": ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-03"],
    "Product_SKU": ["sku-001", "SKU-002", "SKU-003", "SKU-001", "SKU-003"],  # inconsistent lowercase
    "Qty_Sold": [2, 1, 5, 3, 5],
    "Total_USD": ["$50.00", "$35.00", "$100.00", "$75.00", "$100.00"]  # dollar signs as text
})
shopify_df.to_csv("raw_exports/shopify_sales.csv", index=False)

# 2. Messy Amazon export (different column headers and date format)
amazon_df = pd.DataFrame({
    "amazon-order-id": ["AMZ-901", "AMZ-902", "AMZ-903"],
    "purchase-date": ["12/01/2026", "12/03/2026", "12/05/2026"],
    "sku": ["SKU-002", "SKU-004", "SKU-001"],
    "quantity": [4, 2, 6],
    "item-price": [140.00, 90.00, 150.00]
})
amazon_df.to_csv("raw_exports/amazon_sales.csv", index=False)

# 3. Inventory Master file
inventory_df = pd.DataFrame({
    "SKU": ["SKU-001", "SKU-002", "SKU-003", "SKU-004"],
    "Product_Name": ["Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "Laptop Stand"],
    "Stock_On_Hand": [15, 8, 25, 4],
    "Reorder_Level": [10, 6, 10, 5]
})
inventory_df.to_csv("raw_exports/inventory_master.csv", index=False)

print("Sample raw_exports CSV files created successfully!")