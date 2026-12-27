import os
import pandas as pd


def build_consolidated_rejected(rejected_products, rejected_retailers, rejected_sales, rejected_inventory):
    os.makedirs("data/rejected", exist_ok=True)
 
    consolidated_rejected = pd.concat(
        [
            pd.DataFrame({"source_file": "products.csv", "record_id": rejected_products["product_id"]}),
            pd.DataFrame({"source_file": "retailers.csv", "record_id": rejected_retailers["retailer_id"]}),
            pd.DataFrame({"source_file": "sales.csv", "record_id": rejected_sales["sales_id"]}),
            pd.DataFrame({"source_file": "inventory.csv", "record_id": rejected_inventory["inventory_id"]})
        ],
        ignore_index=True
    )
    consolidated_rejected.to_csv("data/rejected/consolidated_rejected.csv", index=False)
    print(f"Consolidated Rejected Records Generated: {len(consolidated_rejected)}")
    return consolidated_rejected
 


def find_unmatched_records(valid_products, valid_retailers, valid_sales, valid_inventory):
    products_no_sales = valid_products.merge(
        valid_sales[["product_id"]].drop_duplicates(),
        on="product_id",
        how="left",
        indicator=True
    )
    products_without_sales = products_no_sales[products_no_sales["_merge"] == "left_only"].drop(columns=["_merge"])

    retailers_no_sales = valid_retailers.merge(
        valid_sales[["retailer_id"]].drop_duplicates(),
        on="retailer_id",
        how="left",
        indicator=True
    )
    retailers_without_sales = retailers_no_sales[retailers_no_sales["_merge"] == "left_only"].drop(columns=["_merge"])

    product_inventory_outer = valid_products[["product_id", "product_name"]].merge(
        valid_inventory[["inventory_id", "product_id", "warehouse_name"]],
        on="product_id",
        how="outer",
        indicator=True
    )
    unmatched_product_inventory = product_inventory_outer[product_inventory_outer["_merge"] != "both"]

    return products_without_sales, retailers_without_sales, unmatched_product_inventory
