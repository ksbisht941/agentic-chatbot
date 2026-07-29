from langchain_tavily import TavilySearch
from langgraph.prebuilt import ToolNode

def get_tools():
    """
    Return the list of tools to be used in the chatbot
    """

    tools = [
        TavilySearch(
            max_results=2,
            topic="general",
            # include_answer=False,
            # include_raw_content=False,
            # include_images=False,
            # include_image_descriptions=False,
            # search_depth="basic",
            # time_range="day",
            # include_domains=None,
            # exclude_domains=None
        )
    ]

    return tools


def create_tool_node(tools):
    """
    Create and Return a tool node for graph
    """

    return ToolNode(tools=tools)
