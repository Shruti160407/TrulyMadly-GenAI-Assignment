from tools.weather_tool import get_weather
from tools.github_tool import search_github

def executor_agent(plan):
    results = []

    for step in plan["steps"]:
        if step["action"] == "get_weather":
            results.append(get_weather(step["params"]["city"]))

        elif step["action"] == "search_github":
            results.append(search_github(step["params"]["query"]))

    return results
