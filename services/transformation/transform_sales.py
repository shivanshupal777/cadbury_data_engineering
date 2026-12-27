import os
import numpy as np


def transform_sales(valid_sales, valid_products, valid_retailers):
    os.makedirs("data/consolidated", exist_ok=True)

    df = valid_sales.merge(
        valid_products[["product_id", "product_name", "category", "cost_price"]],
        on="product_id",
        how="inner"
    )
    df = df.merge(
        valid_retailers[["retailer_id", "retailer_name", "retailer_type", "city", "state", "region"]],
        on="retailer_id",
        how="inner"
    )

    df["gross_amount"] = (df["quantity"] * df["unit_price"]).round(2)
    df["discount_amount"] = (df["gross_amount"] * df["discount_percentage"] / 100).round(2)
    df["net_amount"] = (df["gross_amount"] - df["discount_amount"]).round(2)
    df["total_cost"] = (df["quantity"] * df["cost_price"]).round(2)
    df["profit"] = (df["net_amount"] - df["total_cost"]).round(2)

    df["profit_margin"] = np.where(
        df["net_amount"] != 0,
        (df["profit"] / df["net_amount"]) * 100,
        0.0
    ).round(2)

    df["sales_month"] = df["sales_date"].dt.month
    df["sales_year"] = df["sales_date"].dt.year
    df["sales_quarter"] = "Q" + df["sales_date"].dt.quarter.astype(str)

    ordered_cols = [
        "sales_id",
        "product_id",
        "product_name",
        "category",
        "retailer_id",
        "retailer_name",
        "retailer_type",
        "city",
        "state",
        "region",
        "sales_date",
        "sales_month",
        "sales_year",
        "sales_quarter",
        "quantity",
        "unit_price",
        "cost_price",
        "discount_percentage",
        "gross_amount",
        "discount_amount",
        "net_amount",
        "total_cost",
        "profit",
        "profit_margin",
        "payment_mode",
        "payment_status"
    ]
    df = df[ordered_cols].copy()
    df.to_csv("data/consolidated/consolidated_sales.csv", index=False)

    print("Consolidated Sales Generated")
    return df
