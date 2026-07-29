<div align="center">
  <img src="assets/image.png" width="1000" alt="Agentic Chatbot logo" onerror="this.style.display='none'">
  
  # 🤖 Agentic Chatbot
  *State-of-the-art, graph-based local & cloud AI chatbot using LangGraph and Streamlit*

  [![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
  [![LangGraph](https://img.shields.io/badge/LangGraph-latest-blue?style=flat-square)](https://python.langchain.com/docs/langgraph)
  [![Ollama](https://img.shields.io/badge/Ollama-llama3.1-ff7000?style=flat-square)](https://ollama.com/)
  [![Groq](https://img.shields.io/badge/Groq-Supported-f55036?style=flat-square)](https://groq.com/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)

  ⭐ If you like this project, star it on GitHub!

  [Overview](#overview) • [Features](#features) • [Architecture](#architecture) • [Getting started](#getting-started) • [Usage](#usage)
</div>

A modern, highly scalable AI chatbot application built entirely on **State Graphs**. This project abandons legacy linear chains for cyclical agent behaviors, utilizing LangGraph, LangChain, Ollama, Groq, and Streamlit to deliver a fast, professional developer experience.

> [!NOTE]
> This project operates seamlessly across local environments (using **Ollama**) for privacy, and cloud inference APIs (using **Groq**) for blazing-fast generation. It also integrates real-time web search via **Tavily**.

## Overview

Building agentic systems requires reliable state orchestration and high-performance user interfaces. This application solves these challenges by combining LangGraph's strongly-typed state managers with Streamlit's real-time token streaming. 

The chatbot currently features a highly configurable UI allowing dynamic provider selection (Ollama vs. Groq), model selection (including multimodal capabilities like `llama3.2-vision`), and dynamic use-case routing. It is built as a solid foundation ready to be extended into complex multi-agent setups.

## Features

- 🎯 **Graph-Based Orchestration** - Deterministic state management supporting complex, cyclic workflows (e.g., standard conversational chatbots or agentic loops with tools).
- 🛠️ **Chatbot With Tools** - Built-in integration with the **Tavily Search API**, allowing the LLM to autonomously search the web and synthesize real-time data before answering.
- ⚡ **Real-Time Token Streaming** - Zero UI blocking. Tokens stream natively using `stream_mode="messages"` and `st.write_stream()` for a seamless ChatGPT-like experience.
- 👁️ **Multimodal Support** - Upload images (`.png`, `.jpg`) directly in the chat interface to leverage vision models like `llama3.2-vision`.
- 🔌 **Dynamic Provider Config** - Switch instantly between local execution (Ollama) and cloud APIs (Groq) without changing any code.
- 🚀 **Automated Traceability** - Compiles and exports the structural logic as Mermaid PNG diagrams (e.g., `basic_chatbot_graph.png`, `chatbot_with_tool_graph.png`) automatically on launch for easy debugging.

## Architecture

Understanding the query flow is critical. Below is the breakdown of how inputs transition through the graph depending on the selected use case:

1. **Streamlit UI**: Captures text/image inputs, manages configuration state (LLM Provider, Model, API Keys, Use Case selection).
2. **LangGraph State Manager**: Maintains the application memory via a strict `TypedDict` mapped to the `add_messages` reducer.
3. **Agent Nodes**: 
   - *Basic Chatbot*: Directly intercepts context, invokes the LLM, and streams back.
   - *Chatbot with Tool*: Evaluates if a web search is needed via conditional edges (`tools_condition`), delegates to the `TavilySearch` node if required, and synthesizes the final response.
4. **Inference Engine**: The chosen LLM (Ollama or Groq) processes the messages and dispatches real-time tokens back to the UI.

## Getting started

You need the following tools installed to run this project locally:
- [Python 3.12+](https://www.python.org/downloads/)
- [Ollama](https://ollama.com/) (If using local models)

> [!IMPORTANT]
> If you plan to use local inference, ensure Ollama is running and you have pulled your desired models (e.g., `ollama run llama3.1`). If using Groq or Tavily tools, you will be prompted for API keys in the UI.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/agentic-chatbot.git
   cd agentic-chatbot
   ```

2. **Setup virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Start the Streamlit web interface:

```bash
streamlit run app.py
```

The application will automatically:
1. Load configurations and API key inputs from `uiconfigfile.ini` and the sidebar.
2. Compile the selected LangGraph components (Basic Chatbot or Chatbot With Tool).
3. Export the workflow diagram to the `assets/` folder.
4. Open the chat interface in your default web browser at `http://localhost:8501`.
