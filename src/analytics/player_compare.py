from src.analytics.player_summary import build_player_summary


def compare_players(player1, player2):

    df = build_player_summary()

    return df[
        df["player.name"].isin(
            [player1, player2]
        )
    ]


if __name__ == "__main__":

    print(
        compare_players(
            "Eden Hazard",
            "Mesut Özil"
        )
    )