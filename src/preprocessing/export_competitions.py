import pandas as pd

from src.ingestion.load_competitions import load_competitions
from src.utils.paths import PROCESSED_DATA_DIR


def export_competitions():

    competitions = load_competitions()

    output = PROCESSED_DATA_DIR / "competitions.parquet"

    competitions.to_parquet(output, index=False)

    print(f"Saved {len(competitions)} competitions")
    print(output)


if __name__ == "__main__":
    export_competitions()