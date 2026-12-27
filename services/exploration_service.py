import pandas as pd
 
 
def explore_data(df, dataset_name):
    print(f"\nEXPLORATION ")
 
    print("\nFirst 5 Records:")
    print(df.head())
 
    print("\nLast 5 Records:")
    print(df.tail())
 
    print("\nDataset Shape:")
    print(df.shape)
 
    print("\nColumn Names:")
    print(df.columns)
 
    print("\nDataset DataTypes:")
    print(df.dtypes)
 
    print("\nInfo:")
    df.info()
 
    print("\nStatistical Summary:")
    print(df.describe())
 
    print("\nMissing Values:")
    print(df.isna().sum())
 
    print("\nDuplicates:")
    print(df.duplicated().sum())
 
    if "category" in df.columns:
        print("\nUnique Categories:")
        print(df["category"].unique())
        print("\nCategory-wise Count:")
        print(df["category"].value_counts())
 
    if "selling_price" in df.columns:
        print("\nMin Selling Price:")
        print(df["selling_price"].min())
        print("\nMax Selling Price:")
        print(df["selling_price"].max())
        print("\nAverage Product Price:")
        print(df["selling_price"].mean())
 
    if "city" in df.columns:
        print("\nCity-wise Count:")
        print(df["city"].value_counts())
 
    if "region" in df.columns:
        print("\nRegion-wise Count:")
        print(df["region"].value_counts())
 
    if "payment_mode" in df.columns:
        print("\nPayment Mode Count:")
        print(df["payment_mode"].value_counts())
 
    if "warehouse_city" in df.columns:
        print("\nWarehouse City-wise Count:")
        print(df["warehouse_city"].value_counts())
 
    print(f"\nData Exploration completed for {dataset_name}.")
 
    return {
        "dataset_name": dataset_name,
        "total_records": len(df),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_records": int(df.duplicated().sum())
    }
 