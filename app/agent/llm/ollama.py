import requests
from app.agent.llm.config import SYSTEM_PROMPT, TEMPERATURE, MAX_TOKENS

OLLAMA_URL = "http://localhost:11434/api/chat"


def generate_ollama_response(model: str, prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "stream": False,
            "options": {
                "temperature": TEMPERATURE,
                "num_predict": MAX_TOKENS,
                "top_p": 0.95,
                "top_k": 64,
                "num_ctx": 9000
            },
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    data = response.json()
    return data.get("message", {}).get("content", "").strip()