import os
import numpy as np


def transform_inventory(valid_inventory, valid_products):
    os.makedirs("data/consolidated", exist_ok=True)

    df = valid_inventory.merge(
        valid_products[["product_id", "product_name", "category", "cost_price"]],
        on="product_id",
        how="inner"
    )

    df["available_stock"] = df["opening_stock"] + df["received_stock"]
    df["closing_stock"] = df["available_stock"] - df["dispatched_stock"] - df["damaged_stock"]
    df["inventory_value"] = (df["closing_stock"] * df["cost_price"]).round(2)

    conditions = [
        df["closing_stock"] == 0,
        (df["closing_stock"] > 0) & (df["closing_stock"] <= df["reorder_level"])
    ]
    statuses = ["Out of Stock", "Low Stock"]
    df["stock_status"] = np.select(
        conditions,
        statuses,
        default="Available"
    )

    ordered_cols = [
        "inventory_id",
        "product_id",
        "product_name",
        "category",
        "warehouse_name",
        "warehouse_city",
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "available_stock",
        "closing_stock",
        "reorder_level",
        "cost_price",
        "inventory_value",
        "stock_status",
        "last_updated"
    ]
    df = df[ordered_cols].copy()
    df.to_csv("data/consolidated/consolidated_inventory.csv", index=False)

    print("Consolidated Inventory Generated")
    return df
