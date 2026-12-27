from sqlalchemy import text
from config.database import get_engine
 
 
def insert_new_records(df, table_name, pk_column, engine):
    if df.empty:
        print(f"No records to insert into {table_name}")
        return 0
 
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT {pk_column} FROM {table_name}"))
        existing_ids = {row[0] for row in result}
 
    new_df = df[~df[pk_column].isin(existing_ids)].copy()
    if not new_df.empty:
        new_df.to_sql(table_name, con=engine, if_exists="append", index=False)
    print(f"Table '{table_name}' inserted {len(new_df)} new records")
    return len(new_df)
 
 
def save_rejected_table(df, table_name, engine):
    if df.empty:
        print(f"No rejected records for {table_name}")
        return 0
 
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    print(f"Table '{table_name}' loaded {len(df)} rejected records")
    return len(df)
 
 
def load_all_to_mysql(valid_datasets, rejected_datasets, transformed_data):
    engine = get_engine()
 
    insert_new_records(valid_datasets["products"], "products", "product_id", engine)
    insert_new_records(valid_datasets["retailers"], "retailers", "retailer_id", engine)
    insert_new_records(valid_datasets["sales"], "sales", "sales_id", engine)
    insert_new_records(valid_datasets["inventory"], "inventory", "inventory_id", engine)
 
    insert_new_records(transformed_data["consolidated_sales"], "consolidated_sales", "sales_id", engine)
    insert_new_records(transformed_data["consolidated_inventory"], "consolidated_inventory", "inventory_id", engine)
 
    save_rejected_table(rejected_datasets["products"], "rejected_products", engine)
    save_rejected_table(rejected_datasets["retailers"], "rejected_retailers", engine)
    save_rejected_table(rejected_datasets["sales"], "rejected_sales", engine)
    save_rejected_table(rejected_datasets["inventory"], "rejected_inventory", engine)
 
    print("MySQL Data Loading Completed")
 