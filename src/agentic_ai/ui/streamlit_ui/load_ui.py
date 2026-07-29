import streamlit as st
import os

from src.agentic_ai.ui.uiconfigfile import Config


class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title="🤖 " + self.config.get_page_title(), layout="wide")
        st.header("🤖 " + self.config.get_page_title())

        st.session_state.is_fetched_button_clicked = False
        st.session_state.timeframe = ""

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

            if self.user_controls["selected_usecase"] == "Chatbot With Tool" or self.user_controls["selected_usecase"] == "AI News":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = st.session_state["TAVILY_API_KEY"] = st.text_input("Enter Tavily Secret Key", type="password")

                # if not self.user_controls["TAVILY_API_KEY"]:
                #     st.warning("⚠️ Please enter the tavily secret key to access its models")

            
            if self.user_controls["selected_usecase"] == "AI News":
                st.subheader("📰 AI News Explorer")
                selected_news_time_frame = st.selectbox("⏱️ SELECT TIME FRAME", ['Daily', 'Weekly', 'Monthly'], index=0)

                if st.button("🔎 Fetch Latest AI News", use_container_width=True):
                    st.session_state.timeframe = selected_news_time_frame
                    st.session_state.is_fetched_button_clicked = True
                

        return self.user_controls

