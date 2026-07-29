import os
from src.agentic_ai.nodes.basic_chatbot_node import BasicChatbotNode
from langgraph.graph import StateGraph, START, END
from src.agentic_ai.state.state import State

class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)
    
    def basic_chatbot_build_graph(self):
        """
        Builds a basic chatbot graph using Langchain
        This method initializes a chatbot node using the 'BasicChatbotNode' class
        and integrates it into the graph. The chatbot node is set as both the
        entry and exit point of the graph
        """

        self.basic_chatbot_node = BasicChatbotNode(self.llm)

        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def save_graph_diagram(self, graph, usecase):
        """
        Save the compiled graph diagram as a PNG image in the assets directory
        """
        try:
            os.makedirs("assets", exist_ok=True)
            filename = f"assets/{usecase.lower().replace(' ', '_')}_graph.png"
            with open(filename, "wb") as f:
                f.write(graph.get_graph().draw_mermaid_png())
            print(f"Graph diagram saved successfully to {filename}")
        except Exception as e:
            print(f"Failed to save graph diagram: {e}")


    def setup_graph(self, usecase):
        """
        Setup the graph for the selected use case
        """
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()

        graph = self.graph_builder.compile()
        self.save_graph_diagram(graph, usecase)
        return graph