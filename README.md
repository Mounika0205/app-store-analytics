# Mini App Store Analytics (Python + SQL + DuckDB + Streamlit)
This project is a small **end-to-end data analytics pipeline** built on top of a real Apple App Store dataset.
It simulates what a **data engineer / data analyst** at an app store or mobile product company might do:
- Ingest raw CSV data  
- Clean and transform it  
- Load it into an analytics database (DuckDB)  
- Run SQL to answer product questions  
- Explore the data in a simple Streamlit dashboard
## 🔍 Dataset
The project uses the public **AppleStore.csv** dataset from Kaggle (Apple App Store apps).
You can download it from Kaggle and place it under:
app_store_analytics/data/raw/AppleStore.csv
## 📂 Project structure
app_store_analytics/
  data/
    raw/          # Raw CSV data (AppleStore.csv)
    processed/    # Cleaned data (apps_clean.csv)
  scripts/
    extract_apps.py     # Reads and inspects the raw dataset
    transform_apps.py   # Cleans and transforms data -> apps_clean.csv
    analysis_sql.py     # Loads clean data into DuckDB and runs SQL queries
    dashboard.py        # Streamlit app to explore results (optional)
  app_store.duckdb      # DuckDB database file (created at runtime)
  README.md
