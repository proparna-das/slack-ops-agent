import os
from app.agent.llm.ollama import generate_ollama_response

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")
LLM_MODEL = os.getenv("LLM_MODEL", "gemma4:e4b")


def generate_response(prompt: str) -> str:
    if LLM_PROVIDER == "ollama":
        return generate_ollama_response(LLM_MODEL, prompt)

    raise ValueError(f"Unsupported provider: {LLM_PROVIDER}")