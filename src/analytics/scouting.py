from src.analytics.recruitment import recruitment_scorecard


def generate_scouting_report(player_name: str):

    players = recruitment_scorecard()

    player = players[
        players["player.name"] == player_name
    ]

    if player.empty:
        return None

    row = player.iloc[0]

    recommendations = []

    if row["pass_completion_pct"] >= 85:
        recommendations.append("Excellent passer")

    elif row["pass_completion_pct"] >= 80:
        recommendations.append("Reliable passer")

    if row["goals"] >= 10:
        recommendations.append("Strong goal threat")

    if row["xg"] >= 8:
        recommendations.append("Consistently gets quality chances")

    return {
        "player": row["player.name"],
        "score": row["recruitment_score"],
        "recommendations": recommendations
    }


if __name__ == "__main__":

    report = generate_scouting_report(
        "Eden Hazard"
    )

    print(report)