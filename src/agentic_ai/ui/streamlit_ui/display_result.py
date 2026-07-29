import streamlit as st

class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message

    def stream_response(self, graph, user_message):
        for msg, metadata in graph.stream({'messages': [('user', user_message)]}, stream_mode="messages"):
            
            # print(msg)
            # print(metadata)

            if metadata.get("langgraph_node") == "chatbot":
                if hasattr(msg, "content") and isinstance(msg.content, str) and msg.content:
                    yield msg.content
    
    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message
        
        with st.chat_message("user"):
            st.markdown(user_message)

        if self.usecase == "Basic Chatbot":
            with st.chat_message("assistant"):
                st.write_stream(self.stream_response(self.graph, self.user_message))
                st.feedback("thumbs", key="basic_chatbot_feedback", disabled=False)

        elif self.usecase == "Chatbot With Tool":
            with st.chat_message("assistant"):
                st.write_stream(self.stream_response(self.graph, self.user_message))
                st.feedback("thumbs", key="chatbot_with_tool_feedback", disabled=False)

        elif self.usecase == "AI News":
            frequency = self.user_message.lower()
            with st.spinner(f"Fetching {frequency} News and Summarizing..."):
                result = graph.invoke({'messages': frequency})

                try:
                    AI_NEWS_PATH = f"./AINews/AINews_{frequency}.md"
                    with open(AI_NEWS_PATH, "r") as f:
                        st.markdown(f.read(), unsafe_allow_html=True)
                    
                    st.feedback("thumbs", key="ai_news_feedback", disabled=False)
                except FileNotFoundError as e:
                    st.error(f"News File Not Generated or Not Found: {AI_NEWS_PATH}\n Error: {e}")
                except Exception as e:
                    st.error(f"An error occured: {e}")
            