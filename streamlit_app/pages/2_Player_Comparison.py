import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

    
from src.analytics.recruitment import recruitment_scorecard
from src.repository.player_repository import PlayerRepository

st.set_page_config(layout="wide")

st.title("⚖️ Player Comparison")

from src.utils.streamlit_utils import load_players

players = PlayerRepository.all()

names = sorted(players["player.name"].dropna().unique())

col1, col2 = st.columns(2)

with col1:
    player1 = st.selectbox(
        "Player 1",
        names,
        key="p1"
    )

with col2:
    player2 = st.selectbox(
        "Player 2",
        names,
        key="p2"
    )

left = players[players["player.name"] == player1]
right = players[players["player.name"] == player2]

comparison = pd.concat([left, right])

st.dataframe(
    comparison[
        [
            "player.name",
            "passes_attempted",
            "pass_completion_pct",
            "shots",
            "goals",
            "xg",
            "recruitment_score",
        ]
    ],
    use_container_width=True,
)



metrics = [
    "pass_completion_pct",
    "goals",
    "xg",
    "recruitment_score",
]

fig, ax = plt.subplots(figsize=(8, 5))

x = range(len(metrics))
width = 0.35

left_values = [left.iloc[0][m] for m in metrics]
right_values = [right.iloc[0][m] for m in metrics]

ax.bar(
    [i - width / 2 for i in x],
    left_values,
    width,
    label=player1,
)

ax.bar(
    [i + width / 2 for i in x],
    right_values,
    width,
    label=player2,
)

ax.set_xticks(list(x))
ax.set_xticklabels(
    [
        "Pass %",
        "Goals",
        "xG",
        "Score",
    ]
)

ax.legend()

st.pyplot(fig)


metrics = [
    ("Pass Completion", "pass_completion_pct"),
    ("Goals", "goals"),
    ("xG", "xg"),
    ("Recruitment Score", "recruitment_score"),
]

st.subheader("Metric Winners")

for label, column in metrics:
    left_value = left.iloc[0][column]
    right_value = right.iloc[0][column]

    if left_value > right_value:
        winner = player1
    elif right_value > left_value:
        winner = player2
    else:
        winner = "Tie"

    st.write(f"**{label}:** {winner}")

st.divider()

st.caption(
    "Football Analytics Platform | Built using Python, Pandas, Streamlit and StatsBomb Open Data"
)