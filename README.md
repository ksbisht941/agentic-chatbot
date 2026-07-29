<div align="center">
  <img src="assets/image.png" width="200" alt="Agentic Chatbot logo" onerror="this.style.display='none'">
  
  # 🤖 Agentic Chatbot
  *State-of-the-art, graph-based local AI chatbot using LangGraph and Streamlit*

  [![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
  [![LangGraph](https://img.shields.io/badge/LangGraph-latest-blue?style=flat-square)](https://python.langchain.com/docs/langgraph)
  [![Ollama](https://img.shields.io/badge/Ollama-llama3.1-ff7000?style=flat-square)](https://ollama.com/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)

  ⭐ If you like this project, star it on GitHub!

  [Overview](#overview) • [Features](#features) • [Architecture](#architecture) • [Getting started](#getting-started) • [Usage](#usage)
</div>

A modern, highly scalable local AI chatbot application built entirely on **State Graphs**. This project abandons legacy linear chains for cyclical agent behaviors, utilizing LangGraph, LangChain, Ollama, and Streamlit to deliver a fast, professional developer experience running locally on consumer hardware.

> [!NOTE]
> This project operates 100% locally using Ollama. No cloud APIs, external network dependencies, or paid subscriptions are required.

## Overview

Building agentic systems requires reliable state orchestration and high-performance user interfaces. This application solves these challenges by combining LangGraph's strongly-typed state managers with Streamlit's real-time token streaming. 

The chatbot currently features a configurable UI allowing dynamic model selection (like `llama3.1` and `llama3.2-vision`) and use-case routing, providing a solid foundation ready to be extended into complex multi-agent setups.

## Features

- 🎯 **Graph-Based Orchestration** - Deterministic state management supporting complex, cyclic workflows instead of legacy executors.
- ⚡ **Real-Time Token Streaming** - Zero UI blocking. Tokens stream natively using `stream_mode="messages"` and `st.write_stream()` for a ChatGPT-like experience.
- 🔧 **Strict State Reducers** - Robust node architecture returning clean state updates (`{"messages": [response]}`) to prevent message duplication bugs.
- 📝 **Dynamic Path Resolution** - Flawless config loading regardless of where you start the Streamlit server.
- 🚀 **Automated Traceability** - Compiles and exports the structural logic as a Mermaid PNG diagram automatically on launch.

## Architecture

Understanding the query flow is critical. Below is the architecture demonstrating how inputs transition through the graph:

1. **Streamlit UI**: Captures inputs and manages configuration state (LLM and Use Case selection).
2. **LangGraph State Manager**: Maintains the application memory via a strict `TypedDict` mapped to the `add_messages` reducer.
3. **Chatbot Node**: Intercepts the context, invokes the local Ollama LLM, and dispatches real-time tokens back to the UI.
4. **Ollama LLM**: The intelligence engine, generating responses natively on your local hardware.

> [!TIP]
> The graph structure is automatically exported to `assets/basic_chatbot_graph.png` every time you run the application, making debugging agent routes incredibly straightforward.

## Getting started

You need the following tools installed to run this project:
- [Python 3.12+](https://www.python.org/downloads/)
- [Ollama](https://ollama.com/)

> [!IMPORTANT]
> Ensure Ollama is running and the `llama3.1` model is pulled locally before starting the app (`ollama run llama3.1`).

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
1. Load the configurations from `uiconfigfile.ini`.
2. Compile the LangGraph components.
3. Export the workflow diagram to the `assets/` folder.
4. Open the chat interface in your default web browser at `http://localhost:8501`.