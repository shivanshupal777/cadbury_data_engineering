import numpy as np
import pandas as pd


def clean_products(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()

    text_columns = [
        "product_id",
        "product_name",
        "category",
        "manufacturing_location",
        "status"
    ]
    for col in text_columns:
        df[col] = df[col].astype("object")
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()
        df[col] = df[col].replace("", np.nan)

    df["product_id"] = df["product_id"].str.upper()
    df["product_name"] = df["product_name"].str.title()
    df["category"] = df["category"].str.title()
    df["manufacturing_location"] = df["manufacturing_location"].fillna("Unknown").str.title()
    df["status"] = df["status"].str.title()

    numeric_columns = [
        "weight_grams",
        "cost_price",
        "selling_price"
    ]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    print("Cleaned products data")
    return df
