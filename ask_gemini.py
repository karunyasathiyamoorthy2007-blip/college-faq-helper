import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not api_key:
    print("Error: GEMINI_API_KEY is missing. Check your .env file.")
    exit()

url = "https://generativelanguage.googleapis.com/v1beta/interactions"

headers = {
    "x-goog-api-key": api_key,
    "Content-Type": "application/json"
}

data = {
    "model": model,
    "input": "Explain what an API is to a college student in two sentences.",
    "store": False
}

response = requests.post(url, headers=headers, json=data)

if response.status_code == 200:
    result = response.json()

    for step in result.get("steps", []):
        if step.get("type") == "model_output":
            for item in step.get("content", []):
                if item.get("type") == "text":
                    print(item.get("text"))
else:
    print("API Error:", response.status_code)
    print(response.text)