from src.agentic_ai.state.state import State

class BasicChatbotNode:
    """
    Basic Chatbot Node Implementation
    """
    def __init__(self, model):
        self.llm = model

    def process(self, state: State):
        """
        Process the current state and generate a response using the LLM
        """
        response = self.llm.invoke(state['messages'])
        state['messages'].append(response)
        return state
