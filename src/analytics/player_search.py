from src.analytics.player_summary import build_player_summary


def get_player(player_name: str):

    df = build_player_summary()

    result = df[
        df["player.name"].str.contains(
            player_name,
            case=False,
            na=False
        )
    ]

    return result


if __name__ == "__main__":

    print(get_player("Hazard"))