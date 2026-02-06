import os
from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_llm(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        return response.choices[0].message.content

    except RateLimitError:
        # fallback when quota is exceeded
        return """
        {
          "steps": [
            {
              "action": "get_weather",
              "params": { "city": "Delhi" }
            },
            {
              "action": "search_github",
              "params": { "query": "FastAPI" }
            }
          ]
        }
        """
