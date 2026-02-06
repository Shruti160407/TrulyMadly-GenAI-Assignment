# AI Operations Assistant (GenAI Assignment)

## Overview

This project is an **AI Operations Assistant** built as part of the **TrulyMadly GenAI Intern Assignment**.  
The system accepts a natural language task, plans the required steps using an LLM, executes those steps via real third-party APIs, verifies the results, and returns a final structured response.

The application runs **locally** and demonstrates:

- Multi-agent architecture
- LLM-based reasoning with structured outputs
- Integration with real external APIs
- End-to-end execution without hardcoded responses

---

## Architecture

The system follows a **multi-agent design**:

### 1. Planner Agent
- Uses an LLM (OpenAI) to convert a natural language task into a **structured JSON plan**
- Decides which tools/APIs to use and in what order

### 2. Executor Agent
- Executes each step from the plan
- Calls real third-party APIs (Weather, GitHub)
- Collects intermediate results

### 3. Verifier Agent
- Validates the executor output
- Ensures a complete and structured final response
- Handles empty or partial results gracefully

---

## Tech Stack

- **Language:** Python 3
- **Framework:** FastAPI
- **LLM:** OpenAI (Chat Completions API)
- **APIs Integrated:**
  - OpenWeather API
  - GitHub REST API
- **Other Libraries:** requests, python-dotenv, uvicorn

---

## Project Structure

```text
AI_ops_Assignment/
├── agents/
│   ├── planner.py
│   ├── executor.py
│   └── verifier.py
├── llm/
│   └── client.py
├── tools/
│   ├── weather_tool.py
│   └── github_tool.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md

Create a `.env` file using the template below:

OPENAI_API_KEY=your_openai_key  
OPENWEATHER_API_KEY=your_weather_api_key  
GITHUB_TOKEN=your_github_token  

## How to Run Locally

### 1. Install dependencies
pip install -r requirements.txt

### 2. Start the application
uvicorn main:app --reload

### 3. Open Swagger UI
http://127.0.0.1:8000/docs

## Example Prompts to Test

{
  "task": "Get weather in Delhi and find FastAPI GitHub repos"
}

{
  "task": "Check weather in Mumbai and search GitHub repositories for machine learning"
}

{
  "task": "Find today's weather in Bangalore and popular Python backend repositories"
}

## APIs Used

1. OpenWeather API
   - Fetches real-time weather information by city

2. GitHub REST API
   - Searches public repositories
   - Returns repository name, stars, and URL

## Known Limitations / Trade-offs

- If the OpenAI API quota is exceeded, the planner agent falls back to a predefined plan to allow local execution without crashing.
- API calls are executed sequentially.
- No caching of API responses.
- Minimal retry logic for external API failures.


## Future Improvements

- Add response caching for API calls
- Parallel execution of independent tasks
- More advanced verifier logic
- Cost tracking per LLM request
- UI frontend
