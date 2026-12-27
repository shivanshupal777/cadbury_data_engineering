import numpy as np
import pandas as pd


def clean_inventory(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()

    text_columns = [
        "inventory_id",
        "product_id",
        "warehouse_name",
        "warehouse_city",
        "last_updated"
    ]
    for col in text_columns:
        df[col] = df[col].astype("object")
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()
        df[col] = df[col].replace("", np.nan)

    df["inventory_id"] = df["inventory_id"].str.upper()
    df["product_id"] = df["product_id"].str.upper()
    df["warehouse_name"] = df["warehouse_name"].str.title()
    df["warehouse_city"] = df["warehouse_city"].fillna("Unknown").str.title()

    df["last_updated"] = pd.to_datetime(
        df["last_updated"],
        errors="coerce"
    )

    numeric_columns = [
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "reorder_level"
    ]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    print("Cleaned inventory data")
    return df
