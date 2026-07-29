import pandas as pd

from src.analytics.player_summary import build_player_summary


def recruitment_scorecard():

    players = build_player_summary().copy()

    # Avoid division by zero
    players = players[players["passes_attempted"] >= 300]

    # Simple recruitment score
    players["pass_rank"] = players["pass_completion_pct"].rank(pct=True)
    players["goal_rank"] = players["goals"].rank(pct=True)
    players["xg_rank"] = players["xg"].rank(pct=True)

    players["recruitment_score"] = (
        (
            0.40 * players["pass_rank"]
            + 0.30 * players["goal_rank"]
            + 0.30 * players["xg_rank"]
        ) * 100
    ).round(2)

    players = players.sort_values(
        "recruitment_score",
        ascending=False
    )

    players = players.sort_values(
        "recruitment_score",
        ascending=False
    )

    return players


if __name__ == "__main__":

    df = recruitment_scorecard()

    print(
        df[
            [
                "player.name",
                "pass_completion_pct",
                "goals",
                "xg",
                "recruitment_score",
            ]
        ].head(20)
    )