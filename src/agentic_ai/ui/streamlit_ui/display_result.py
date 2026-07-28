import streamlit as st

class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message
    
    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message
        with st.chat_message("user"):
            st.markdown(user_message)

        if self.usecase == "Basic Chatbot":
            with st.chat_message("assistant"):
                def stream_response():

                    for msg, metadata in graph.stream({'messages': [('user', user_message)]}, stream_mode="messages"):
                        if hasattr(msg, "content") and isinstance(msg.content, str) and msg.content:
                            yield msg.content

                st.write_stream(stream_response())

        else:
            st.error("Error: Invalid use case")