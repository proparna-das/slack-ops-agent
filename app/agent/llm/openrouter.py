import requests
from app.config.settings import OPENROUTER_API_KEY, OPENROUTER_MODEL
from app.agent.llm.base import BaseLLM

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


class OpenRouterLLM(BaseLLM):
    def generate(self, messages, tools=None):
        response = requests.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": OPENROUTER_MODEL,
                "messages": messages
            }
        )

        return response.json()

    def extract_tool_calls(self, response):
        return []