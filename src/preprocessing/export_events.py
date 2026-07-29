from src.ingestion.load_matches import load_matches
from src.ingestion.load_events import load_events

from src.utils.paths import PROCESSED_DATA_DIR

import pandas as pd


def export_events():

    matches = load_matches(2, 27)

    all_events = []

    for match_id in matches["match_id"]:

        df = load_events(match_id)

        df["match_id"] = match_id

        all_events.append(df)

    events = pd.concat(all_events, ignore_index=True)

    output = PROCESSED_DATA_DIR / "events.parquet"

    events.to_parquet(output, index=False)

    print(events.shape)

    print(output)


if __name__ == "__main__":

    export_events()