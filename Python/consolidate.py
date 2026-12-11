import pandas as pd
from openpyxl.styles import Font, PatternFill

# 1. Load raw files
shopify = pd.read_csv("raw_exports/shopify_sales.csv")
amazon = pd.read_csv("raw_exports/amazon_sales.csv")
inventory = pd.read_csv("raw_exports/inventory_master.csv")

# 2. Standardize Shopify columns and formats
shopify_clean = pd.DataFrame({
    "Channel": "Shopify",
    "Order_ID": shopify["Order_ID"].astype(str).str.strip(),
    "Order_Date": pd.to_datetime(shopify["Order_Date"]),
    "SKU": shopify["Product_SKU"].astype(str).str.strip().str.upper(),
    "Qty": pd.to_numeric(shopify["Qty_Sold"]),
    "Revenue_USD": shopify["Total_USD"].astype(str).str.replace("$", "", regex=False).astype(float)
})

# 3. Standardize Amazon columns and formats
amazon_clean = pd.DataFrame({
    "Channel": "Amazon",
    "Order_ID": amazon["amazon-order-id"].astype(str).str.strip(),
    "Order_Date": pd.to_datetime(amazon["purchase-date"]),
    "SKU": amazon["sku"].astype(str).str.strip().str.upper(),
    "Qty": pd.to_numeric(amazon["quantity"]),
    "Revenue_USD": pd.to_numeric(amazon["item-price"])
})

# 4. Merge channels & remove duplicate Order_IDs
all_sales = pd.concat([shopify_clean, amazon_clean], ignore_index=True)
all_sales = all_sales.drop_duplicates(subset=["Channel", "Order_ID"]).sort_values("Order_Date")

# 5. Summarize sales by SKU and merge with Inventory Master
sku_sales = all_sales.groupby("SKU", as_index=False).agg(
    Units_Sold=("Qty", "sum"),
    Total_Revenue_USD=("Revenue_USD", "sum")
)

inventory["SKU"] = inventory["SKU"].astype(str).str.strip().str.upper()
inventory_report = pd.merge(inventory, sku_sales, on="SKU", how="left").fillna({"Units_Sold": 0, "Total_Revenue_USD": 0.0})
inventory_report["Units_Sold"] = inventory_report["Units_Sold"].astype(int)
inventory_report["Remaining_Stock"] = inventory_report["Stock_On_Hand"] - inventory_report["Units_Sold"]

def get_stock_status(row: pd.Series) -> str:
    if row["Remaining_Stock"] <= row["Reorder_Level"]:
        return "LOW STOCK - REORDER"
    return "OK"

inventory_report["Stock_Status"] = inventory_report.apply(get_stock_status, axis=1)

# 6. Channel summary KPI table
channel_summary = all_sales.groupby("Channel", as_index=False).agg(
    Total_Orders=("Order_ID", "count"),
    Total_Units=("Qty", "sum"),
    Total_Revenue_USD=("Revenue_USD", "sum")
)

# 7. Export to a formatted multi-sheet Excel report
output_path = "output/Consolidated_Sales_Inventory_Report.xlsx"
with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    channel_summary.to_excel(writer, sheet_name="Executive_Summary", index=False)  # pyright: ignore[reportUnknownMemberType]
    inventory_report.to_excel(writer, sheet_name="Inventory_Status", index=False)  # pyright: ignore[reportUnknownMemberType]
    all_sales.to_excel(writer, sheet_name="All_Cleaned_Sales", index=False)  # pyright: ignore[reportUnknownMemberType]

    # Highlight LOW STOCK rows in light red on Inventory_Status tab
    ws = writer.sheets["Inventory_Status"]
    red_fill = PatternFill(start_color="F4CCCC", end_color="F4CCCC", fill_type="solid")
    bold_font = Font(bold=True)

    for cell in ws[1]:
        cell.font = bold_font

    status_col_idx = list(inventory_report.columns).index("Stock_Status") + 1
    for row_idx in range(2, ws.max_row + 1):
        if ws.cell(row=row_idx, column=status_col_idx).value == "LOW STOCK - REORDER":
            for col_idx in range(1, ws.max_column + 1):
                ws.cell(row=row_idx, column=col_idx).fill = red_fill

print(f"Report generated successfully: {output_path}")