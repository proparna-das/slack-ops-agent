from app.config.settings import LLM_BACKEND
from app.agent.llm.ollama import OllamaLLM
from app.agent.llm.openrouter import OpenRouterLLM


def get_llm():
    if LLM_BACKEND == "ollama":
        return OllamaLLM()

    elif LLM_BACKEND == "openrouter":
        return OpenRouterLLM()

    raise ValueError(f"Unsupported backend: {LLM_BACKEND}")