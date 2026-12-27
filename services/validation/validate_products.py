import os
 
 
def validate_products(df):
    os.makedirs("data/cleaned", exist_ok=True)
    os.makedirs("data/rejected", exist_ok=True)
 
    df = df.copy()
 
    valid_id = df["product_id"].str.fullmatch(r"^P\d{3}$", na=False)
    valid_unique_id = ~df["product_id"].duplicated(keep="first")
    valid_name = df["product_name"].notna() & df["product_name"].ne("")
    valid_weight = df["weight_grams"] > 0
    valid_cost = df["cost_price"] > 0
    valid_selling = df["selling_price"] >= df["cost_price"]
    valid_status = df["status"].isin(["Active", "Inactive"])
 
    valid_condition = (
        valid_id &
        valid_unique_id &
        valid_name &
        valid_weight &
        valid_cost &
        valid_selling &
        valid_status
    )
 
    valid_df = df[valid_condition].copy()
    valid_df["weight_grams"] = valid_df["weight_grams"].astype(int)
 
    rejected_df = df[~valid_condition].copy()
 
    valid_df.to_csv("data/cleaned/cleaned_products.csv", index=False)
    rejected_df.to_csv("data/rejected/rejected_products.csv", index=False)
 
    print(f"Products -> Valid: {len(valid_df)}, Rejected: {len(rejected_df)}")
    return valid_df.reset_index(drop=True), rejected_df.reset_index(drop=True)
 