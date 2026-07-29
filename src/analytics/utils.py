from src.utils.paths import PROCESSED_DATA_DIR
import pandas as pd


def load_events():

    return pd.read_parquet(
        PROCESSED_DATA_DIR / "events.parquet"
    )


def load_matches():

    return pd.read_parquet(
        PROCESSED_DATA_DIR / "matches.parquet"
    )