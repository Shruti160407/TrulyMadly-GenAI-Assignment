import requests
import os

def search_github(query):
    headers = {
        "Authorization": f"token {os.getenv('GITHUB_TOKEN')}"
    }
    res = requests.get(
        f"https://api.github.com/search/repositories?q={query}",
        headers=headers
    ).json()

    repos = []
    for item in res["items"][:3]:
        repos.append({
            "name": item["name"],
            "stars": item["stargazers_count"],
            "url": item["html_url"]
        })
    return repos
