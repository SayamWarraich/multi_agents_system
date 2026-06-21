# ⚡ Multi-Agent AI System with LangGraph & Groq

An advanced, production-grade Multi-Agent System powered by **LangGraph**, **LangChain (v0.3+)**, and **Groq (LLM Inference)**. This application utilizes an orchestrated multi-agent design pattern to handle real-time web search and dynamic scraping queries via an intuitive, responsive, **Electric Cyan styled Streamlit UI**.

---

## 🚀 Key Features

*   **Orchestrated Agent Workflow:** Built using modern `langgraph.prebuilt.create_react_agent` architectures instead of deprecated legacy design patterns.
*   **High-Speed LLM Performance:** Integrated with the `llama-3.3-70b-versatile` model hosted on **Groq Cloud** for rapid inference speeds.
*   **Dual-Tool Execution Framework:**
    *   🔍 **Tavily Web Search:** Pulls real-time information from the live web.
    *   🧮 **BeautifulSoup Scraping:** Dynamically extracts content directly from raw URLs.
*   **Premium Interactive Interface:** A customized dark-mode UI featuring high-end electric cyan glows, responsive layout grids, and clear step-by-step tool invocation expanders.

---

## 🛠️ Tech Stack

*   **Core Logic:** Python (v3.10+)
*   **AI Framework:** LangChain & LangGraph
*   **Inference Engine:** Groq Cloud API
*   **External Integration:** Tavily Search API & BeautifulSoup4
*   **Frontend Engine:** Streamlit

---

## 💻 Local Installation & Setup

Follow these precise steps to set up and run this project locally on your laptop:

### Prerequisites
Make sure you have **Python 3.10 or higher** and **Git** installed on your system.

### 1. Clone the Repository
Open your terminal (Git Bash is highly recommended) and run:
```bash
2. Set Up a Virtual Environment
Isolate your dependencies by initializing and activating a virtual environment:

On Windows:

Bash
    python -m venv .venv
    source .venv/Scripts/activate
    ```
*   **On macOS/Linux:**
```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

When active, your terminal prompt will display `(.venv)`.

### 3. Install Package Dependencies
Install all required frameworks, libraries, and sub-packages in one go:
```bash
pip install -r requirements.txt
4. Configure Environmental Variables
Create a file named .env in the root directory of your project folder and add your respective secure API tokens:

Code snippet
GROQ_API_KEY=your_actual_groq_api_key_here
TAVILY_API_KEY=your_actual_tavily_api_key_here
⚠️ Security Note: The .env file is explicitly included in our .gitignore and will never be pushed to your public cloud GitHub profile.

5. Launch the Application
Start the Streamlit interface application locally:

Bash
streamlit run app.py
Your default web browser should automatically open a window displaying the interface at http://localhost:8501.

📂 Project Architecture Overview
Plaintext
├── agents.py       # Configures LangGraph React agents & specifies LLM parameters
├── tools.py        # Curates custom business tools (Tavily Search & BS4 Web Scraper)
├── pipeline.py     # Orchestrates communication and data flow across multi-agents
├── app.py          # Builds and styles the Streamlit UI dashboard interface
├── requirements.txt# Contains exact pinned package ecosystem dependencies
└── .gitignore      # Keeps local environments and secure system files isolatedgit clone [https://github.com/SayamWarraich/multi_agents_system.git](https://github.com/SayamWarraich/multi_agents_system.git)
cd multi_agents_system
