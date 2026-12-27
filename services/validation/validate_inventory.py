import os
 
 
def validate_inventory(df, valid_products_df):
    os.makedirs("data/cleaned", exist_ok=True)
    os.makedirs("data/rejected", exist_ok=True)
 
    df = df.copy()
    available_stock = df["opening_stock"] + df["received_stock"]
 
    valid_unique_id = ~df["inventory_id"].duplicated(keep="first")
    valid_product_fk = df["product_id"].isin(valid_products_df["product_id"])
    valid_non_negative = (
        (df["opening_stock"] >= 0) &
        (df["received_stock"] >= 0) &
        (df["dispatched_stock"] >= 0) &
        (df["damaged_stock"] >= 0)
    )
    valid_warehouse = df["warehouse_name"].notna() & df["warehouse_name"].ne("")
    valid_reorder = df["reorder_level"] > 0
    valid_date = df["last_updated"].notna()
    valid_stock_balance = (df["dispatched_stock"] + df["damaged_stock"]) <= available_stock
 
    valid_condition = (
        valid_unique_id &
        valid_product_fk &
        valid_non_negative &
        valid_warehouse &
        valid_reorder &
        valid_date &
        valid_stock_balance
    )
 
    valid_df = df[valid_condition].copy()
    for col in ["opening_stock", "received_stock", "dispatched_stock", "damaged_stock", "reorder_level"]:
        valid_df[col] = valid_df[col].astype(int)
 
    rejected_df = df[~valid_condition].copy()
 
    valid_df.to_csv("data/cleaned/cleaned_inventory.csv", index=False)
    rejected_df.to_csv("data/rejected/rejected_inventory.csv", index=False)
 
    print(f"Inventory -> Valid: {len(valid_df)}, Rejected: {len(rejected_df)}")
    return valid_df.reset_index(drop=True), rejected_df.reset_index(drop=True)
 