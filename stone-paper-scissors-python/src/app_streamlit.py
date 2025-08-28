"""
Minimal Streamlit version of the game.
Run locally:
    pip install -r requirements.txt
    streamlit run src/app_streamlit.py
"""
import streamlit as st
from game import Scoreboard, random_choice

st.set_page_config(page_title="Stone · Paper · Scissors")

if "sb" not in st.session_state:
    st.session_state.sb = Scoreboard()

st.title("Stone · Paper · Scissors")

col1, col2, col3 = st.columns(3)
if col1.button("Stone"):
    rr = st.session_state.sb.record("stone", random_choice())
    st.session_state.last = rr
if col2.button("Paper"):
    rr = st.session_state.sb.record("paper", random_choice())
    st.session_state.last = rr
if col3.button("Scissor"):
    rr = st.session_state.sb.record("scissor", random_choice())
    st.session_state.last = rr

st.subheader("Score")
st.write(f"You: {st.session_state.sb.player} | Computer: {st.session_state.sb.computer} | Draws: {st.session_state.sb.draws}")

if "last" in st.session_state:
    rr = st.session_state.last
    st.info(f"Last round — You: {rr.player} | Computer: {rr.computer} → {rr.result.upper()}")

if st.button("Reset"):
    st.session_state.sb.reset()
    st.success("Scores reset.")
