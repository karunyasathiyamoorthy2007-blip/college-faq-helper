import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

with open("data/faq.md", "r", encoding="utf-8") as file:
    faq_text = file.read()

if not api_key:
    print("API key is missing. Check your .env file.")

else:
    question = input("Ask your college question: ")

    prompt = f"""
You are a helpful college FAQ assistant.

Answer using only the information provided below.
Do not guess or use outside information.
If the answer is not available, reply exactly: UNKNOWN.
Answer in simple English.

<faq>
{faq_text}
</faq>

<question>
{question}
</question>
"""

    url = "https://generativelanguage.googleapis.com/v1beta/interactions"

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }

    data = {
        "model": model,
        "input": prompt,
        "store": False
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()

        for step in result["steps"]:
            if step["type"] == "model_output":
                for item in step["content"]:
                    if item["type"] == "text":
                        print("\nAI Answer:", item["text"])
    else:
        print("Error:", response.text)
