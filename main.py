from sqlalchemy.exc import OperationalError
 
from services.extract_service import extract_csv
from services.exploration_service import explore_data
from services.clean_products import clean_products
from services.clean_retailers import clean_retailers
from services.clean_sales import clean_sales
from services.clean_inventory import clean_inventory
from services.validation.validate_products import validate_products
from services.validation.validate_retailers import validate_retailers
from services.validation.validate_sales import validate_sales
from services.validation.validate_inventory import validate_inventory
from services.transformation.transform_sales import transform_sales
from services.transformation.transform_inventory import transform_inventory
from services.load_service import load_all_to_mysql
 
 
def main():
    print("Cadbury ETL Pipeline Started")
 
    try:
        products_raw = extract_csv("data/raw/products.csv", "Products")
        retailers_raw = extract_csv("data/raw/retailers.csv", "Retailers")
        sales_raw = extract_csv("data/raw/sales.csv", "Sales")
        inventory_raw = extract_csv("data/raw/inventory.csv", "Inventory")
 
        explore_data(products_raw, "products")
        explore_data(retailers_raw, "retailers")
        explore_data(sales_raw, "sales")
        explore_data(inventory_raw, "inventory")
 
        cleaned_products = clean_products(products_raw)
        cleaned_retailers = clean_retailers(retailers_raw)
        cleaned_sales = clean_sales(sales_raw)
        cleaned_inventory = clean_inventory(inventory_raw)
 
        valid_products, rejected_products = validate_products(cleaned_products)
        valid_retailers, rejected_retailers = validate_retailers(cleaned_retailers)
        valid_sales, rejected_sales = validate_sales(cleaned_sales, valid_products, valid_retailers)
        valid_inventory, rejected_inventory = validate_inventory(cleaned_inventory, valid_products)
 
        consolidated_sales = transform_sales(valid_sales, valid_products, valid_retailers)
        consolidated_inventory = transform_inventory(valid_inventory, valid_products)
 
        valid_datasets = {
            "products": valid_products,
            "retailers": valid_retailers,
            "sales": valid_sales,
            "inventory": valid_inventory
        }
        rejected_datasets = {
            "products": rejected_products,
            "retailers": rejected_retailers,
            "sales": rejected_sales,
            "inventory": rejected_inventory
        }
        transformed_data = {
            "consolidated_sales": consolidated_sales,
            "consolidated_inventory": consolidated_inventory
        }
 
        try:
            load_all_to_mysql(valid_datasets, rejected_datasets, transformed_data)
        except OperationalError as exc:
            print("Database loading failed; check MySQL connection and table structure.")
            print(exc)
            return
 
        print("Cadbury ETL Pipeline Completed Successfully")
 
    except Exception as exc:
        print(f"ETL Pipeline Failed: {exc}")
        raise
 
 
if __name__ == "__main__":
    main()
 