# 🤖 Agentic AI Chatbot with LangGraph & Streamlit

Welcome to the **Agentic AI Chatbot**! This project is a state-of-the-art, graph-based local AI chatbot application built using **LangGraph**, **LangChain**, **Ollama**, and **Streamlit**. It demonstrates a highly modular, scalable, and professional architecture for building stateful Agentic AI systems locally.

---

## 🎯 Architecture & Whiteboard Diagram

Understanding the flow of data is critical to building scalable AI agents. Below is a whiteboard-style architectural diagram demonstrating how queries are processed:

![Agentic Chatbot Flow](assets/whiteboard_agent_flow.png)

### Core Components
1. **Streamlit UI**: The presentation layer. Captures user inputs and manages the sidebar configurations (LLM selection, Usecase selection).
2. **LangGraph State Manager**: The orchestration brain. Manages the transition of application state between nodes via a strictly typed structure.
3. **Chatbot Node**: The execution layer. Intercepts the current state, processes the LLM invocation, and returns state updates via reducers.
4. **Ollama LLM (llama3.1)**: The intelligence engine. Runs inference entirely locally on consumer hardware.

---

## ⚙️ How It Works: The Query Processing Flow

This application is built entirely on the concept of **State Graphs**, transitioning away from traditional linear chains (like `LLMChain`) to support highly complex, cyclical agent behaviors.

### 1. State Initialization
The system's memory and current context are represented by a strongly typed dictionary (`TypedDict`) containing a `messages` key mapped to LangGraph's `add_messages` reducer.

### 2. Streamlit Interaction & Token Streaming
When a user submits a prompt, it is immediately rendered in the UI. 
The Streamlit app calls LangGraph's `graph.stream()` with `stream_mode="messages"`. This is a critical engineering decision: rather than waiting for the entire LLM response to complete (which introduces unacceptable latency), LangGraph intercepts the LLM's token-generation callbacks. 

### 3. Node Execution
The prompt is routed into the graph's entry point (`BasicChatbotNode`).
Inside the node:
- The `ChatOllama` model is invoked using the complete message history extracted from the state.
- Because Streamlit is simultaneously listening to `stream_mode="messages"`, `langchain_ollama` pushes token chunks (`AIMessageChunk`) directly back to the UI where `st.write_stream()` renders them natively with a typing cursor.

### 4. Graph Compilation & Visualization
LangGraph compiles the node functions and edges into an executable graph. Our custom graph builder automatically exports the compiled structural logic as a Mermaid PNG diagram for debugging and MLOps traceability.

![Graph Structure](assets/basic_chatbot_graph.png)

---

## 🚀 Key Engineering Highlights (For the Reviewer)

If you are evaluating this project for an **AI/ML Engineering Role**, please note the following design decisions that elevate this codebase from a basic tutorial to a robust, production-ready architecture:

- **Graph-Based Orchestration**: Avoided legacy LangChain agent executors in favor of **LangGraph**. This provides deterministic state management, cyclic workflow support, and makes implementing complex Multi-Agent systems significantly easier.
- **Real-Time Token Streaming Optimization**: Configured proper `stream_mode="messages"` with `st.write_stream()`. This prevents UI blocking and delivers a native, ChatGPT-like user experience.
- **Robust State Reducers**: Designed nodes to return state updates (`{"messages": [response]}`) rather than mutating the state in-place. This strictly adheres to LangGraph's functional reducer paradigm and prevents duplicate message appending bugs.
- **Dynamic Module Resolution**: Config loaders dynamically calculate absolute paths (`os.path.dirname(__file__)`) preventing the notoriously common `ModuleNotFoundError` when Streamlit apps are run from varying working directories.
- **Object-Oriented Design (OOD)**: Logic is strictly separated. UI rendering (`display_result.py`), LLM instantiation (`ollama_llm.py`), Graph compilation (`graph_builder.py`), and Config parsing (`uiconfigfile.py`) are decoupled and independently testable.

---

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.12+
- [Ollama](https://ollama.com/) installed and running locally.
- `llama3.1` model downloaded in Ollama: `ollama run llama3.1`

### Installation Steps

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/agentic-chatbot.git
   cd agentic-chatbot
   ```

2. **Set up a virtual environment (Optional but Recommended)**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

## 🔮 Future Roadmap

- **Tools Integration**: Expanding the basic chatbot node to support tool-calling (web search, calculator, SQL query execution).
- **Multi-Agent Systems**: Introducing a Supervisor node to route tasks to specialized sub-agents.
- **Memory Persistence**: Using LangGraph's checkpointing (e.g. SQLite or Postgres) to enable cross-session memory.