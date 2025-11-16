import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

def main():
    file_path = RAW_DIR / "AppleStore.csv"
    df = pd.read_csv(file_path)

    # Keep only useful columns from the 17 you saw
    cols_to_keep = [
        "id",              # unique app id
        "track_name",      # app name
        "prime_genre",     # category
        "price",           # price
        "rating_count_tot",# total rating count
        "user_rating"      # average user rating
    ]
    df = df[cols_to_keep]

    # Rename columns to nicer names
    df = df.rename(columns={
        "id": "app_id",
        "track_name": "app_name",
        "prime_genre": "category",
        "rating_count_tot": "rating_count",
        "user_rating": "avg_rating"
    })

    # Drop rows missing key info
    df = df.dropna(subset=["app_id", "app_name"])

    # Free vs paid flag
    df["is_free"] = df["price"] == 0.0

    # Ensure processed folder exists
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Save cleaned version
    output_path = PROCESSED_DIR / "apps_clean.csv"
    df.to_csv(output_path, index=False)
    print(f"Saved cleaned data to: {output_path}")
    print("Cleaned shape:", df.shape)

if __name__ == "__main__":
    main()