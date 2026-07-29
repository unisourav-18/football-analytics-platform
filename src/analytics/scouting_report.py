from src.analytics.recruitment import recruitment_scorecard


def build_report(player_name: str):

    players = recruitment_scorecard()

    player = players[
        players["player.name"] == player_name
    ]

    if player.empty:
        return None

    row = player.iloc[0]

    strengths = []
    weaknesses = []

    # ---------- Passing ----------

    if row["pass_completion_pct"] >= 85:
        strengths.append("Excellent passing reliability")

    elif row["pass_completion_pct"] >= 80:
        strengths.append("Reliable distributor")

    else:
        weaknesses.append("Passing efficiency below top tier")

    # ---------- Goals ----------

    if row["goals"] >= 10:
        strengths.append("Consistent goal threat")

    elif row["goals"] <= 3:
        weaknesses.append("Limited goal output")

    # ---------- xG ----------

    if row["xg"] >= 8:
        strengths.append(
            "Frequently gets into dangerous scoring positions"
        )

    elif row["xg"] <= 3:
        weaknesses.append(
            "Low expected goal involvement"
        )

    # ---------- Recruitment Score ----------

    score = row["recruitment_score"]

    if score >= 90:
        recommendation = "Strongly Recommend"
        stars = "⭐⭐⭐⭐⭐"

    elif score >= 80:
        recommendation = "Recommend"
        stars = "⭐⭐⭐⭐☆"

    elif score >= 70:
        recommendation = "Monitor"
        stars = "⭐⭐⭐☆☆"

    else:
        recommendation = "Further Evaluation Required"
        stars = "⭐⭐☆☆☆"

    # ---------- Playing Style ----------

    if row["pass_completion_pct"] >= 85:
        style = "Possession-oriented player"

    elif row["goals"] >= 10:
        style = "Attack-minded player"

    else:
        style = "Balanced profile"

    return {
        "score": score,
        "stars": stars,
        "recommendation": recommendation,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "style": style,
    }