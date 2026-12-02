# 🤖 AI Research Assistant

An Agentic AI-powered research assistant that autonomously plans research tasks, searches the web, extracts relevant information, and generates structured research reports.

## 📌 Project Overview

The AI Research Assistant accepts a high-level research goal from the user and breaks it down into smaller executable tasks.

It uses an LLM-powered planner to create a research plan, executes tasks using external tools, and generates a structured report containing key findings, analysis, sources, and conclusions.

The application provides a simple Streamlit interface connected to a FastAPI backend and a LangGraph-based agent workflow.

## ✨ Key Features

- **Autonomous Planning:** Breaks complex research goals into smaller tasks.
- **Web Search:** Retrieves relevant information from the internet using Tavily.
- **Web Content Extraction:** Extracts readable content from webpages.
- **Task Execution:** Executes planned tasks using a tool registry.
- **Structured Reporting:** Generates research reports using an LLM.
- **Error Tracking:** Records failed tasks and execution errors.
- **Report Download:** Allows users to download the generated report in Markdown format.
- **Interactive Interface:** Provides a user-friendly Streamlit frontend.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq | LLM inference |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM integration |
| Pydantic | Structured data validation |
| Tavily API | Web search |
| BeautifulSoup | Webpage content extraction |
| FastAPI | Backend API |
| Streamlit | Frontend interface |
| Requests | HTTP communication |

## 🏗️ Project Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
FastAPI Backend
  |
  v
LangGraph Workflow
  |
  +---- Planner
  |
  +---- Executor
  |       |
  |       +---- Web Search
  |       +---- Web Reader
  |       +---- Calculator
  |
  +---- Reporter
  |
  v
Structured Research Report
  |
  v
Streamlit UI
```

## 📂 Project Structure

```text
AI-Research-Agent/
│
├── agents/
│   ├── __init__.py
│   ├── llm.py
│   ├── schemas.py
│   ├── planner.py
│   ├── state.py
│   ├── executor.py
│   ├── reporter.py
│   └── graph.py
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── schemas/
│       ├── __init__.py
│       └── request.py
│
├── frontend/
│   └── app.py
│
├── tools/
│   ├── web_search.py
│   ├── web_reader.py
│   └── calculator.py
│
├── tests/
│
├── screenshots/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Research-Agent
```

### 2. Create a virtual environment

```bash
python -m venv myenv
```

Activate it on Windows:

```bash
myenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholders with your own API keys.

**Important:** Never upload your actual `.env` file or API keys to GitHub.

### 5. Start the FastAPI backend

Open a terminal and run:

```bash
uvicorn backend.main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

### 6. Start the Streamlit frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## 🖥️ Application Screenshots

### Research Assistant Interface

![Application Interface](screenshot/interface.png)

### Research Execution and Final Report

![Research Execution](screenshot/behind.png)

![Generated Research Plan](screenshot/final_output.png)

![Research Final Output](screenshot/final.png)

## 📊 Sample Output

The generated research report includes:

1. Research Objective
2. Executive Summary
3. Key Findings
4. Detailed Analysis
5. Sources and References
6. Conclusion

## 🔄 Workflow

1. User submits a research goal.
2. Planner generates a structured task plan.
3. Executor selects and runs the appropriate tools.
4. Web search retrieves relevant information.
5. Web reader extracts webpage content.
6. Reporter analyzes the collected results and generates a structured report.
7. The final report is displayed in the Streamlit interface and can be downloaded.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| GROQ_API_KEY | API key for Groq |
| GROQ_MODEL | Groq model identifier |
| TAVILY_API_KEY | API key for Tavily search |

## 🚀 Future Improvements

- Automatic retry and recovery for failed tasks.
- Improved source verification and fact-checking.
- Real-time task execution updates.
- Support for additional research tools.
- Research history and report management.
- More advanced agent planning and task dependencies.

## 👨‍💻 Author

**AYUSH YADAV**

AI Research Assistant — Agentic AI Project

---

*Built using Python, LangGraph, Groq, Tavily, FastAPI and Streamlit.*