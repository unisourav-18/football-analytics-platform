import streamlit as st

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

    

from src.analytics.recruitment import recruitment_scorecard
from src.repository.player_repository import PlayerRepository

st.set_page_config(layout="wide")

st.title("📋 Recruitment Dashboard")

from src.utils.streamlit_utils import load_players

players = PlayerRepository.all()

min_passes = st.slider(
    "Minimum Passes Attempted",
    0,
    int(players["passes_attempted"].max()),
    500,
)

min_goals = st.slider(
    "Minimum Goals",
    0,
    int(players["goals"].max()),
    5,
)

filtered = players[
    (players["passes_attempted"] >= min_passes)
    &
    (players["goals"] >= min_goals)
]

filtered = filtered.sort_values(
    "recruitment_score",
    ascending=False,
)

st.dataframe(
    filtered[
        [
            "player.name",
            "passes_attempted",
            "pass_completion_pct",
            "goals",
            "xg",
            "recruitment_score",
        ]
    ],
    use_container_width=True,
)

st.download_button(
    "Download Shortlist",
    filtered.to_csv(index=False),
    "transfer_shortlist.csv",
    "text/csv",
)

st.divider()

st.caption(
    "Football Analytics Platform | Built using Python, Pandas, Streamlit and StatsBomb Open Data"
)