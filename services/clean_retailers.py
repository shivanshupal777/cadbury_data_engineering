import numpy as np
import pandas as pd


def clean_retailers(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()

    text_columns = [
        "retailer_id",
        "retailer_name",
        "retailer_type",
        "city",
        "state",
        "region",
        "contact_number",
        "registration_date",
        "status"
    ]
    for col in text_columns:
        df[col] = df[col].astype("object")
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()
        df[col] = df[col].replace("", np.nan)

    df["retailer_id"] = df["retailer_id"].str.upper()
    df["retailer_name"] = df["retailer_name"].str.title()
    df["retailer_type"] = df["retailer_type"].fillna("Retailer").str.title()
    df["city"] = df["city"].str.title()
    df["state"] = df["state"].str.title()
    df["region"] = df["region"].str.title()
    df["status"] = df["status"].fillna("Active").str.title()

    df["registration_date"] = pd.to_datetime(
        df["registration_date"],
        errors="coerce"
    )

    print("Cleaned retailers data")
    return df
