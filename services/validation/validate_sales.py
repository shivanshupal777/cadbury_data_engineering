import os
import pandas as pd
 
 
def validate_sales(df, valid_products_df, valid_retailers_df):
    os.makedirs("data/cleaned", exist_ok=True)
    os.makedirs("data/rejected", exist_ok=True)
 
    df = df.copy()
    today = pd.Timestamp.today().normalize()
 
    valid_unique_id = ~df["sales_id"].duplicated(keep="first")
    valid_product_fk = df["product_id"].isin(valid_products_df["product_id"])
    valid_retailer_fk = df["retailer_id"].isin(valid_retailers_df["retailer_id"])
    valid_quantity = df["quantity"] > 0
    valid_unit_price = df["unit_price"] > 0
    valid_discount = df["discount_percentage"].between(0, 100)
    valid_date = df["sales_date"].notna()
    valid_not_future = df["sales_date"] <= today
    valid_payment_mode = df["payment_mode"].isin(["Cash", "UPI", "Card", "Credit"])
    valid_payment_status = df["payment_status"].isin(["Paid", "Pending"])
 
    valid_condition = (
        valid_unique_id &
        valid_product_fk &
        valid_retailer_fk &
        valid_quantity &
        valid_unit_price &
        valid_discount &
        valid_date &
        valid_not_future &
        valid_payment_mode &
        valid_payment_status
    )
 
    valid_df = df[valid_condition].copy()
    valid_df["quantity"] = valid_df["quantity"].astype(int)
 
    rejected_df = df[~valid_condition].copy()
 
    valid_df.to_csv("data/cleaned/cleaned_sales.csv", index=False)
    rejected_df.to_csv("data/rejected/rejected_sales.csv", index=False)
 
    print(f"Sales -> Valid: {len(valid_df)}, Rejected: {len(rejected_df)}")
    return valid_df.reset_index(drop=True), rejected_df.reset_index(drop=True)
 