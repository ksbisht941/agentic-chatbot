import streamlit as st

from src.agentic_ai.ui.streamlit.load_ui import LoadStreamlitUI

def load_agentic_app():

    ui = LoadStreamlitUI()
    user_controls = ui.load_streamlit_ui()

    if not user_controls:
        st.error("Error: Failed to load user input from the UI")
        return

    user_message = st.chat_input("Enter your message")