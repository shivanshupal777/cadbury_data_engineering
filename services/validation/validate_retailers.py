import os
 
 
def validate_retailers(df):
    os.makedirs("data/cleaned", exist_ok=True)
    os.makedirs("data/rejected", exist_ok=True)
 
    df = df.copy()
 
    valid_id = df["retailer_id"].str.fullmatch(r"^R\d{3}$", na=False)
    valid_unique_id = ~df["retailer_id"].duplicated(keep="first")
    valid_name = df["retailer_name"].notna() & df["retailer_name"].ne("")
    valid_contact = df["contact_number"].str.fullmatch(r"^\d{10}$", na=False)
    valid_region = df["region"].isin(["North", "South", "East", "West"])
    valid_reg_date = df["registration_date"].notna()
    valid_city = df["city"].notna() & df["city"].ne("")
    valid_state = df["state"].notna() & df["state"].ne("")
 
    valid_condition = (
        valid_id &
        valid_unique_id &
        valid_name &
        valid_contact &
        valid_region &
        valid_reg_date &
        valid_city &
        valid_state
    )
 
    valid_df = df[valid_condition].copy()
    rejected_df = df[~valid_condition].copy()
 
    valid_df.to_csv("data/cleaned/cleaned_retailers.csv", index=False)
    rejected_df.to_csv("data/rejected/rejected_retailers.csv", index=False)
 
    print(f"Retailers -> Valid: {len(valid_df)}, Rejected: {len(rejected_df)}")
    return valid_df.reset_index(drop=True), rejected_df.reset_index(drop=True)
 