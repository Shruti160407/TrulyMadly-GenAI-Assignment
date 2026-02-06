import json
from llm.client import call_llm

def planner_agent(user_input):
    prompt = f"""
You are a planner agent.
Convert the user task into JSON steps.

Allowed actions:
- get_weather
- search_github

Return ONLY valid JSON.

User task:
{user_input}
"""

    response = call_llm(prompt)
    return json.loads(response)
