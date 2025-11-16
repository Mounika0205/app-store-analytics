import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

def main():
    db_path = BASE_DIR / "app_store.duckdb"
    con = duckdb.connect(database=str(db_path), read_only=False)

    # Create table from cleaned CSV
    con.execute(f"""
        CREATE OR REPLACE TABLE dim_app AS
        SELECT * FROM read_csv_auto('{PROCESSED_DIR / "apps_clean.csv"}');
    """)

    print("Created table dim_app.")

    # 1) Top 10 apps by rating count (popularity)
    print("\nTop 10 apps by rating count:")
    top_apps = con.execute("""
        SELECT app_name, category, rating_count, avg_rating
        FROM dim_app
        ORDER BY rating_count DESC
        LIMIT 10;
    """).fetchdf()
    print(top_apps)

    # 2) Average rating by category
    print("\nAverage rating by category (min 50 apps):")
    avg_by_cat = con.execute("""
        SELECT category,
               COUNT(*) AS num_apps,
               AVG(avg_rating) AS avg_rating
        FROM dim_app
        GROUP BY category
        HAVING COUNT(*) >= 50
        ORDER BY avg_rating DESC;
    """).fetchdf()
    print(avg_by_cat)

    # 3) Free vs Paid comparison
    print("\nFree vs Paid: average rating and rating count:")
    free_vs_paid = con.execute("""
        SELECT CASE WHEN is_free THEN 'Free' ELSE 'Paid' END AS app_type,
               COUNT(*) AS num_apps,
               AVG(avg_rating) AS avg_rating,
               AVG(rating_count) AS avg_rating_count
        FROM dim_app
        GROUP BY app_type;
    """).fetchdf()
    print(free_vs_paid)

if __name__ == "__main__":
    main()
