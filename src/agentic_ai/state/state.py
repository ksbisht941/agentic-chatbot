from typing import Annotated
from typing_extensions import TypedDict, NotRequired
from langgraph.graph.message import add_messages

class State(TypedDict):
    """Represent the structure of the state used in graph"""
    messages: Annotated[list, add_messages]
    news_data: NotRequired[list]
    summary: NotRequired[str]
    file_name: NotRequired[str]