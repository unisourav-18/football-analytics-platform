import json
import pandas as pd

from src.utils.paths import STATSBOMB_DIR


def load_matches(competition_id: int, season_id: int) -> pd.DataFrame:
    path = (
        STATSBOMB_DIR
        / "matches"
        / str(competition_id)
        / f"{season_id}.json"
    )

    with open(path, "r", encoding="utf-8") as f:
        matches = json.load(f)

    return pd.json_normalize(matches)


if __name__ == "__main__":
    df = load_matches(2, 27)
    print(df.head())
    print(f"\nTotal Matches: {len(df)}")