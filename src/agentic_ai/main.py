import streamlit as st

from src.agentic_ai.ui.streamlit_ui.load_ui import LoadStreamlitUI
from src.agentic_ai.ui.streamlit_ui.display_result import DisplayResultStreamlit
from src.agentic_ai.graph.graph_builder import GraphBuilder
from src.agentic_ai.LLMs.ollama_llm import OllamaLLM

def load_agentic_app():

    ui = LoadStreamlitUI()
    user_controls = ui.load_streamlit_ui()

    if not user_controls:
        st.error("Error: Failed to load user input from the UI")
        return

    user_message = st.chat_input("Enter your message", accept_file=True, file_type=["png", "jpg"])

    if user_message:
        try:
            obj_llm = OllamaLLM(user_controls_input=user_controls)
            model = obj_llm.get_llm_model() 

            if not model:
                st.error("Error: LLM Model could not be initialized")

            usecase = user_controls.get("selected_usecase")  

            if not usecase:
                st.error("Error: Use case not selected")
                return    
            
            
            graph_builder = GraphBuilder(model)

            if usecase == "Basic Chatbot":
                try:
                    graph = graph_builder.setup_graph(usecase)
                    DisplayResultStreamlit(usecase, graph, user_message).display_result_on_ui()
                except Exception as e:
                    st.error(f"Error: Failed to build graph: {e}")
            else:
                st.error("Error: Invalid use case")
                return    
            
        except Exception as e:
            raise ValueError(f"Error: Failed to initialize LLM Model: {e}")