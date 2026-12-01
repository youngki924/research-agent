# Research Agent

A LangChain research agent that searches the web, retrieves selected webpage content, compares evidence from multiple sources, and produces a structured report with source URLs. It uses Tavily for web search and extraction and Gemini for analysis.

## Project layout

```text
research-agent/
+-- .env                     # API keys; keep this file private
+-- main.py                  # Loads configuration and runs the research prompt
+-- agents/
|   +-- __init__.py
|   +-- research_agent.py    # Gemini agent and research instructions
+-- tools/
    +-- __init__.py
    +-- web_tools.py         # Tavily search and webpage extraction tools
```

## Setup

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `.env` from the example and add valid API keys:

```powershell
Copy-Item env.example .env
```

```dotenv
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

`main.py` loads `.env` before importing the agent, since the Gemini and Tavily clients are initialized when their modules load. The `.env` file is local configuration and should not be committed.

## Run

```powershell
python main.py
```

The starter prompt in `main.py` researches Kafka versus RabbitMQ, comparing architecture, ordering, delivery guarantees, scalability, persistence, and AWS integration. Edit the `question` variable in `main.py` to research another topic. The agent can make separate searches, retrieve pages it selects, compare the sources, and produce a report with references.

The Gemini model is configured in `agents/research_agent.py`; change its `model` value there to use a different model.
