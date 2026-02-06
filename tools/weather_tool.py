import requests
import os

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric"
    }
    res = requests.get(url, params=params).json()
    return {
        "city": city,
        "temp": res["main"]["temp"],
        "description": res["weather"][0]["description"]
    }
