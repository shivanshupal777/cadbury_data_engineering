import os
import pandas as pd


def extract_csv(file_path, dataset_name):
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Source file not found: {file_path}")
        df = pd.read_csv(file_path)
        print(f"{dataset_name} Extracted: {len(df)}")
        return df
    except FileNotFoundError as e:
        print(str(e))
        raise
    except Exception as e:
        print(f"Error extracting {dataset_name}: {e}")
        raise


def extract_all_datasets(raw_dir="data/raw"):
    datasets = {
        "products": extract_csv(os.path.join(raw_dir, "products.csv"), "Products"),
        "retailers": extract_csv(os.path.join(raw_dir, "retailers.csv"), "Retailers"),
        "sales": extract_csv(os.path.join(raw_dir, "sales.csv"), "Sales"),
        "inventory": extract_csv(os.path.join(raw_dir, "inventory.csv"), "Inventory")
    }
    return datasets
