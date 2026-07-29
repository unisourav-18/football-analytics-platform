from pathlib import Path
import sys

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd

from src.analytics.utils import load_events, load_matches
from src.analytics.recruitment import recruitment_scorecard

st.set_page_config(
    page_title="Football Analytics Platform",
    layout="wide",
)

st.title("⚽ Football Analytics Platform")

st.markdown("""
A football recruitment analytics platform built using the
StatsBomb Open Data dataset.

This project demonstrates an end-to-end analytics workflow:
- Data ingestion
- Data preprocessing
- Analytical modelling
- Recruitment scoring
- Interactive dashboards
""")

events = load_events()
matches = load_matches()
players = recruitment_scorecard()

c1, c2, c3 = st.columns(3)

c1.metric("Matches", len(matches))
c2.metric("Players", players["player.name"].nunique())
c3.metric("Events", f"{len(events):,}")

st.divider()

st.subheader("Top 10 Recruitment Targets")

st.dataframe(
    players[
        [
            "player.name",
            "recruitment_score",
            "goals",
            "xg",
            "pass_completion_pct",
        ]
    ].head(10),
    use_container_width=True,
)