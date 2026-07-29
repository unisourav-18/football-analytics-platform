import pandas as pd

from src.utils.paths import STATSBOMB_DIR


def load_competitions() -> pd.DataFrame:
    return pd.read_json(STATSBOMB_DIR / "competitions.json")


if __name__ == "__main__":
    competitions = load_competitions()

    print(competitions.head())