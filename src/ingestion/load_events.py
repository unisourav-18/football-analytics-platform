import json
import pandas as pd

from src.utils.paths import STATSBOMB_DIR


def load_events(match_id: int) -> pd.DataFrame:
    path = STATSBOMB_DIR / "events" / f"{match_id}.json"

    with open(path, "r", encoding="utf-8") as f:
        events = json.load(f)

    return pd.json_normalize(events)


if __name__ == "__main__":
    df = load_events(3754217)
    print(df.head())
    print(f"\nTotal Events: {len(df)}")