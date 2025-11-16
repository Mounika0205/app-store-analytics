import duckdb
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "app_store.duckdb"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

def get_connection():
    # Connect to DuckDB and make sure dim_app exists
    con = duckdb.connect(database=str(DB_PATH), read_only=False)
    con.execute(f"""
        CREATE TABLE IF NOT EXISTS dim_app AS
        SELECT * FROM read_csv_auto('{PROCESSED_DIR / "apps_clean.csv"}');
    """)
    return con

def main():
    st.title("📱 Mini App Store Analytics")

    con = get_connection()

    # Some quick metrics
    st.subheader("Overview")
    overview = con.execute("""
        SELECT 
            COUNT(*) AS num_apps,
            AVG(avg_rating) AS avg_rating,
            SUM(CASE WHEN is_free THEN 1 ELSE 0 END) AS free_apps,
            SUM(CASE WHEN NOT is_free THEN 1 ELSE 0 END) AS paid_apps
        FROM dim_app;
    """).fetchdf()
    st.dataframe(overview)

    # Top N apps by rating count
    st.subheader("Top Apps by Rating Count")
    top_n = st.slider("How many apps to show?", min_value=5, max_value=50, value=10, step=5)
    top_apps = con.execute(f"""
        SELECT app_name, category, rating_count, avg_rating, is_free
        FROM dim_app
        ORDER BY rating_count DESC
        LIMIT {top_n};
    """).fetchdf()
    st.dataframe(top_apps)

    # Average rating by category
    st.subheader("Average Rating by Category (min 50 apps)")
    avg_by_cat = con.execute("""
        SELECT category,
               COUNT(*) AS num_apps,
               AVG(avg_rating) AS avg_rating
        FROM dim_app
        GROUP BY category
        HAVING COUNT(*) >= 50
        ORDER BY avg_rating DESC;
    """).fetchdf()
    st.dataframe(avg_by_cat)

    # Free vs Paid comparison
    st.subheader("Free vs Paid Comparison")
    free_vs_paid = con.execute("""
        SELECT CASE WHEN is_free THEN 'Free' ELSE 'Paid' END AS app_type,
               COUNT(*) AS num_apps,
               AVG(avg_rating) AS avg_rating,
               AVG(rating_count) AS avg_rating_count
        FROM dim_app
        GROUP BY app_type;
    """).fetchdf()
    st.dataframe(free_vs_paid)

if __name__ == "__main__":
    main()
