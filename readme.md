# 📊 AI Stock Insights Agent

An AI-powered agent that analyzes stock-related queries using real-time reasoning, tool calling, and structured explanations.

This project demonstrates how **agent-based AI systems** work in practice using **LangGraph’s prebuilt ReAct agent** with external tools.

---

## 🚀 What This Project Does

- Accepts a **stock symbol** and a **user question**
- Uses an **AI agent** to reason step-by-step
- Dynamically decides **which tools to call**
- Fetches stock-related data (price, news – demo/mock or API-based)
- Returns a **clear, structured, beginner-friendly explanation**
- Renders responses nicely in the UI using **Markdown**

> ⚠️ This project is for **learning and educational purposes only**.  
> It does **not provide financial advice**.

---

## 🧠 Key Concepts Demonstrated

- Agent-based reasoning (ReAct pattern)
- Dynamic tool calling (no hardcoded if/else)
- State-based execution using LangGraph
- Separation of concerns:
  - Agent logic
  - Tool logic
  - API layer
  - UI rendering
- Handling real-world issues like:
  - Prompt persistence
  - Tool naming errors
  - Response formatting (Markdown → UI)

---

## 🛠 Tech Stack

**Backend**
- Python
- Flask
- LangGraph (prebuilt ReAct agent)
- LangChain Core
- Groq LLM (LLaMA 3)

**Frontend**
- HTML
- CSS
- JavaScript
- Marked.js (for Markdown rendering)

---

## 📂 Project Structure

```text
ai-stock-insights-agent/
│
├── backend/
│   ├── app.py              # Flask API
│   ├── agent.py            # LangGraph prebuilt ReAct agent
│   ├── tools.py            # Tool definitions
│   ├── prompt.py           # System prompt
│   └── requirements.txt
│
├── frontend/
│   ├── index.html          # UI
│   └── script.js           # Frontend logic
│
├── .gitignore
└── README.md