import streamlit as st
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

    
from src.analytics.player_summary import build_player_summary
from src.analytics.recruitment import recruitment_scorecard
from src.repository.player_repository import PlayerRepository

from src.analytics.scouting_report import build_report

st.set_page_config(layout="wide")

st.title("👤 Player Explorer")

from src.utils.streamlit_utils import load_players

players = PlayerRepository.all()

search = st.text_input(
    "Search Player"
)

filtered = players

if search:
    filtered = players[
        players["player.name"]
        .str.contains(search, case=False)
    ]

player = st.selectbox(
    "Player",
    filtered["player.name"]
)

player_data = players[
    players["player.name"] == player
]

row = player_data.iloc[0]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Passes Attempted",
    int(row["passes_attempted"])
)

col2.metric(
    "Pass Completion %",
    f"{row['pass_completion_pct']:.1f}%"
)

col3.metric(
    "Goals",
    int(row["goals"])
)

col1.metric(
    "Shots",
    int(row["shots"])
)

col2.metric(
    "xG",
    round(row["xg"], 2)
)

col3.metric(
    "Recruitment Score",
    round(row["recruitment_score"], 2)
)



report = build_report(player)

st.divider()

st.subheader("📋 Scouting Report")

left, right = st.columns([1, 2])

with left:

    st.metric(
        "Recruitment Score",
        f"{report['score']:.2f}"
    )

    st.write(report["stars"])

    st.success(report["recommendation"])

with right:

    st.markdown("### Strengths")

    for strength in report["strengths"]:
        st.write(f"✅ {strength}")

    st.markdown("### Areas to Monitor")

    if report["weaknesses"]:
        for weakness in report["weaknesses"]:
            st.write(f"⚠ {weakness}")
    else:
        st.write("No major weaknesses identified.")

    st.markdown("### Playing Style")

    st.info(report["style"])

st.divider()

st.caption(
    "Football Analytics Platform | Built using Python, Pandas, Streamlit and StatsBomb Open Data"
)