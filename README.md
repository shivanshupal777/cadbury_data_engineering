# Cadbury Sales & Distribution Data Engineering ETL Pipeline

Modular Python, Pandas, NumPy, Matplotlib, SQLAlchemy, and MySQL ETL pipeline for Cadbury sales, retailers, products, and inventory analytics.

## Folder Structure

- `config/` - Database connection setup (`database.py`)
- `data/raw/` - Source CSV datasets (`products.csv`, `retailers.csv`, `sales.csv`, `inventory.csv`)
- `data/cleaned/` - Validated and cleaned CSV outputs
- `data/rejected/` - Rejected records per dataset and consolidated rejection audit file
- `data/consolidated/` - Enriched `consolidated_sales.csv` and `consolidated_inventory.csv`
- `services/cleaning/` - Separate cleaning scripts per dataset
- `services/validation/` - Separate validation scripts per dataset
- `services/transformation/` - Sales, inventory, and consolidation scripts
- `services/` - Extraction, exploration, analytics, visualization, MySQL loader, and ETL orchestrator
- `reports/csv/` - Exploration report and 12 business reports
- `reports/charts/` - 10 Matplotlib visualizations
- `sql/` - MySQL schema (`create_tables.sql`) and 25 analytical queries (`analytics_queries.sql`)

## Setup & Execution

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in your MySQL credentials.
3. Run `sql/create_tables.sql` in MySQL Workbench.
4. Run the pipeline:
   ```bash
   python main.py
   ```
   (Set `load_to_db=False` in `main.py` to run CSV processing, reports, and charts without MySQL.)
