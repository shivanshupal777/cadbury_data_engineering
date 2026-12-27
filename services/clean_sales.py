import numpy as np
import pandas as pd


def clean_sales(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()

    text_columns = [
        "sales_id",
        "product_id",
        "retailer_id",
        "sales_date",
        "payment_mode",
        "payment_status"
    ]
    for col in text_columns:
        df[col] = df[col].astype("object")
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()
        df[col] = df[col].replace("", np.nan)

    df["sales_id"] = df["sales_id"].str.upper()
    df["product_id"] = df["product_id"].str.upper()
    df["retailer_id"] = df["retailer_id"].str.upper()

    df["payment_mode"] = df["payment_mode"].str.title().replace({"Upi": "UPI"})
 
    df["payment_status"] = df["payment_status"].str.title()

    df["sales_date"] = pd.to_datetime(
        df["sales_date"],
        errors="coerce"
    )

    numeric_columns = [
        "quantity",
        "unit_price",
        "discount_percentage"
    ]
    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    print("Cleaned sales data")
    return df
