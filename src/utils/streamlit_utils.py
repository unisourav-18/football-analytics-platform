import streamlit as st

from src.analytics.recruitment import recruitment_scorecard


@st.cache_data
def load_players():
    return recruitment_scorecard()