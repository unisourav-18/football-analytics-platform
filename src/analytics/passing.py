import pandas as pd

from src.analytics.utils import load_events


def pass_completion():

    events = load_events()

    passes = events[
        events["type.name"] == "Pass"
    ].copy()

    passes["completed"] = (
        passes["pass.outcome.name"].isna()
    )

    summary = (
        passes
        .groupby("player.name")
        .agg(
            attempted=("id", "count"),
            completed=("completed", "sum")
        )
        .reset_index()
    )

    summary["completion_pct"] = (
        summary["completed"]
        /
        summary["attempted"]
        *
        100
    ).round(2)

    return summary.sort_values(
        "attempted",
        ascending=False
    )


if __name__ == "__main__":

    df = pass_completion()

    print(df.head(20))