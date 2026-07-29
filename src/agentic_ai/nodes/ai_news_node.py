from langchain_tavily import TavilySearch
from langchain_core.prompts import ChatPromptTemplate

from src.agentic_ai.state.state import State

class AINewsBuilderNode:
    def __init__(self, model):
        """
        Initialize the AI News Node with API Keys for Tavily
        """
        self.llm = model
        self.tavily = TavilySearch(max_results=1, include_answer="advanced")
        self.state = {}


    def fetch_news(self, state: State) -> State:
        msg = state["messages"][-1]
        frequency = msg.content.lower() if hasattr(msg, 'content') else msg.get('content', '').lower() if isinstance(msg, dict) else str(msg).lower()
        self.state["frequency"] = frequency

        time_range_map = {"daily": "day", "weekly": "week", "monthly": "month"}

        response = self.tavily.invoke({
            "query": "Top Artificial Intelligence (AI) Technology News",
            "topic": "news",
            "time_range": time_range_map.get(frequency, "day")
        })

        news_data = response.get('results', [])
        self.state["news_data"] = news_data

        return {"news_data": news_data}


    def summarize_news(self, state: State) -> State:
        """
        Summarize the fetched news data using LLM
        """
        news_data = state.get("news_data", [])
        self.state["news_data"] = news_data
        
        summary_prompt = ChatPromptTemplate.from_messages([
            ("system", """
            You are an AI news assistant specialized in summarizing news articles into markdown format. For each item include:
            - Date in **Month Day, Year (e.g., July 16, 2026)** in IST Format
            - Concise sentences summary from latest news article
            - Sort news by date wise (Latest first)
            - **Source url** as link at the end of the summary in this format: **Source: [URL](URL)**

            Use format:
            ### [Date]\n
            - **Summary**: [Summary](URL) \n
            - **Source**: [URL](URL)
            """),
            ("user", "Articles: \n{articles}")
        ])

        articles_str = "\n\n".join([
            f"Content: {article.get('content', '')}\nURL: {article.get('url', '')}\nDate: {article.get('published_date', '')}"
            for article in news_data
        ])

        prompt_value = summary_prompt.invoke({"articles": articles_str})
        response = self.llm.invoke(prompt_value)
        
        summary = response.content
        self.state['summary'] = summary

        return {"summary": summary}


    def save_result(self, state: State) -> State:
        frequency = self.state.get("frequency", "daily")
        summary = state.get("summary", "")
        
        import os
        os.makedirs("./AINews", exist_ok=True)
        
        file_name = f"./AINews/AINews_{frequency}.md"

        with open(file_name, "w") as f:
            f.write(f"# {frequency.capitalize()} AI News Summary \n\n")
            f.write(summary)
        
        self.state['file_name'] = file_name
        return {"file_name": file_name}