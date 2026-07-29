import pandas as pd

from src.analytics.utils import load_events


def build_player_summary():

    events = load_events()

    # Passing
    passes = events[events["type.name"] == "Pass"].copy()
    passes["completed"] = passes["pass.outcome.name"].isna()

    passing = (
        passes.groupby("player.name")
        .agg(
            passes_attempted=("id", "count"),
            passes_completed=("completed", "sum")
        )
        .reset_index()
    )

    passing["pass_completion_pct"] = (
        passing["passes_completed"]
        / passing["passes_attempted"]
        * 100
    ).round(2)

    # Shooting
    shots = (
        events[events["type.name"] == "Shot"]
        .groupby("player.name")
        .agg(
            shots=("id", "count"),
            goals=("shot.outcome.name", lambda x: (x == "Goal").sum()),
            xg=("shot.statsbomb_xg", "sum"),
        )
        .reset_index()
    )

    # Merge
    summary = passing.merge(
        shots,
        on="player.name",
        how="left"
    )

    summary = summary.fillna(
        {
            "shots": 0,
            "goals": 0,
            "xg": 0,
        }
    )

    summary = summary.sort_values(
        "passes_attempted",
        ascending=False
    )

    return summary


if __name__ == "__main__":

    df = build_player_summary()

    print(df.head(20))