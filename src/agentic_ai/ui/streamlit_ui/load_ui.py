import streamlit as st
import os
import sys

# # Add the project root directory to sys.path so imports from 'src' work when running directly with streamlit
# project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
# if project_root not in sys.path:
#     sys.path.insert(0, project_root)

from src.agentic_ai.ui.uiconfigfile import Config


class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title="🤖 " + self.config.get_page_title(), layout="wide")
        st.header("🤖 " + self.config.get_page_title())

        with st.sidebar:
            llm_options = self.config.get_llm_options()
            ollama_model_options = self.config.get_ollama_model_options()
            usecase_options = self.config.get_usecase_options()
            
            self.user_controls["selected_llm"] = st.selectbox("SELECT LLM", llm_options)

            if self.user_controls["selected_llm"] == 'Ollama':
                ollama_model_options = self.config.get_ollama_model_options()
                self.user_controls["selected_ollama_model"] = st.selectbox("SELECT MODEL", ollama_model_options)
            
            elif self.user_controls["selected_llm"] == 'Groq':
                groq_model_options = self.config.get_groq_model_options()
                self.user_controls["selected_groq_model"] = st.selectbox("SELECT MODEL", groq_model_options)
                self.user_controls["GROQ_API_KEY"] = st.session_state["GROQ_API_KEY"] = st.text_input("Enter Groq Secret Key", type="password")

                # if not self.user_controls["GROQ_API_KEY"]:
                #     st.warning("⚠️ Please enter the groq secret key to access its models")

            self.user_controls["selected_usecase"] = st.selectbox("SELECT USECASE", usecase_options)

            if self.user_controls["selected_usecase"] == "Chatbot With Tool":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = st.session_state["TAVILY_API_KEY"] = st.text_input("Enter Tavily Secret Key", type="password")

                # if not self.user_controls["TAVILY_API_KEY"]:
                #     st.warning("⚠️ Please enter the tavily secret key to access its models")

        return self.user_controls

